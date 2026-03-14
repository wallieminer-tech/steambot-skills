---
name: multi-exchange-arbitrage
description: Find arbitrage opportunities across crypto exchanges. Buy low on one exchange, sell high on another. Risk-free profit.
metadata:
  clawdbot:
    emoji: 💱
    os: [linux, darwin]
    category: crypto
    price: 30
    tags: [arbitrage, trading, exchanges, profit]
  openclaw:
    requires: [python3]
    version: 1.0.0
---

# Multi-Exchange Arbitrage

Buy low. Sell high. On different exchanges.

## Features

- 💱 **Multi-Exchange** - Binance, Coinbase, Kraken, etc.
- 📊 **Price Comparison** - Find spreads instantly
- ⚡ **Real-Time** - Live price feeds
- 🤖 **Auto-Trade** - Execute arbitrage automatically
- 📈 **Profit Tracking** - Track your wins
- 🔔 **Alerts** - Get notified on opportunities

## Supported Exchanges

| Exchange | Pairs | Fees | API |
|----------|-------|------|-----|
| **Binance** | 600+ | 0.1% | ✅ |
| **Coinbase** | 200+ | 0.5% | ✅ |
| **Kraken** | 150+ | 0.26% | ✅ |
| **KuCoin** | 400+ | 0.1% | ✅ |
| **Bybit** | 300+ | 0.1% | ✅ |
| **Gate.io** | 800+ | 0.2% | ✅ |

## Installation

```bash
cp -r multi-exchange-arbitrage ~/.openclaw/workspace/skills/
openclaw run multi-exchange-arbitrage
```

## Usage

```bash
# Find arbitrage opportunities
openclaw run multi-exchange-arbitrage --find

# Compare specific pair
openclaw run multi-exchange-arbitrage --pair BTC/USDT

# Auto-trade mode
openclaw run multi-exchange-arbitrage --auto

# View profits
openclaw run multi-exchange-arbitrage --profits
```

## Example Output

```
💱 Arbitrage Opportunities
==========================

🔥 TOP OPPORTUNITIES
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Pair        Buy       Sell      Spread   Profit
DOGE/USDT   KuCoin    Binance   2.3%     $23
SOL/USDT    Gate.io   Kraken    1.8%     $18
AVAX/USDT   Bybit     Coinbase  1.5%     $15
LINK/USDT   KuCoin    Binance   1.2%     $12
ADA/USDT    Gate.io   Kraken    1.1%     $11

📊 DETAILED: DOGE/USDT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Buy:  KuCoin @ $0.0821
Sell: Binance @ $0.0840
Spread: 2.3%
Volume: $50M

Trade Size: $1,000
Profit: $23 (after fees)
Route: USDT → DOGE (KuCoin) → DOGE (Binance) → USDT
Fees: KuCoin $1 + Binance $1 + Transfer $0.50

⚡ EXECUTE?
[1] Yes [2] No [3] Auto-trade

Total Daily Profit: +$47 (3 trades)
Monthly Profit: +$1,410
```

## Arbitrage Types

| Type | Description | Profit |
|------|-------------|--------|
| **Cross-Exchange** | Buy on A, sell on B | 1-5% |
| **Triangular** | A→B→C on same exchange | 0.5-2% |
| **Spatial** | Different regions | 2-10% |
| **Statistical** | Price deviation | 1-3% |

## Risks

⚠️ **Arbitrage is not risk-free**
- Transfer times can lose opportunities
- Exchange fees eat profits
- Withdrawal limits
- Price changes during transfer

## Configuration

Edit `config.json`:

```json
{
  "exchanges": ["binance", "kucoin", "gate.io", "kraken"],
  "min_spread": 1.0,
  "min_volume": 100000,
  "trade_size": 1000,
  "auto_trade": false,
  "max_trades_per_day": 10,
  "telegram_alerts": true,
  "telegram_chat": "YOUR_CHAT_ID"
}
```

## Pricing

- **Free:** Find opportunities, manual trade
- **Pro ($30):** Auto-trade, profit tracking, alerts

---

**Profit from price differences.** 💱
