---
name: pi-temp-monitor
description: Raspberry Pi temperature monitoring and alerting. Monitors CPU, GPU, and board temps, sends alerts on overheating. Works with any Pi via SSH.
metadata:
  openclaw:
    requires:
      bins: ["ssh"]
    env:
      - PI_HOST (default: your-pi)
      - PI_USER (default: your-username)
---

# Pi Temp Monitor

Monitor your Raspberry Pi's temperature and get alerts before it overheats.

## Features

- **Real-time Temp Monitoring** — CPU, GPU, board temps
- **Threshold Alerts** — Telegram warnings when temps exceed limits
- **Historical Logging** — Track temp trends over time
- **Multi-Pi Support** — Monitor multiple Pis via SSH/Tailscale

## Configuration

Set your Pi details in `config.json`:

```json
{
  "hosts": [
    {
      "name": "my-pi",
      "ip": "100.x.x.x",
      "user": "your-username",
      "thresholds": {
        "cpu": 70,
        "gpu": 80,
        "board": 60
      }
    }
  ],
  "check_interval": 300,
  "alert_channel": "telegram",
  "alert_to": "YOUR_CHAT_ID"
}
```

## Usage

```bash
# One-time check
python3 monitor.py --check

# Continuous monitoring (daemon)
python3 monitor.py --daemon

# Check specific host
python3 monitor.py --host my-pi
```

## Output Example

```
📊 My-Pi (100.x.x.x)
├── CPU: 45°C ✅
├── GPU: 52°C ✅
├── Board: 48°C ✅
└── Status: All temps within safe limits
```

## Alert Thresholds

| Sensor | Warning | Critical |
|--------|---------|----------|
| CPU | 60°C | 70°C |
| GPU | 70°C | 80°C |
| Board | 50°C | 60°C |

When temps hit critical, you get a Telegram alert:

```
🚨 My-Pi OVERHEATING!
CPU: 72°C (critical: 70°C)
Check cooling, reduce load, or move to cooler location.
```

## SSH Setup

Make sure you can SSH into your Pi:

```bash
# Add Pi to ~/.ssh/config
Host my-pi
    HostName 100.x.x.x
    User your-username
    IdentityFile ~/.ssh/id_ed25519
```

## Requirements

- SSH access to Pi (key-based preferred)
- Tailscale or local network connectivity
- Telegram bot for alerts (optional)

## Files

- `monitor.py` — Main monitoring script
- `config.json` — Pi hosts and thresholds
- `logs/temp.log` — Temperature history
- `logs/alerts.log` — Alert history