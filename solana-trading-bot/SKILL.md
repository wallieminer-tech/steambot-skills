---
name: solana-trading-bot
description: Automated Solana trading bot for dip buying. Monitors token prices via DexScreener, detects buy zones (-75% from ATH), executes swaps via Jupiter API. Configurable watchlist for any SPL token.
metadata:
  openclaw:
    requires:
      bins: ["python3"]
      env:
        - SOLANA_RPC_URL (optional)
    install:
      - id: python-solana
        kind: pip
        package: solana
      - id: python-solders
        kind: pip
        package: solders
      - id: python-requests
        kind: pip
        package: requests
---

# Solana Trading Bot

Automated trading bot for Solana meme coins. Buy the dip, sell the pump.

## Features

- **Price Monitoring** — Fetches live prices from DexScreener every 60 seconds
- **Buy Zone Detection** — Alerts when tokens hit -75% from ATH
- **Auto-Trading** — Executes SOL → Token swaps via Jupiter API
- **Telegram Alerts** — Sends buy/sell signals to your chat
- **Multi-Token Watchlist** — Add any SPL token
- **Persistent State** — Survives restarts, tracks positions

## Configuration

Set your wallet key in `wallet.key` (Base58 private key):

```bash
echo "YOUR_BASE58_PRIVATE_KEY" > wallet.key
chmod 600 wallet.key
```

Update `watchlist.json` with your tokens:

```json
{
  "tokens": {
    "TOKEN": {
      "contract": "CONTRACT_ADDRESS",
      "name": "TOKEN_NAME",
      "ath": 0.0001,
      "buy_zone": 0.000025
    }
  }
}
```

## Usage

```bash
# Start monitoring
python3 trader.py

# Check status
tail -f logs/trader.log
```

## Strategy

1. **Buy Zone**: Token drops 75% from ATH
2. **Sell Target**: 75% profit from buy price
3. **Position Size**: Configurable SOL amount
4. **Cooldown**: 24h between trades per token

## Adding Tokens

1. Go to DexScreener or Birdeye
2. Find your token
3. Copy the contract address
4. Add to `watchlist.json`

## Files

- `trader.py` — Main trading logic
- `wallet.key` — Your Solana private key (chmod 600)
- `watchlist.json` — Token watchlist with ATH prices
- `trade_state.json` — Positions and trade history
- `logs/trader.log` — Activity log

## Safety

- Never share your `wallet.key`
- Start with small amounts
- Test on devnet first
- Use separate wallet for trading

## Requirements

- Python 3.10+
- Solana RPC endpoint (mainnet-beta recommended)
- Telegram bot token (for alerts)