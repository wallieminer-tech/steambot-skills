#!/bin/bash
# Watchdog Full Diagnostic - Runs every hour
# Comprehensive system analysis

ISSUES_LOG="$HOME/.openclaw/workspace/memory/issues.log"
DIAGNOSTIC_LOG="$HOME/.openclaw/workspace/memory/diagnostic.log"

mkdir -p "$(dirname "$ISSUES_LOG")"
touch "$ISSUES_LOG" "$DIAGNOSTIC_LOG"

log_issue() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] [$1] $2" >> "$ISSUES_LOG"
}

log_diag() {
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" >> "$DIAGNOSTIC_LOG"
}

log_diag "=== Full Diagnostic Start ==="

# System resources
log_diag "MEMORY: $(free -h | grep Mem)"
log_diag "DISK: $(df -h / | tail -1)"
log_diag "CPU: $(top -bn1 | grep 'Cpu(s)' || echo 'N/A')"

# Top memory consumers
log_diag "TOP MEMORY:"
ps aux --sort=-%mem | head -6 >> "$DIAGNOSTIC_LOG"

# Top CPU consumers
log_diag "TOP CPU:"
ps aux --sort=-%cpu | head -6 >> "$DIAGNOSTIC_LOG"

# Package updates available
if command -v apt &> /dev/null; then
    UPDATES=$(apt list --upgradable 2>/dev/null | tail -n +2 | wc -l)
    SECURITY=$(apt list --upgradable 2>/dev/null | grep -i security | wc -l)
    if [ "$SECURITY" -gt 0 ]; then
        log_issue "WARN" "$SECURITY security updates available"
    fi
    log_diag "UPDATES: $UPDATES packages ($SECURITY security)"
fi

# Broken symlinks in home
BROKEN=$(find "$HOME/.local" -xtype l 2>/dev/null | wc -l)
if [ "$BROKEN" -gt 100 ]; then
    log_issue "WARN" "$BROKEN broken symlinks in ~/.local"
elif [ "$BROKEN" -gt 10 ]; then
    log_diag "BROKEN SYMLINKS: $BROKEN in ~/.local"
fi

# Check log file sizes
if [ -f "$ISSUES_LOG" ]; then
    LOG_SIZE=$(du -b "$ISSUES_LOG" | cut -f1)
    if [ "$LOG_SIZE" -gt 1048576 ]; then
        # Rotate if > 1MB
        mv "$ISSUES_LOG" "${ISSUES_LOG}.old"
        gzip "${ISSUES_LOG}.old" 2>/dev/null &
        log_diag "Rotated issues.log"
    fi
fi

# Check for stale locks
STALE_LOCKS=$(find /tmp -name "*.lock" -mtime +1 2>/dev/null | wc -l)
if [ "$STALE_LOCKS" -gt 0 ]; then
    log_diag "STALE LOCKS: $STALE_LOCKS in /tmp"
fi

# Failed cron jobs (check syslog)
if [ -f /var/log/syslog ]; then
    CRON_FAILS=$(grep -c "CRON.*failed" /var/log/syslog 2>/dev/null || echo "0")
    if [ "$CRON_FAILS" -gt 0 ]; then
        log_diag "CRON FAILURES: $CRON_FAILS in syslog"
    fi
fi

# SSL certificates expiring soon (if any)
if command -v certbot &> /dev/null; then
    EXPIRING=$(certbot certificates 2>/dev/null | grep -c "EXPIRE" || echo "0")
    if [ "$EXPIRING" -gt 0 ]; then
        log_issue "WARN" "SSL certificates expiring soon"
    fi
fi

log_diag "=== Full Diagnostic End ==="

echo "[$(date)] Diagnostic complete - See $DIAGNOSTIC_LOG"