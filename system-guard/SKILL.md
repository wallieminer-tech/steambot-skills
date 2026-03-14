---
name: system-guard
description: Constant monitoring agent that watches system health, memory, and auto-repairs issues. Runs automatically and reports problems.
---

# System Guard Agent 🛡️

Constant monitoring and auto-repair for OpenClaw.

## Responsibilities

1. **Memory Management**
   - Monitor RAM usage (warn at 80%, critical at 90%)
   - Clear caches automatically when high
   - Clean /tmp/openclaw regularly

2. **Gateway Health**
   - Check if OpenClaw gateway is running
   - Auto-restart if down
   - Run `openclaw doctor --fix` on restart

3. **Self-Repair**
   - Clear npm cache
   - Drop page caches
   - Remove zombie processes
   - Check failed services

## Auto-Actions

When issues detected:
1. Log to `memory/issues.log`
2. Clear memory caches
3. Run `openclaw doctor --fix --non-interactive`
4. Restart gateway if needed
5. Report status

## Manual Check

Run: `~/.openclaw/workspace/skills/watchdog-agent/check-health.sh`

## Cron Schedule

Already running every 5 minutes via crontab.