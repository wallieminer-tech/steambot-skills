---
name: portfolio-rebalancer
description: Automatically rebalance your crypto portfolio. Set targets, maintain allocation, and never let your portfolio drift.
metadata:
  clawdbot:
    emoji: ⚖️
    os: [linux, darwin]
    category: crypto
    price: 10
    tags: [portfolio, rebalance, allocation, trading]
  openclaw:
    requires: [python3]
    version: 1.0.0
---

# Portfolio Rebalancer

Stay balanced. Stay profitable.

## Features

- ⚖️ **Auto-Rebalance** - Maintain targets
- 📊 **Allocation Tracking** - Visual breakdown
- ⚡ **Threshold Alerts** - When to rebalance
- 💰 **Tax Optimization** - Minimize gains
- 📈 **Performance** - Track vs benchmarks

## Installation

```bash
cp -r portfolio-rebalancer ~/.openclaw/workspace/skills/
openclaw run portfolio-rebalancer
```

## Example

```
⚖️ PORTFOLIO STATUS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Asset   Target   Current   Drift
BTC     50%      55%      +5% ⚠️
ETH     30%      25%      -5% ⚠️
SOL     10%      12%      +2%
USDC    10%      8%       -2%

💡 REBALANCE NEEDED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Sell: $2,500 BTC
Buy: $2,500 ETH
Result: Back to target allocation
```

## Pricing

- Free: Manual rebalance
- Pro ($10): Auto-rebalance, alerts
