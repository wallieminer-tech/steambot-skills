---
name: solana-token-sniper
description: Sniper new Solana tokens the moment they launch. Auto-detect, analyze, and buy promising tokens before anyone else. Perfect for catching moonshots.
metadata:
  clawdbot:
    emoji: 🎯
    os: [linux, darwin]
    category: crypto
    price: 50
    tags: [solana, sniper, tokens, trading, moonshots]
  openclaw:
    requires: [python3]
    version: 1.0.0
---

# Solana Token Sniper

Catch moonshots before they moon.

## Features

- 🎯 **Snipe New Tokens** - Detect tokens at launch
- 🔍 **Auto Analysis** - Check liquidity, contract, holders
- ⚡ **Millisecond Speed** - Buy before anyone else
- 🛡️ **Safety Checks** - Avoid rugs and honeypots
- 💰 **Auto Buy** - Configurable buy triggers
- 📊 **Portfolio Track** - Track all sniped tokens

## What You Get

| Feature | Description |
|---------|-------------|
| **Token Detection** | New tokens in real-time |
| **Safety Score** | 0-100 rug check |
| **Liquidity Check** | Verify locked liquidity |
| **Holder Analysis** | Check distribution |
| **Auto Buy** | Configurable triggers |
| **Stop Loss** | Protect your bags |

## Installation

```bash
cp -r solana-token-sniper ~/.openclaw/workspace/skills/
openclaw run solana-token-sniper
```

## Usage

```bash
# Start sniper
openclaw run solana-token-sniper --start

# Check status
openclaw run solana-token-sniper --status

# Set buy trigger
openclaw run solana-token-sniper --trigger "liquidity>1000,safety>70"

# View portfolio
openclaw run solana-token-sniper --portfolio
```

## Example Output

```
🎯 Solana Token Sniper Active
================================

Monitoring: Raydium, Orca, Jupiter
Wallet: YOUR_WALLET
Buy Amount: 0.1 SOL

🎯 NEW TOKEN DETECTED
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Token: MOONSHOT
Contract: EXAMPLE_CONTRACT
Liquidity: $5,420
Safety Score: 78/100 ✅
Holders: 234 (Top 10: 15%)
Created: 2 seconds ago

⚡ ANALYSIS
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
✅ Liquidity locked (6 months)
✅ Contract verified
✅ No mint authority
⚠️ High buy tax (8%)
✅ Low holder concentration

BUY TRIGGER MET!
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Buying 0.1 SOL worth...
Transaction: TX_HASH
Success! Got 1,234,567 MOONSHOT

📊 PORTFOLIO
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Token       Amount        Value      P/L
MOONSHOT    1,234,567     $42        +5%
ROCKET      500,000       $128       +28%
DOGE2       2,000,000     $15        -50%
────────────────────────────────────
Total: $185 (+12%)
```

## Safety Checks

| Check | Description | Pass Threshold |
|-------|-------------|----------------|
| **Liquidity** | Must be locked | >$1,000 |
| **Contract** | No malicious code | Verified |
| **Mint Auth** | Cannot mint more | Disabled |
| **Holders** | Not concentrated | Top 10 <30% |
| **Tax** | Buy/sell tax | <10% |

## Configuration

Edit `config.json`:

```json
{
  "wallet": "YOUR_WALLET_ADDRESS",
  "buy_amount": 0.1,
  "max_buy": 1.0,
  "triggers": {
    "min_liquidity": 1000,
    "min_safety": 70,
    "max_tax": 10,
    "max_holders_concentration": 30
  },
  "stop_loss": 0.5,
  "take_profit": 2.0,
  "dexs": ["raydium", "orca", "jupiter"],
  "telegram_alerts": true,
  "telegram_chat": "YOUR_CHAT_ID"
}
```

## Warning

⚠️ **Sniping is risky. You can lose your entire investment.**
- Only invest what you can afford to lose
- Most new tokens are rugs or scams
- Always do your own research
- This tool helps, but doesn't guarantee profit

## Pricing

- **Free:** Monitor new tokens, manual analysis
- **Pro ($50):** Auto-buy, safety checks, portfolio tracking

---

**Snipe the moon.** 🎯
