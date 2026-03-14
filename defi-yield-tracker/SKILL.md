---
name: defi-yield-tracker
description: Track DeFi yields across protocols. Find the best APY for your crypto. Real-time yield monitoring with alerts.
metadata:
  clawdbot:
    emoji: 💰
    os: [linux, darwin, win32]
    category: crypto
    price: 15
    tags: [defi, yield, farming, crypto, solana, ethereum]
  openclaw:
    requires: [python3, requests]
    version: 1.0.0
---

# DeFi Yield Tracker

Find the best yields across DeFi protocols. Track your farming rewards and get alerts when rates change.

## Features

- 📊 **Multi-Protocol Tracking** - Solana, Ethereum, BSC, Polygon
- 💰 **Best APY Finder** - Automatically find highest yields
- 📈 **Yield History** - Track APY changes over time
- 🔔 **Price Alerts** - Get notified of rate changes
- 📱 **Telegram Integration** - Mobile notifications
- 💵 **TVL Monitoring** - Pool liquidity tracking

## Supported Protocols

### Solana
- Raydium
- Orca
- Jupiter
- Marinade
- Drift

### Ethereum
- Uniswap
- Aave
- Lido
- Curve
- Convex

### BSC
- PancakeSwap
- Venus
- Alpaca

### Polygon
- QuickSwap
- Aave
- Curve

## Installation

```bash
# Install dependencies
pip install requests web3 solders

# Copy to skills folder
cp -r defi-yield-tracker ~/.openclaw/workspace/skills/

# Run
openclaw run defi-yield-tracker --token SOL
```

## Usage

### Find Best Yields

```bash
# Best yield for SOL
openclaw run defi-yield-tracker --token SOL --find-best

# Output:
# 💰 Best Yields for SOL
# 
# Protocol    | APY    | TVL       | Risk
# ------------|--------|-----------|------
# Marinade    | 8.5%   | $500M     | ✅ Low
# Orca        | 12.3%  | $120M     | ⚠️ Medium
# Raydium     | 15.8%  | $80M      | ⚠️ Medium
# Drift       | 25.2%  | $25M      | 🔴 High
```

### Track Your Positions

```bash
# Add position
openclaw run defi-yield-tracker --add-position marinade 100 SOL

# Check positions
openclaw run defi-yield-tracker --positions

# Output:
# 📊 Your DeFi Positions
# 
# Protocol    | Amount | APY   | Daily    | Monthly
# ------------|--------|-------|----------|---------
# Marinade    | 100 SOL| 8.5%  | 0.23 SOL | 0.71 SOL
# Raydium     | 50 SOL | 15.8% | 0.22 SOL | 0.66 SOL
# 
# Total: 150 SOL | Daily: 0.45 SOL | Monthly: 1.37 SOL
```

### Set Alerts

```bash
# Alert when APY > 20%
openclaw run defi-yield-tracker --alert SOL --above 20

# Alert when TVL drops
openclaw run defi-yield-tracker --alert marinade --tvl-below 100000000
```

## Configuration

Edit `config.json`:

```json
{
  "chains": ["solana", "ethereum", "bsc", "polygon"],
  "tokens": ["SOL", "ETH", "USDC", "USDT"],
  "min_apy": 5,
  "min_tvl": 1000000,
  "alert_threshold": {
    "apy_change": 2,
    "tvl_change": 20
  },
  "check_interval": 3600,
  "telegram_chat": "YOUR_CHAT_ID"
}
```

## API Endpoints

```python
from defi_yield_tracker import YieldTracker

tracker = YieldTracker()

# Get best yields
yields = tracker.get_best_yields("SOL")

# Get protocol data
data = tracker.get_protocol_data("marinade")

# Calculate earnings
earnings = tracker.calculate_earnings(100, "SOL", "marinade")
```

## Yield Sources

| Protocol | Type | Chains | APY Range |
|----------|------|--------|-----------|
| Marinade | Staking | Solana | 5-10% |
| Raydium | LP | Solana | 10-50% |
| Orca | LP | Solana | 5-30% |
| Jupiter | DEX | Solana | 5-20% |
| Lido | Staking | Ethereum | 3-5% |
| Aave | Lending | Multi | 1-10% |

## Risk Levels

- ✅ **Low:** Blue-chip protocols, audited, high TVL
- ⚠️ **Medium:** Established protocols, medium TVL
- 🔴 **High:** New protocols, low TVL, unaudited

## Pricing

- **Free:** View yields, basic tracking
- **Pro ($15):** Position tracking, alerts, history
- **Enterprise ($50):** API access, custom protocols

---

**Maximize your DeFi yields. Track everything.** 💰