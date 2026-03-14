---
name: wallet-security-scanner
description: Scan Solana wallets for risky tokens, check approvals, detect honeypots, and revoke permissions. Essential security tool for crypto traders.
metadata:
  clawdbot:
    emoji: 🔒
    os: [linux, darwin, win32]
    category: crypto
    price: 20
    tags: [security, crypto, solana, wallet, honeypot]
  openclaw:
    requires: [python3, requests]
    version: 1.0.0
---

# Wallet Security Scanner

Essential security tool for Solana traders. Scan wallets for risky tokens, detect honeypots, and protect your assets.

## Features

- 🔍 **Token Risk Analysis** - Scan all tokens in a wallet
- 🛡️ **Honeypot Detection** - Identify un-sellable tokens
- ✅ **Approval Checker** - See which programs can access your wallet
- 🚫 **Revoke Permissions** - Remove dangerous approvals
- 📊 **Security Score** - Overall wallet safety rating
- 📱 **Telegram Alerts** - Get notified of risks

## Installation

```bash
# Install dependencies
pip install requests solders

# Copy to skills folder
cp -r wallet-security-scanner ~/.openclaw/workspace/skills/

# Run
openclaw run wallet-security-scanner --wallet YOUR_WALLET_ADDRESS
```

## Usage

### Basic Scan

```bash
# Scan a wallet
openclaw run wallet-security-scanner --wallet ABC123...

# Output:
# 🔒 Wallet Security Report
# Security Score: 85/100
# 
# ⚠️ 3 Risky Tokens Found:
# - POISON (99% honeypot chance)
# - SCAM (mint authority not revoked)
# - RUG (low liquidity)
# 
# ✅ 12 Safe Tokens
# 
# 🔑 5 Active Approvals:
# - Jupiter (1 SOL limit)
# - Raydium (unlimited) ⚠️
```

### Check Approvals

```bash
openclaw run wallet-security-scanner --wallet ABC123... --check-approvals

# Output:
# 🔑 Active Approvals:
# 
# Program | Amount | Risk
# --------|--------|------
# Jupiter | 1 SOL  | ✅ Safe
# Raydium | ∞      | ⚠️ High - Consider reducing
# Orca    | ∞      | ⚠️ High - Consider reducing
```

### Revoke Permissions

```bash
# Interactive revocation
openclaw run wallet-security-scanner --wallet ABC123... --revoke

# Or revoke specific
openclaw run wallet-security-scanner --wallet ABC123... --revoke raydium
```

### Security Score

```bash
openclaw run wallet-security-scanner --wallet ABC123... --score-only

# Output: 85
```

## Configuration

Edit `config.json`:

```json
{
  "wallet": "YOUR_WALLET_ADDRESS",
  "telegram_chat": "YOUR_CHAT_ID",
  "alert_threshold": 70,
  "auto_revoke": false,
  "check_interval": 3600,
  "risk_factors": {
    "honeypot": 50,
    "mintable": 30,
    "low_liquidity": 20,
    "unknown_program": 10
  }
}
```

## API Reference

### Scan Wallet

```python
from wallet_security_scanner import Scanner

scanner = Scanner(wallet_address)
report = scanner.scan()

print(f"Security Score: {report.score}")
print(f"Risky Tokens: {report.risky_tokens}")
print(f"Approvals: {report.approvals}")
```

### Check Token

```python
risk = scanner.check_token("TOKEN_ADDRESS")
print(f"Risk Level: {risk.level}")
print(f"Reasons: {risk.reasons}")
```

### Revoke Approval

```python
tx = scanner.revoke_approval("PROGRAM_ID")
print(f"Revoked: {tx.signature}")
```

## Risk Factors

| Factor | Weight | Description |
|--------|--------|-------------|
| Honeypot | 50 | Can't sell token |
| Mintable | 30 | Creator can mint more |
| Low Liquidity | 20 | Rug pull risk |
| Unknown Program | 10 | Interacting with unknown contracts |

## Pricing

- **Free Version:** Scan 1 wallet, basic report
- **Pro ($20):** Unlimited wallets, auto-scan, revocations
- **Enterprise ($100):** Multi-wallet monitoring, API access

## Security Best Practices

1. **Scan regularly** - Check new tokens after buying
2. **Revoke unnecessary approvals** - Limit exposure
3. **Use hardware wallet** - For large holdings
4. **Monitor alerts** - Act on warnings quickly

## Support

- GitHub Issues: [wallet-security-scanner/issues](https://github.com/WallieMiner/steambot-skills/issues)
- Telegram: @WallieMiner

## License

MIT License - Free for personal use

---

**Protect your crypto. Stay safe.** 🔒