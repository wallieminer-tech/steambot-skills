---
name: nft-floor-monitor
description: Monitor NFT collection floor prices in real-time. Get alerts on price movements, whale tracking, and rarity sniping.
metadata:
  clawdbot:
    emoji: 🖼️
    os: [linux, darwin, win32]
    category: nft
    price: 15
    tags: [nft, floor-price, monitoring, alerts, solana, ethereum]
  openclaw:
    requires: [python3, requests]
    version: 1.0.0
---

# NFT Floor Monitor

Track NFT floor prices across marketplaces. Never miss a buying opportunity or pump again.

## Features

- 📊 **Multi-Marketplace** - Magic Eden, OpenSea, Tensor, Blur
- 🔔 **Price Alerts** - Floor drops or pumps
- 🐋 **Whale Tracking** - Follow big wallet movements
- 🎯 **Rarity Sniping** - Find undervalued rare NFTs
- 📈 **Price History** - Track floor over time
- 💰 **Portfolio Value** - Track your NFT holdings

## Supported Chains

- **Solana:** Magic Eden, Tensor, Coral Cube
- **Ethereum:** OpenSea, Blur, LooksRare
- **Polygon:** OpenSea, Magic Eden
- **Bitcoin:** Magic Eden, Gamma

## Installation

```bash
# Install dependencies
pip install requests

# Copy to skills folder
cp -r nft-floor-monitor ~/.openclaw/workspace/skills/

# Run
openclaw run nft-floor-monitor --collection "y00ts"
```

## Usage

### Monitor Collection

```bash
# Track a collection
openclaw run nft-floor-monitor --collection "degenerate_ape_academy" --chain solana

# Output:
# 🖼️ Degenerate Ape Academy (Solana)
# Floor: 15 SOL ($1,500)
# 24h: +5.2%
# 7d: -12.8%
# Volume: 450 SOL (24h)
# Listed: 120 / 10,000 (1.2%)
# 
# Rarity Snapshot:
# 🔥 Legendary: 2 @ 50+ SOL
# 💎 Epic: 50 @ 25-50 SOL
# ✨ Rare: 200 @ 15-25 SOL
```

### Set Alerts

```bash
# Alert on floor drop
openclaw run nft-floor-monitor --collection "okay_bears" --alert floor-below 10

# Alert on whale buy
openclaw run nft-floor-monitor --collection "okay_bears" --alert whale-buy

# Alert on rarity listing
openclaw run nft-floor-monitor --collection "okay_bears" --alert rare-listed
```

### Track Portfolio

```bash
# Add to portfolio
openclaw run nft-floor-monitor --add 1234 "degenerate_ape_academy"

# Check portfolio
openclaw run nft-floor-monitor --portfolio

# Output:
# 💼 Your NFT Portfolio
# 
# Collection | Floor | Your NFT | Value
# -----------|-------|----------|------
# DAA #1234  | 15 SOL| Rank #56 | 18 SOL
# Okay Bears | 10 SOL| Rank #89 | 12 SOL
# 
# Total: 30 SOL ($3,000)
# 24h Change: +2.5%
```

### Find Deals

```bash
# Find undervalued NFTs
openclaw run nft-floor-monitor --collection "y00ts" --find-deals

# Output:
# 🎯 Undervalued NFTs in y00ts
# 
# NFT #1234 - 5.2 SOL
# Rank: #89 (Top 5%)
# Floor: 6.0 SOL
# Discount: 13%
# 
# NFT #5678 - 4.8 SOL
# Rank: #12 (Top 1%)
# Floor: 5.5 SOL
# Discount: 13%
```

## Configuration

Edit `config.json`:

```json
{
  "collections": [
    {
      "name": "degenerate_ape_academy",
      "chain": "solana",
      "alert_floor_below": 10,
      "alert_floor_above": 20
    }
  ],
  "telegram_chat": "YOUR_CHAT_ID",
  "check_interval": 300,
  "tracked_wallets": ["WALLET_ADDRESS_1", "WALLET_ADDRESS_2"]
}
```

## API

```python
from nft_floor_monitor import NFTMonitor

monitor = NFTMonitor()

# Get floor price
floor = monitor.get_floor("degenerate_ape_academy", "solana")

# Get rarity
rarity = monitor.get_rarity("degenerate_ape_academy", 1234)

# Track whale
whale_txs = monitor.track_whale("WALLET_ADDRESS")
```

## Marketplaces

| Marketplace | Chains | Features |
|-------------|--------|----------|
| Magic Eden | SOL, ETH, BTC | Solana #1 |
| Tensor | SOL | Pro tools |
| OpenSea | ETH, SOL, MATIC | Largest |
| Blur | ETH | Pro trading |

## Pricing

- **Free:** Track 3 collections
- **Pro ($15):** Unlimited collections, alerts, portfolio
- **Enterprise ($50):** API access, whale data

---

**Track NFT floors. Snipe deals. Profit.** 🖼️