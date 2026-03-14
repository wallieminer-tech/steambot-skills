#!/bin/bash
# Watchdog Weekly Report - Runs every Sunday
# Summarizes issues and recommendations

ISSUES_LOG="$HOME/.openclaw/workspace/memory/issues.log"
REPORT_FILE="$HOME/.openclaw/workspace/memory/watchdog-report.md"

mkdir -p "$(dirname "$ISSUES_LOG")"

cat > "$REPORT_FILE" << 'HEADER'
# 🐕 Watchdog Weekly Report

HEADER

echo "Generated: $(date '+%Y-%m-%d %H:%M')" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

# Count issues by type
CRITICAL=$(grep -c "\[CRITICAL\]" "$ISSUES_LOG" 2>/dev/null || echo "0")
WARNINGS=$(grep -c "\[WARN\]" "$ISSUES_LOG" 2>/dev/null || echo "0")
OK=$(grep -c "\[OK\]" "$ISSUES_LOG" 2>/dev/null || echo "0")

cat >> "$REPORT_FILE" << STATS

## Issue Summary

| Type | Count |
|------|-------|
| 🔴 Critical | $CRITICAL |
| 🟡 Warning | $WARNINGS |
| 🟢 Resolved | $OK |

STATS

# Top recurring issues
echo "" >> "$REPORT_FILE"
echo "## Top Issues" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"
grep -E "\[CRITICAL\]|\[WARN\]" "$ISSUES_LOG" 2>/dev/null | \
    sed 's/.*\] \[.*\] //' | \
    sort | uniq -c | sort -rn | head -5 | \
    while read count issue; do
        echo "- **$issue** (x$count)" >> "$REPORT_FILE"
    done

# System health
echo "" >> "$REPORT_FILE"
echo "## System Status" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"
echo "- Memory: $(free -h | grep Mem | awk '{print $3 "/" $2}')" >> "$REPORT_FILE"
echo "- Disk: $(df -h / | tail -1 | awk '{print $3 "/" $2 " (" $5 " used)"}')" >> "$REPORT_FILE"
echo "- Uptime: $(uptime -p)" >> "$REPORT_FILE"

# Recommendations
echo "" >> "$REPORT_FILE"
echo "## Recommendations" >> "$REPORT_FILE"
echo "" >> "$REPORT_FILE"

if [ "$CRITICAL" -gt 0 ]; then
    echo "- ⚠️ Address critical issues from this week" >> "$REPORT_FILE"
fi

if [ "$WARNINGS" -gt 10 ]; then
    echo "- 🔍 Investigate recurring warnings" >> "$REPORT_FILE"
fi

# Check for updates
if command -v apt &> /dev/null; then
    UPDATES=$(apt list --upgradable 2>/dev/null | tail -n +2 | wc -l)
    if [ "$UPDATES" -gt 0 ]; then
        echo "- 📦 Run: sudo apt upgrade ($UPDATES updates available)" >> "$REPORT_FILE"
    fi
fi

# Check disk
DISK_PCT=$(df -h / | tail -1 | awk '{print $5}' | tr -d '%')
if [ "$DISK_PCT" -gt 80 ]; then
    echo "- 💿 Consider disk cleanup (${DISK_PCT}% used)" >> "$REPORT_FILE"
fi

echo "" >> "$REPORT_FILE"
echo "---" >> "$REPORT_FILE"
echo "*Full log: $ISSUES_LOG*" >> "$REPORT_FILE"

cat "$REPORT_FILE"