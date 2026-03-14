---
name: uptime-tracker
description: Track website uptime and response times. Get alerts when sites go down. Perfect for monitoring production sites.
metadata:
  clawdbot:
    emoji: ⬆️
    os: [linux, darwin]
    category: devops
    price: 10
    tags: [uptime, monitoring, alerts, availability]
  openclaw:
    requires: [python3]
    version: 1.0.0
---

# Uptime Tracker

Know when your sites go down.

## Features

- ⬆️ **Uptime Monitoring** - Check sites every minute
- 📊 **Response Time** - Track performance
- 🔔 **Downtime Alerts** - Instant notifications
- 📈 **SLA Tracking** - Calculate uptime %
- 📱 **Telegram Alerts** - Get notified instantly

## What You Get

| Metric | Description |
|--------|-------------|
| **URL** | Website URL |
| **Status** | Up/Down |
| **Response Time** | Load time in ms |
| **Uptime %** | Availability % |
| **Last Check** | Timestamp |

## Installation

```bash
cp -r uptime-tracker ~/.openclaw/workspace/skills/
openclaw run uptime-tracker
```

## Usage

```bash
# Add site to monitor
openclaw run uptime-tracker --add "https://example.com"

# Check all sites
openclaw run uptime-tracker --check

# Get uptime report
openclaw run uptime-tracker --report
```

## Example Output

```
⬆️ Uptime Tracker Report
========================

URL                    Status   Response  Uptime   Last Check
─────────────────────────────────────────────────────────────
https://example.com    ✅ UP    245ms     99.9%    12:34:56
https://api.site.com   ✅ UP    189ms     99.8%    12:34:55
https://shop.site.com  ❌ DOWN  timeout   98.5%    12:34:54

📊 Overall Uptime: 99.4%
⚠️ 1 site down: shop.site.com
```

## Pricing

- **Free:** 3 sites, 5-minute checks
- **Pro ($10):** Unlimited sites, 1-minute checks, Telegram alerts

---

**Stay online.** ⬆️
