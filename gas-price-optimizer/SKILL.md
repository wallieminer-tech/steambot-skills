---
name: gas-price-optimizer
description: Optimize blockchain transaction timing. Find the best gas prices for Ethereum, Solana, and more. Save money on every transaction.
metadata:
  clawdbot:
    emoji: ⛽
    os: [linux, darwin, win32]
    category: crypto
    price: 10
    tags: [gas, ethereum, solana, transaction, optimization]
  openclaw:
    requires: [python3, requests]
    version: 1.0.0
---

# Gas Price Optimizer

Save money on every blockchain transaction. Find the best times to transact on Ethereum, Solana, and other chains.

## Features

- ⛽ **Gas Tracking** - Real-time gas prices for Ethereum, Polygon, BSC
- 🕐 **Best Time Finder** - Find optimal transaction windows
- 📊 **Price History** - Track gas patterns
- 🔔 **Price Alerts** - Get notified when gas drops
- 💰 **Cost Calculator** - Estimate transaction costs
- 📱 **Telegram Alerts** - Mobile notifications

## Supported Chains

| Chain | Gas Token | Avg Cost | Features |
|-------|-----------|----------|----------|
| Ethereum | ETH | $5-50 | Full support |
| Polygon | MATIC | $0.01 | Full support |
| BSC | BNB | $0.10 | Full support |
| Arbitrum | ETH | $0.50 | Full support |
| Optimism | ETH | $0.30 | Full support |
| Solana | SOL | $0.00025 | Priority fees |

## Installation

```bash
# Install dependencies
pip install requests web3

# Copy to skills folder
cp -r gas-price-optimizer ~/.openclaw/workspace/skills/

# Run
openclaw run gas-price-optimizer --chain ethereum
```

## Usage

### Check Current Gas

```bash
# Ethereum gas prices
openclaw run gas-price-optimizer --chain ethereum

# Output:
# ⛽ Ethereum Gas Prices
# 
# ⚡ Fast: 35 gwei ($12.50)
# 📊 Average: 25 gwei ($8.75)
# 🐢 Slow: 15 gwei ($5.25)
# 
# 📅 Best Time: 3:00 AM UTC (avg 12 gwei)
# 💡 Recommendation: Wait 2 hours for 40% savings
```

### Find Best Time

```bash
# Find optimal transaction time
openclaw run gas-price-optimizer --chain ethereum --find-best-time

# Output:
# 🕐 Best Times to Transact (Ethereum)
# 
# Day | Hour (UTC) | Avg Gas | Savings
# ----|-------------|---------|--------
# Sun | 3:00 AM     | 10 gwei | 60%
# Mon | 4:00 AM     | 11 gwei | 56%
# Sat | 2:00 AM     | 12 gwei | 52%
# 
# 📊 Pattern: Lowest gas on weekends 2-5 AM UTC
```

### Set Alerts

```bash
# Alert when gas drops below threshold
openclaw run gas-price-optimizer --alert ethereum --below 20

# Alert when gas is optimal
openclaw run gas-price-optimizer --alert ethereum --optimal

# Alert for Solana congestion
openclaw run gas-price-optimizer --alert solana --congestion
```

### Cost Calculator

```bash
# Calculate transaction cost
openclaw run gas-price-optimizer --calculate --chain ethereum --gas 100000

# Output:
# 💰 Transaction Cost Estimate
# 
# Gas Limit: 100,000
# Current Gas: 25 gwei
# 
# Cost (Fast): 0.0035 ETH ($12.50)
# Cost (Avg): 0.0025 ETH ($8.75)
# Cost (Slow): 0.0015 ETH ($5.25)
# 
# Wait 2 hours: Save $5 (40%)
```

## Configuration

Edit `config.json`:

```json
{
  "chains": {
    "ethereum": {
      "alert_below": 20,
      "alert_above": 100,
      "priority": "medium"
    },
    "polygon": {
      "alert_below": 30,
      "priority": "low"
    },
    "solana": {
      "alert_congestion": true,
      "priority_fee": 0.00001
    }
  },
  "check_interval": 60,
  "telegram_chat": "YOUR_CHAT_ID"
}
```

## API

```python
from gas_optimizer import GasOptimizer

optimizer = GasOptimizer()

# Get current gas
gas = optimizer.get_gas("ethereum")

# Find best time
best = optimizer.find_best_time("ethereum")

# Calculate cost
cost = optimizer.calculate_cost("ethereum", 100000)

# Set alert
optimizer.set_alert("ethereum", below=20)
```

## Gas Patterns

| Pattern | Ethereum | Polygon | Solana |
|----------|----------|---------|--------|
| Peak Hours | 12-8 PM UTC | 12-8 PM UTC | US daytime |
| Low Hours | 2-5 AM UTC | 2-5 AM UTC | US night |
| Weekend | -30% avg | -20% avg | Variable |
| Month End | +20% | +15% | Stable |

## Pricing

- **Free:** Basic gas tracking
- **Pro ($10):** Alerts, best time finder, cost calculator
- **Enterprise ($30):** API access, historical data, custom chains

---

**Transact smart. Save on gas.** ⛽