# Mining Monitor Skill

## Purpose
Monitor all mining devices, track earnings, and generate reports for the crypto portfolio.

## Devices to Monitor

### Bitcoin Miners (NerdMiners)
| Device | IP | Type |
|--------|-----|------|
| NerdMiner 1 | 192.168.178.118 | LillyGoTDisplay3 |
| NerdMiner 2 | 192.168.178.199 | LillyGoTDisplay3 |
| NerdMiner 3 | 192.168.178.22 | ESP32 |

### Kaspa Miners
| Device | IP | Type |
|--------|-----|------|
| IceRiver KS0-1 | 192.168.178.148 | ASIC |
| IceRiver KS0-2 | 192.168.178.20 | ASIC |
| Crankk | 192.168.178.195 | Multiminer |

### Entropy
| Device | IP | Type |
|--------|-----|------|
| Entropy Ashlar | 192.168.178.140 | Ashlar |

### DePIN Nodes
| Device | IP | Type |
|--------|-----|------|
| Deeper (Pico) | 192.168.178.117 | VPN Node |
| MastChain | 192.168.178.159 | Validator |
| Mysterium | 192.168.178.58 | VPN Node |
| WingBits | 192.168.178.87 | Sensor |

### AcuRast Phones (13 total)
- Tab-A7-Lite: 192.168.178.162
- Galaxy-A32-5G: 192.168.179.25
- Galaxy-A50: 192.168.179.2
- Galaxy-S10: 192.168.179.9
- Galaxy-XCover7: 192.168.179.16
- Galaxy-Z-Flip4: 192.168.178.171
- OPPO-A18: 192.168.178.165
- Pixel-7a: 192.168.178.163
- S22: 192.168.178.122
- Solana Seeker: 192.168.178.36
- Nokia/Motorola: 192.168.178.192
- Nokia/Motorola: 192.168.178.194
- iPhone 11 (5G)

## Commands

### Check Device Status
```bash
# Check all mining devices
~/.openclaw/workspace/scripts/mining-status.sh

# Check specific device
ping -c 1 -W 2 <IP>
```

### Check Prices
```bash
# Check crypto prices
~/.openclaw/workspace/scripts/crypto-prices.sh

# Manual price check
curl -s "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,kaspa&vs_currencies=usd" | jq
```

### Generate Report
```bash
# Generate full report
~/.openclaw/workspace/scripts/mining-report.sh
```

## Earnings Estimates

| Category | Daily | Monthly |
|----------|-------|---------|
| Kaspa Miners | $5-15 | $150-450 |
| AcuRast Phones | $0.10-0.50/phone | $3-15/phone |
| DePIN Nodes | $0.75-3.20 | $22.50-96 |
| Mining Projects | $1-10 | $30-300 |

## Alerts

### Critical Alerts
- Device offline > 5 minutes
- Hashrate drop > 50%
- Earnings drop > 80%

### Warning Alerts
- Disk usage > 85%
- Memory usage > 90%
- Temperature > 70°C

## Integration

### Discord Notifications
```json
{
  "channel": "mining-alerts",
  "account": "crypto",
  "types": ["offline", "hashrate_drop", "earnings_drop"]
}
```

### Telegram Notifications
```json
{
  "account": "default",
  "types": ["critical_only"]
}
```

## Automation

### Cron Jobs
```bash
# Every 5 minutes - Device status
*/5 * * * * ~/.openclaw/workspace/scripts/mining-status.sh >> ~/.openclaw/workspace/logs/mining.log 2>&1

# Every 4 hours - Price check
0 */4 * * * ~/.openclaw/workspace/scripts/crypto-prices.sh >> ~/.openclaw/workspace/logs/prices.log 2>&1

# Daily - Full report
0 8 * * * ~/.openclaw/workspace/scripts/mining-report.sh
```