---
name: watchdog-agent
description: Constant monitoring agent that watches for issues, broken things, failed services, and system problems. Runs background checks and reports to Guard Agent for updates.
---

# Watchdog Agent 🐕👀

Always watching. Never sleeping. Catches problems before they become disasters.

## What This Agent Does

### Continuous Monitoring
- System health (memory, CPU, disk, temperature)
- Failed services and processes
- Broken symlinks and missing files
- Package updates and security patches
- Log errors and warnings
- Network connectivity
- Cron job failures
- API endpoint health

### Issue Detection
- Memory leaks
- Zombie processes
- Disk space warnings
- Overheating
- Failed systemd services
- Broken dependencies
- Certificate expirations
- Stale locks

### Alerting
- Log issues to `~/.openclaw/workspace/memory/issues.log`
- Critical alerts → immediate notification
- Weekly summary reports
- Integration with Guard Agent

---

## Monitoring Scripts

### Quick Health Check
```bash
~/.openclaw/workspace/skills/watchdog-agent/check-health.sh
```

### Full Diagnostic
```bash
~/.openclaw/workspace/skills/watchdog-agent/full-diagnostic.sh
```

### Issue Report
```bash
~/.openclaw/workspace/skills/watchdog-agent/report-issues.sh
```

---

## Thresholds

| Metric | Warning | Critical | Action |
|--------|---------|----------|--------|
| Memory | >80% | >95% | Alert + clean cache |
| CPU | >80% | >95% | Alert + find culprit |
| Disk | >80% | >95% | Alert + suggest cleanup |
| Temp | >70°C | >85°C | Alert + check fans |
| Zombie processes | >10 | >50 | Alert + kill zombies |
| Failed services | >0 | >3 | Alert immediately |
| Broken symlinks | >10 | >100 | Log + suggest fix |

---

## Cron Schedule

Add to crontab for continuous monitoring:

```cron
# Quick health check every 5 minutes
*/5 * * * * ~/.openclaw/workspace/skills/watchdog-agent/check-health.sh >> ~/.openclaw/workspace/memory/watchdog.log 2>&1

# Full diagnostic every hour
0 * * * * ~/.openclaw/workspace/skills/watchdog-agent/full-diagnostic.sh >> ~/.openclaw/workspace/memory/watchdog.log 2>&1

# Weekly report (Sunday 9 AM)
0 9 * * 0 ~/.openclaw/workspace/skills/watchdog-agent/report-issues.sh
```

---

## Issue Log Format

`~/.openclaw/workspace/memory/issues.log`

```
[2026-03-05 12:00:00] [WARN] Memory usage at 85%
[2026-03-05 12:05:00] [OK] Memory usage normalized to 72%
[2026-03-05 13:00:00] [CRITICAL] Service nginx failed
[2026-03-05 13:01:00] [OK] Service nginx restarted
[2026-03-05 14:00:00] [WARN] 15 broken symlinks found in ~/.local
```

---

## Integration with Guard Agent

1. Watchdog detects issue
2. Watchdog logs to issues.log
3. Guard Agent reads issues.log on health check
4. Guard reports to user with recommendations

```
🛡️ Guard + 🐕 Watchdog Report
━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🐕 Issues Detected: 2
├── [WARN] Memory at 82%
└── [OK] 3 updates available

💡 Recommendations:
- Run: sudo apt upgrade
- Check memory-hungry processes
```

---

## Commands

```
User: "Any issues?"
User: "System check"
User: "What's broken?"
User: "Watchdog report"
User: "Check everything"
```

---

## Output Format

```
🐕 Watchdog Status
━━━━━━━━━━━━━━━━━━━━

📊 System:
  💾 Memory: [X]% [status]
  🖥️ CPU: [X]% [status]
  💿 Disk: [X]% [status]
  🌡️ Temp: [X]°C [status]

🔧 Services:
  ✓ [service]: running
  ✗ [service]: FAILED
  ○ [service]: stopped (expected)

📦 Packages:
  Updates: [X]
  Security: [X]

⚠️ Issues Found: [X]
[Issue list]

💡 Actions: [recommended fixes]
```

---

**Watchdog: So you don't have to worry.** 🐕👀