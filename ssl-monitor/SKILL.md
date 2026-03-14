---
name: ssl-monitor
description: Monitor SSL certificate expiry. Get alerts before certificates expire. Never lose a site to expired SSL.
metadata:
  clawdbot:
    emoji: 🔒
    os: [linux, darwin]
    category: devops
    price: 5
    tags: [ssl, certificates, monitoring, security]
  openclaw:
    requires: [python3, openssl]
    version: 1.0.0
---

# SSL Monitor

Never let SSL certificates expire.

## Features

- 🔒 **Certificate Monitoring** - Track expiry dates
- ⚠️ **Expiry Alerts** - 30, 14, 7, 1 day warnings
- 📊 **Multi-Domain** - Monitor unlimited domains
- 🔔 **Notifications** - Telegram, email, webhook
- 📈 **History** - Track renewal history

## What You Get

| Metric | Description |
|--------|-------------|
| **Domain** | Website URL |
| **Issuer** | Certificate issuer |
| **Expiry** | Expiration date |
| **Days Left** | Days until expiry |
| **Status** | OK/Warning/Critical |

## Installation

```bash
cp -r ssl-monitor ~/.openclaw/workspace/skills/
openclaw run ssl-monitor
```

## Usage

```bash
# Add domain to monitor
openclaw run ssl-monitor --add "example.com"

# Check all domains
openclaw run ssl-monitor --check

# Get expiry report
openclaw run ssl-monitor --report
```

## Example Output

```
🔒 SSL Certificate Monitor
===========================

Domain            Issuer          Expires     Days  Status
─────────────────────────────────────────────────────────
example.com       Let's Encrypt   2024-04-15  62    ✅ OK
api.example.com   Let's Encrypt   2024-03-01  17    ⚠️ Warning
shop.example.com  DigiCert        2024-02-20   6    🔴 Critical

⚠️ Alerts:
  • api.example.com expires in 17 days
  • shop.example.com expires in 6 days!
```

## Configuration

Edit `config.json`:

```json
{
  "domains": [
    "example.com",
    "api.example.com",
    "shop.example.com"
  ],
  "alerts": {
    "warning_days": 30,
    "critical_days": 7,
    "telegram_chat": "YOUR_CHAT_ID"
  },
  "check_interval": 86400
}
```

## Pricing

- **Free:** 3 domains
- **Pro ($5):** Unlimited domains, Telegram alerts

---

**Stay secure.** 🔒
