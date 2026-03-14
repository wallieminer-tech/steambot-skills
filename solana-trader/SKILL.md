---
name: solana-trader
description: Solana auto-trading bot using Jupiter aggregator. DCA, stop-loss, and rule-based trading. NEVER stores private keys - always ask user to provide at runtime.
---

# Solana Trader Bot 🚀

Auto-trading bot for Solana using Jupiter aggregator.

## ⚠️ Important Disclaimer

**TRADING BOTS CAN LOSE MONEY!**
- Never invest more than you can afford to lose
- Test with small amounts first
- This is NOT financial advice
- DYOR - Do Your Own Research

## Security Rules

🔒 NEVER store private keys in files
🔒 NEVER commit private keys to git
🔒 NEVER share private keys with anyone
🔒 ALWAYS ask user to provide keys at runtime

## Setup

### Requirements
```bash
# Install dependencies
npm install @solana/web3.js @solana/spl-token axios

# Or use existing packages
```

### Wallet Setup
- User provides private key at runtime
- Bot creates temporary keypair
- NO persistent storage of keys

## Jupiter API

### Get Quote
```javascript
// GET https://quote-api.jup.ag/v6/quote
const quote = await axios.get('https://quote-api.jup.ag/v6/quote', {
  params: {
    inputMint: 'So11111111111111111111111111111111111111112', // SOL
    outputMint: 'EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v', // USDC
    amount: 1000000, // lamports (0.001 SOL)
    slippageBps: 50, // 0.5%
  }
});
```

### Execute Swap
```javascript
// POST https://quote-api.jup.ag/v6/swap
const swap = await axios.post('https://quote-api.jup.ag/v6/swap', {
  quoteResponse: quote.data,
  userPublicKey: wallet.publicKey.toString(),
  wrapAndUnwrapSol: true,
});
```

## Trading Rules

### DCA (Dollar Cost Averaging)
```json
{
  "type": "dca",
  "token": "SOL",
  "amount": 0.01,
  "interval": "daily",
  "pairs": ["USDC", "RAY"]
}
```

### Stop-Loss
```json
{
  "type": "stop-loss",
  "token": "SOL",
  "trigger": -10, // % drop from buy price
  "action": "sell",
  "sellTo": "USDC"
}
```

### Take-Profit
```json
{
  "type": "take-profit",
  "token": "SOL",
  "trigger": 20, // % gain from buy price
  "action": "sell",
  "sellPercentage": 50 // sell 50% of holdings
}
```

### Grid Trading
```json
{
  "type": "grid",
  "token": "SOL",
  "lowerBound": 90,
  "upperBound": 110,
  "gridCount": 10,
  "amountPerGrid": 0.01
}
```

## Bot Structure

```
/workspace/solana-trader/
├── config/
│   ├── rules.json      # Trading rules (user defined)
│   └── wallets.json     # Wallet addresses ONLY (no keys!)
├── src/
│   ├── jupiter.js       # Jupiter API wrapper
│   ├── trader.js        # Trading logic
│   ├── monitor.js       # Price monitoring
│   └── rules.js         # Rule engine
├── logs/
│   └── trades.log       # Trade history
└── SKILL.md             # This file
```

## Commands

### Start Bot
```
User: "Start trading bot"
→ Bot asks for private key (runtime only)
→ Bot loads rules from config
→ Bot starts monitoring
```

### Check Status
```
User: "Trading status"
→ Shows: running/paused
→ Shows: current positions
→ Shows: pending orders
```

### Stop Bot
```
User: "Stop trading"
→ Bot stops monitoring
→ Bot saves state
→ Bot clears private key from memory
```

## Risk Management

### Position Size
- Never more than 5% of portfolio in one trade
- Set max daily loss limit
- Set max consecutive trades

### Safety Checks
```javascript
// Before every trade
if (positionSize > maxPositionSize) {
  throw new Error('Position size exceeds limit');
}
if (dailyLoss > maxDailyLoss) {
  throw new Error('Daily loss limit reached');
}
if (consecutiveLosses >= maxConsecutiveLosses) {
  throw new Error('Too many consecutive losses - pausing');
}
```

## Alerts

Send Telegram alerts for:
- ✅ Trade executed
- ⚠️ Stop-loss triggered
- 🛑 Daily loss limit reached
- 💰 Take-profit hit
- 📊 Price alerts

## Example Rules

```json
{
  "rules": [
    {
      "name": "DCA SOL daily",
      "type": "dca",
      "token": "SOL",
      "amount": 0.01,
      "interval": "24h",
      "enabled": true
    },
    {
      "name": "Stop-loss 10%",
      "type": "stop-loss",
      "token": "SOL",
      "percentage": 10,
      "enabled": true
    },
    {
      "name": "Take-profit 20%",
      "type": "take-profit",
      "token": "SOL",
      "percentage": 20,
      "enabled": true
    }
  ]
}
```

---

**Solana Trader: Automated, safe, never stores keys.** 🚀