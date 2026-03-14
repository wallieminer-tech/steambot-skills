---
name: crypto-mining-monitor
description: Monitor your crypto mining fleet in one dashboard. Track ASICs, NerdMiners, DePIN nodes, and phone miners. Real-time status, earnings estimates, offline alerts. Works with any network configuration.
metadata:
  openclaw:
    requires:
      bins: ["python3", "ping"]
      env:
        - DEVICES_CONFIG (path to your device list)
    install:
      - id: python-requests
        kind: pip
        package: requests
---

# Crypto Mining Monitor

Monitor your entire mining operation from one place.

## Features

- **Multi-Device Support** — ASICs, NerdMiners, DePIN nodes, phone miners
- **Real-Time Status** — Online/offline detection via ping/SSH
- **Earnings Estimates** — Daily/monthly revenue calculations
- **Alerts** — Telegram/Discord when devices go offline
- **Price Tracking** — BTC, KAS, DePIN tokens via CoinGecko
- **Dashboard** — Web UI with graphs and stats

## Supported Devices

| Type | Examples | Coins |
|------|----------|-------|
| NerdMiner V2 | ESP32, LilyGo | BTC |
| ASIC Miners | IceRiver, Antminer | KAS, BTC |
| DePIN Nodes | GEODnet, WingBits, Mysterium | GEOD, WINGS, MYST |
| Phone Miners | AcuRast, NeutroneX | Multi-token |

## Quick Start

```bash
# Add your devices to devices.json
cp devices.example.json devices.json
# Edit with your device IPs

# Check all devices
python3 monitor.py check --all

# Watch mode (continuous)
python3 monitor.py watch --interval 60
```

## Device Configuration

Edit `devices.json` with your devices:

```json
{
  "devices": [
    {
      "name": "My-NerdMiner-1",
      "ip": "192.168.1.100",
      "type": "nerdminer",
      "category": "bitcoin"
    },
    {
      "name": "My-ASIC-1",
      "ip": "192.168.1.101",
      "type": "asic",
      "category": "kaspa",
      "hashrate": "10TH/s"
    }
  ],
  "categories": {
    "bitcoin": {"coin": "BTC", "icon": "₿"},
    "kaspa": {"coin": "KAS", "icon": "⚡"},
    "geodnet": {"coin": "GEOD", "icon": "🌍"}
  }
}
```

## Alert Configuration

Edit `config.json`:

```json
{
  "alerts": {
    "telegram": true,
    "telegram_chat": "YOUR_CHAT_ID",
    "discord": false,
    "discord_webhook": "",
    "offline_threshold": 5,
    "check_interval": 300
  },
  "earnings": {
    "bitcoin_miners": {"daily": 0.02, "monthly": 0.60},
    "kaspa_miners": {"daily": 10, "monthly": 300},
    "depin_nodes": {"daily": 2, "monthly": 60}
  }
}
```

## Commands

```bash
# Check all devices
python3 monitor.py check --all

# Check specific category
python3 monitor.py check --category bitcoin

# View earnings estimate
python3 monitor.py earnings

# View status summary
python3 monitor.py status
```

## Earnings Tracking

The monitor estimates earnings based on device count:

| Device Type | Daily Est. | Monthly Est. |
|-------------|------------|--------------|
| NerdMiner | $0.01-0.05 | $0.30-1.50 |
| Kaspa ASIC (KS0) | $5-15 | $150-450 |
| DePIN Node | $0.50-3 | $15-90 |
| Phone Miner | $0.10-0.50 | $3-15 |

*Estimates vary based on network difficulty and token prices*

## Dashboard

Start the web dashboard:

```bash
python3 monitor.py dashboard --port 8080
```

Visit `http://localhost:8080` to see:
- Device status grid
- Earnings charts
- Offline alert history
- Hashrate trends

## Requirements

- Python 3.10+
- Network access to devices (ping/SSH)
- Telegram bot token (optional, for alerts)

## Files

- `monitor.py` — Main monitoring script
- `devices.json` — Your device inventory (not included)
- `devices.example.json` — Template with examples
- `config.json` — Alert settings
- `logs/status.log` — Status history

## Safety

- Only stores device IPs locally
- No wallet keys or personal data
- Optional alerts via Telegram/Discord
- Open source, auditable code