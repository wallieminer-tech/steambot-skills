#!/bin/bash
# Watchdog Health Check - Runs every 5 minutes
# Quick check for critical issues

ISSUES_LOG="$HOME/.openclaw/workspace/memory/issues.log"
WATCHDOG_LOG="$HOME/.openclaw/workspace/memory/watchdog.log"
ALERT_THRESHOLD=0

mkdir -p "$(dirname "$ISSUES_LOG")"
touch "$ISSUES_LOG"

log_issue() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] [$1] $2" >> "$ISSUES_LOG"
}

# Memory check
MEMORY_PCT=$(free | grep Mem | awk '{printf "%.0f", ($3/$2) * 100}')
if [ "$MEMORY_PCT" -gt 95 ]; then
    log_issue "CRITICAL" "Memory usage at ${MEMORY_PCT}%"
    ALERT_THRESHOLD=1
    # Try to free cache
    sync && echo 3 | sudo tee /proc/sys/vm/drop_caches > /dev/null 2>&1
elif [ "$MEMORY_PCT" -gt 80 ]; then
    log_issue "WARN" "Memory usage at ${MEMORY_PCT}%"
fi

# Disk check
DISK_PCT=$(df -h / | tail -1 | awk '{print $5}' | tr -d '%')
if [ "$DISK_PCT" -gt 95 ]; then
    log_issue "CRITICAL" "Disk usage at ${DISK_PCT}%"
    ALERT_THRESHOLD=1
elif [ "$DISK_PCT" -gt 80 ]; then
    log_issue "WARN" "Disk usage at ${DISK_PCT}%"
fi

# CPU temperature (if available)
if [ -f /sys/class/thermal/thermal_zone0/temp ]; then
    TEMP=$(cat /sys/class/thermal/thermal_zone0/temp)
    TEMP_C=$((TEMP / 1000))
    if [ "$TEMP_C" -gt 85 ]; then
        log_issue "CRITICAL" "CPU temperature at ${TEMP_C}°C"
        ALERT_THRESHOLD=1
    elif [ "$TEMP_C" -gt 70 ]; then
        log_issue "WARN" "CPU temperature at ${TEMP_C}°C"
    fi
fi

# Zombie processes
ZOMBIES=$(ps aux | awk '$8 ~ /Z/ {print}' | wc -l)
if [ "$ZOMBIES" -gt 50 ]; then
    log_issue "CRITICAL" "${ZOMBIES} zombie processes found"
    ALERT_THRESHOLD=1
elif [ "$ZOMBIES" -gt 10 ]; then
    log_issue "WARN" "${ZOMBIES} zombie processes found"
fi

# Failed systemd services
FAILED_SERVICES=$(systemctl --failed --no-legend --no-pager | wc -l)
if [ "$FAILED_SERVICES" -gt 3 ]; then
    log_issue "CRITICAL" "${FAILED_SERVICES} failed services"
    ALERT_THRESHOLD=1
elif [ "$FAILED_SERVICES" -gt 0 ]; then
    log_issue "WARN" "${FAILED_SERVICES} failed service(s): $(systemctl --failed --no-legend --no-pager | awk '{print $1}' | tr '\n' ', ')"
fi

# Network connectivity
if ! ping -c 1 -W 2 8.8.8.8 > /dev/null 2>&1; then
    log_issue "WARN" "Network connectivity lost"
fi

# Check if OpenClaw gateway is running
if ! pgrep -f "openclaw-gateway" > /dev/null 2>&1; then
    log_issue "WARN" "OpenClaw gateway not running - attempting restart"
    # Run memory cleanup first
    sync && echo 3 | sudo tee /proc/sys/vm/drop_caches > /dev/null 2>&1
    rm -rf /tmp/openclaw/* 2>/dev/null
    npm cache clean --force 2>/dev/null
    # Run doctor to fix issues
    openclaw doctor --fix --non-interactive 2>/dev/null
    # Restart gateway
    systemctl --user restart openclaw-gateway 2>/dev/null || echo "[$(date)] Failed to restart gateway"
fi

# Output status for cron log
if [ "$ALERT_THRESHOLD" -eq 1 ]; then
    echo "[$(date)] CRITICAL ISSUES DETECTED - Check $ISSUES_LOG"
    exit 1
else
    echo "[$(date)] All systems nominal - Mem:${MEMORY_PCT}% Disk:${DISK_PCT}%"
    exit 0
fi