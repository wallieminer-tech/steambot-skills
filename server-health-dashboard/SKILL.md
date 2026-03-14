---
name: server-health-dashboard
description: Monitor all your servers in one beautiful dashboard. CPU, memory, disk, uptime, alerts. Perfect for homelab and cloud servers.
metadata:
  clawdbot:
    emoji: 📊
    os: [linux, darwin, win32]
    category: devops
    price: 10
    tags: [server, monitoring, dashboard, health, alerts]
  openclaw:
    requires: [python3, psutil]
    version: 1.0.0
---

# Server Health Dashboard

One dashboard for all your servers. Never miss an issue again.

## Features

- 📊 **Multi-Server** - Monitor unlimited servers
- 🖥️ **Local + Remote** - Local and SSH monitoring
- ⚡ **Real-Time** - Live stats and graphs
- 🔔 **Alerts** - CPU, memory, disk thresholds
- 📱 **Telegram** - Get alerts on your phone
- 📈 **History** - Track trends over time

## Metrics Tracked

| Metric | Description | Alert Threshold |
|--------|-------------|-----------------|
| **CPU Usage** | Processor utilization | >90% |
| **Memory** | RAM usage | >90% |
| **Disk** | Storage usage | >85% |
| **Load Avg** | System load | Varies |
| **Uptime** | System uptime | - |
| **Processes** | Running processes | - |
| **Network** | Bandwidth usage | - |

## Installation

```bash
# Copy to skills folder
cp -r server-health-dashboard ~/.openclaw/workspace/skills/

# Install dependencies
pip install psutil

# Run
openclaw run server-health-dashboard
```

## Usage

### Add Servers

```bash
# Add server to monitor
openclaw run server-health-dashboard --add "SteamDeck" "localhost" 22
openclaw run server-health-dashboard --add "SwitchClaw" "100.110.193.65" 22
openclaw run server-health-dashboard --add "MiniClaw1" "100.67.149.47" 22
```

### Check All Servers

```bash
# Check all servers
openclaw run server-health-dashboard --check

# Output:
# 📊 Server Health Dashboard
# ==================================================
#
# ✅ SteamDeck
#    Host: localhost
#    CPU: 45%
#    Memory: 62%
#    Disk: 58%
#    Uptime: 12 days
#
# ✅ SwitchClaw
#    Host: 100.110.193.65
#    CPU: 32%
#    Memory: 48%
#    Disk: 42%
#    Uptime: 30 days
#
# ✅ MiniClaw1
#    Host: 100.67.149.47
#    CPU: 78%
#    Memory: 85%
#    Disk: 92%
#    Uptime: 45 days
#
# ⚠️ Alerts:
#   • MiniClaw1 Disk: 92%
```

### JSON Output

```bash
# Get JSON output for automation
openclaw run server-health-dashboard --check --json

# Output:
# {
#   "timestamp": "2024-01-15T12:00:00",
#   "servers": [
#     {
#       "name": "SteamDeck",
#       "host": "localhost",
#       "online": true,
#       "cpu_usage": 45,
#       "memory_usage": 62,
#       "disk_usage": 58
#     }
#   ],
#   "alerts": []
# }
```

### Local Stats Only

```bash
# Just local system stats
openclaw run server-health-dashboard --local

# Output:
# 📊 Local System Stats
# Hostname: steamdeck
# Platform: Linux
# CPU: 45%
# Memory: 62%
# Disk: 58%
# Uptime: 12 days
```

## Configuration

Edit `config.json`:

```json
{
  "servers": [
    {
      "name": "MyServer",
      "host": "192.168.1.100",
      "port": 22,
      "type": "server"
    }
  ],
  "refresh": 60,
  "alerts": {
    "cpu": 90,
    "memory": 90,
    "disk": 85,
    "offline": true,
    "telegram_chat": "YOUR_CHAT_ID"
  },
  "thresholds": {
    "cpu_warning": 80,
    "cpu_critical": 90,
    "memory_warning": 85,
    "memory_critical": 95,
    "disk_warning": 80,
    "disk_critical": 90
  }
}
```

## Alert Types

| Alert | Threshold | Action |
|-------|-----------|--------|
| **Offline** | Server unreachable | 🔴 Critical |
| **CPU Critical** | >90% | 🔴 Critical |
| **CPU Warning** | >80% | ⚠️ Warning |
| **Memory Critical** | >95% | 🔴 Critical |
| **Memory Warning** | >85% | ⚠️ Warning |
| **Disk Critical** | >90% | 🔴 Critical |
| **Disk Warning** | >80% | ⚠️ Warning |

## Python API

```python
from server_health_dashboard import ServerHealthDashboard

# Create dashboard
dashboard = ServerHealthDashboard()

# Add server
dashboard.add_server("MyServer", "192.168.1.100", 22)

# Check all servers
results = dashboard.check_all()

# Get alerts
alerts = dashboard.get_alerts(results)

# Format as dashboard
print(dashboard.format_dashboard(results))

# Get local stats
local = dashboard.get_local_stats()
print(f"CPU: {local['cpu_usage']}%")
```

## Cron Job

```bash
# Check servers every 5 minutes
*/5 * * * * ~/.openclaw/workspace/skills/server-health-dashboard/dashboard.py --check >> /var/log/server-health.log 2>&1
```

## Telegram Alerts

```bash
# Set Telegram chat ID
openclaw run server-health-dashboard --set-telegram "YOUR_CHAT_ID"

# Receive alerts when:
# - Server goes offline
# - CPU >90%
# - Memory >90%
# - Disk >85%
```

## Dashboard View

```
╔═══════════════════════════════════════════════════════════╗
║                  SERVER HEALTH DASHBOARD                   ║
╠═══════════════════════════════════════════════════════════╣
║ Server     │ Status │ CPU  │ Memory │ Disk │ Uptime      ║
╠═══════════════════════════════════════════════════════════╣
║ SteamDeck  │ ✅     │ 45%  │ 62%    │ 58%  │ 12d 5h      ║
║ SwitchClaw │ ✅     │ 32%  │ 48%    │ 42%  │ 30d 12h     ║
║ MiniClaw1  │ ⚠️     │ 78%  │ 85%    │ 92%  │ 45d 8h      ║
║ MiniClaw2  │ ❌     │ -    │ -      │ -    │ Offline      ║
╚═══════════════════════════════════════════════════════════╝

⚠️ Alerts: 2
  • MiniClaw1 Disk: 92%
  • MiniClaw2 is offline
```

## Pricing

- **Free:** 1 server, local stats
- **Pro ($10):** Unlimited servers, alerts, Telegram
- **Enterprise ($30):** History, graphs, API access

---

**Know your servers. Always.** 📊