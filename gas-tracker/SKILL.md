---
name: gas-tracker
description: Track Ethereum gas prices. Get alerts when gas is low. Save money on every transaction.
metadata:
  clawdbot:
    emoji: ⛽
    os: [linux, darwin]
    category: ethereum
    price: 5
    tags: [gas, ethereum, fees, alerts]
  openclaw:
    requires: [python3]
    version: 1.0.0
---

# Gas Tracker

Cheap gas. Every time.

## Features

- ⛽ **Live Gas Prices** - Current gas in Gwei
- 🔔 **Low Gas Alerts** - Get notified
- 📊 **Historical Charts** - Trends
- ⏰ **Best Times** - When to transact
- 💰 **Fee Calculator** - Estimate costs

## Installation

```bash
cp -r gas-tracker ~/.openclaw/workspace/skills/
openclaw run gas-tracker
```

## Example

```
⛽ ETH GAS PRICES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Low:     15 Gwei  ✅ CHEAP
Average: 25 Gwei
Fast:    35 Gwei

💰 TRANSACTION COSTS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Transfer:     $0.50
Swap:         $2.00
NFT Mint:     $5.00
Complex TX:   $10.00

⏰ BEST TIMES (Last 7 days)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Weekdays: 02:00-05:00 UTC
Weekends: 03:00-06:00 UTC
Average: 12 Gwei

💡 WAIT FOR: < 20 Gwei
```

## Pricing

- Free: Current gas
- Pro ($5): Alerts, history, best times
