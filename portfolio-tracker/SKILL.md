# Portfolio Tracker Skill

## Purpose
Track all mining earnings, portfolio value, and generate reports for 44+ mining projects.

## Portfolio Overview

### Hardware Miners
| Category | Count | Est. Daily |
|----------|-------|------------|
| Bitcoin Miners | 3 online + 3 pending | $0.01-0.05 |
| Kaspa Miners | 2 | $5-15 |
| Crankk | 1 | $0.10-0.50 |
| Entropy | 1 | $0.01-0.10 |
| AcuRast Phones | 13 | $1.30-6.50 |
| NeutroneX | 5 | $0.10-0.50 |
| DePIN Nodes | 4 | $0.75-3.20 |

### Mining Projects (44 total)
| Category | Projects | Est. Daily |
|----------|----------|-------------|
| DePIN | 15 | $0.50-2.00 |
| Mining | 5 | $0.50-2.00 |
| Move-to-Earn | 3 | $0.10-0.50 |
| Bandwidth | 3 | $0.20-1.00 |
| IoT | 3 | $0.10-0.50 |
| Other | 15 | $0.50-2.00 |

## Tracking Commands

### Portfolio Summary
```bash
# Generate portfolio summary
~/.openclaw/workspace/scripts/portfolio-summary.sh
```

### Project Status
```bash
# Check all project accounts
for project in bee-maps blockdag duino verus scala helium; do
  echo "Checking $project..."
  # Project-specific check
done
```

### Earnings Calculation
```bash
# Calculate daily earnings
node ~/.openclaw/workspace/scripts/calculate-earnings.js
```

## Projects List

### DePIN Projects (15)
- Bee Maps, BlockWard, Geo-Pulse, Kage, MapMetrics
- RoamApp, ROAM, Sallar, Scannit, SourceFul
- UpRock, Cudis, Hivello, WatchX, Natix

### Mining Projects (5)
- BlockDag, Duino, Verus, Scala, NiceHash

### Move-to-Earn (3)
- SweatCoin, 375GO, Moonwalk Fitness

### Bandwidth Sharing (3)
- HoneyGain, EarnApp, Grass

### IoT Networks (3)
- Helium, Nodle, WeatherXM

### Other Projects (15)
- CoinApp, CaptureGo, Denet, Pi, OptimAI, etc.

## Earnings Tracking

### Daily Check Script
```bash
#!/bin/bash
# Daily earnings check

echo "📊 PORTFOLIO DAILY CHECK - $(date '+%Y-%m-%d')"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Hardware miners
echo "⛏️ HARDWARE MINERS:"
echo "  Kaspa Miners: ~$5-15/day"
echo "  AcuRast Phones: ~$1.30-6.50/day"
echo "  DePIN Nodes: ~$0.75-3.20/day"

# Projects
echo ""
echo "🔗 MINING PROJECTS:"
echo "  44 projects active"
echo "  Est. earnings: $1-10/day"

# Total
echo ""
echo "💵 DAILY TOTAL: $7-30"
```

## Automation

### Cron Jobs
```bash
# Daily earnings report
0 8 * * * ~/.openclaw/workspace/scripts/portfolio-summary.sh >> ~/.openclaw/workspace/logs/portfolio.log 2>&1

# Weekly portfolio review
0 20 * * 0 ~/.openclaw/workspace/scripts/weekly-review.sh
```

## Reports

### Daily Report Format
```
📊 PORTFOLIO REPORT - YYYY-MM-DD
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⛏️ HARDWARE:
  Bitcoin Miners: 3 online (3 pending)
  Kaspa Miners: 2 online
  DePIN Nodes: 4 online

💰 EARNINGS:
  Yesterday: $X.XX
  This Week: $X.XX
  This Month: $X.XX

📈 PORTFOLIO VALUE:
  Total: $X.XX
  24h Change: +/-$X.XX

✅ STATUS: All systems operational
```

### Weekly Report Format
```
📊 WEEKLY PORTFOLIO REVIEW
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📈 PERFORMANCE:
  Best Performer: [Project]
  Worst Performer: [Project]
  Total Earnings: $X.XX

🔍 INSIGHTS:
  - [Insight 1]
  - [Insight 2]

📋 RECOMMENDATIONS:
  - [Recommendation 1]
  - [Recommendation 2]
```