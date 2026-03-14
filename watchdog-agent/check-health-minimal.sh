#!/bin/bash
# Watchdog Health Check - Minimal Version
# Low resource usage for compute nodes

LOG_FILE="$HOME/.openclaw/workspace/memory/watchdog.log"
ISSUES_FILE="$HOME/.openclaw/workspace/memory/issues.log"
mkdir -p "$(dirname "$LOG_FILE")" 2>/dev/null

# Get metrics
MEMORY_PCT=$(free | grep Mem | awk '{printf "%.0f", $3/$2 * 100}')
DISK_PCT=$(df -h / | tail -1 | awk '{print $5}' | tr -d '%')
LOAD=$(uptime | awk -F'load average:' '{print $2}' | awk -F',' '{print $1}' | tr -d ' ')

# Thresholds (minimal)
MEM_WARN=90
MEM_CRIT=95
DISK_WARN=85
DISK_CRIT=95

# Check memory
if [ "$MEMORY_PCT" -gt "$MEM_CRIT" ]; then
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] [CRITICAL] Memory at ${MEMORY_PCT}%" >> "$ISSUES_FILE"
    # Clear cache
    sync && echo 3 | sudo tee /proc/sys/vm/drop_caches > /dev/null 2>&1
elif [ "$MEMORY_PCT" -gt "$MEM_WARN" ]; then
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] [WARN] Memory at ${MEMORY_PCT}%" >> "$LOG_FILE"
fi

# Check disk
if [ "$DISK_PCT" -gt "$DISK_CRIT" ]; then
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] [CRITICAL] Disk at ${DISK_PCT}%" >> "$ISSUES_FILE"
elif [ "$DISK_PCT" -gt "$DISK_WARN" ]; then
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] [WARN] Disk at ${DISK_PCT}%" >> "$LOG_FILE"
fi

# Check Docker containers
FAILED_CONTAINERS=$(docker ps -a --filter 'status=exited' --format '{{.Names}}' 2>/dev/null | wc -l)
if [ "$FAILED_CONTAINERS" -gt 0 ]; then
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] [WARN] $FAILED_CONTAINERS stopped containers" >> "$LOG_FILE"
fi

# Check OpenClaw
if ! systemctl --user is-active openclaw-gateway > /dev/null 2>&1; then
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] [CRITICAL] OpenClaw not running" >> "$ISSUES_FILE"
    systemctl --user restart openclaw-gateway
fi

# Log status
echo "[$(date '+%Y-%m-%d %H:%M:%S')] OK - Mem:${MEMORY_PCT}% Disk:${DISK_PCT}% Load:${LOAD}" >> "$LOG_FILE"