---
name: crypto-alert-bot
description: Get instant alerts for crypto price movements, whale transactions, and market events. Never miss a trading opportunity.
metadata:
  clawdbot:
    emoji: 🚨
    os: [linux, darwin]
    category: crypto
    price: 15
    tags: [crypto, alerts, trading, whale-watching]
  openclaw:
    requires: [python3]
    version: 1.0.0
---

# Crypto Alert Bot

Know first. Act fast.

## Features

- 🚨 **Price Alerts** - BTC, ETH, altcoins
- 🐋 **Whale Alerts** - Large transactions
- 📊 **Market Events** - Liquidations, funding rates
- 🔔 **Multi-Channel** - Telegram, Discord, Push
- ⚡ **Instant** - Sub-second alerts
- 📈 **Trend Alerts** - Unusual volume

## Installation

```bash
cp -r crypto-alert-bot ~/.openclaw/workspace/skills/
openclaw run crypto-alert-bot
```

## Usage

```bash
# Set price alert
openclaw run crypto-alert-bot --alert BTC 50000

# Watch whales
openclaw run crypto-alert-bot --whales

# Market events
openclaw run crypto-alert-bot --events
```

## Example

```
🚨 PRICE ALERT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
BTC: $49,500 → $50,000 (+1%)
Time: 12:34:56
Action: BUY TRIGGER

🐋 WHALE ALERT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
1,000 BTC moved to Binance
From: UNKNOWN_WALLET
Value: $50M
```

## Pricing

- Free: 3 alerts
- Pro ($15): Unlimited alerts, whales, events
