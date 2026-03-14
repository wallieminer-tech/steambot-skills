---
name: defi-yield-aggregator
description: Find the best DeFi yields across all protocols. Compare APYs, TVLs, and risks. Maximize your returns.
metadata:
  clawdbot:
    emoji: 📊
    os: [linux, darwin]
    category: defi
    price: 20
    tags: [defi, yield, apy, farming]
  openclaw:
    requires: [python3]
    version: 1.0.0
---

# DeFi Yield Aggregator

Maximize yields. Minimize risks.

## Features

- 📊 **Yield Comparison** - All protocols in one place
- 🔍 **Risk Analysis** - Smart contract audits
- 💰 **TVL Tracking** - Protocol stability
- ⚡ **Auto-Compound** - Optimal strategies
- 🔄 **Auto-Switch** - Move to best yields

## Supported Chains

Ethereum, BSC, Polygon, Arbitrum, Optimism, Avalanche, Solana

## Installation

```bash
cp -r defi-yield-aggregator ~/.openclaw/workspace/skills/
openclaw run defi-yield-aggregator
```

## Example

```
📊 TOP YIELDS (Stablecoins)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Protocol    Chain      APY    TVL      Risk
Aave V3     Arbitrum   8.5%   $2.1B    Low
Compound   Ethereum   7.2%   $890M    Low
Yearn      Ethereum   12%    $450M    Medium
Convex     Ethereum   15%    $1.2B    Medium

💡 RECOMMENDATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
For $10,000 USDC:
- Aave V3 (Arbitrum): $850/year
- Low risk, audited, blue chip
```

## Pricing

- Free: Top 10 yields
- Pro ($20): All yields, auto-switch, risk analysis
