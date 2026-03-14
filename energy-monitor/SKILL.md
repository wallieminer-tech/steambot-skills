---
name: energy-monitor
description: Track energy usage and costs. Monitor electricity consumption, calculate costs, optimize for peak hours. Perfect for home labs and mining rigs.
metadata:
  clawdbot:
    emoji: ⚡
    os: [linux, darwin]
    category: monitoring
    price: 10
    tags: [energy, monitoring, costs, optimization]
  openclaw:
    requires: [python3]
    version: 1.0.0
---

# Energy Monitor

Track your energy usage. Save money on electricity.

## Features

- ⚡ **Real-Time Monitoring** - Live power usage
- 💰 **Cost Calculator** - Calculate electricity costs
- 📊 **Peak Hours** - Optimize for off-peak
- 🔔 **Alerts** - High usage warnings
- 📈 **History** - Track trends over time

## What You Get

| Metric | Description |
|--------|-------------|
| **Power (W)** | Current draw in watts |
| **Energy (kWh)** | Daily/weekly consumption |
| **Cost ($)** | Calculated cost per period |
| **Peak Hours** | When usage is highest |
| **Carbon (kg)** | CO2 emissions estimate |

## Installation

```bash
cp -r energy-monitor ~/.openclaw/workspace/skills/
openclaw run energy-monitor
```

## Usage

```bash
# Monitor current power
openclaw run energy-monitor --power

# Calculate daily cost
openclaw run energy-monitor --cost --daily

# Find peak hours
openclaw run energy-monitor --peak

# Full report
openclaw run energy-monitor --report
```

## Example Output

```
⚡ Energy Monitor Report
========================

Current Power: 245W
Daily Energy: 5.88 kWh
Weekly Energy: 41.16 kWh
Monthly Energy: 176.4 kWh

Daily Cost: €1.41 (€0.24/kWh)
Weekly Cost: €9.88
Monthly Cost: €42.34

Peak Hours: 18:00-22:00
Off-Peak Hours: 00:00-06:00

Carbon Footprint: 2.35 kg CO2/day

💡 Tip: Run heavy tasks during off-peak hours (00:00-06:00)
```

## Configuration

Edit `config.json`:

```json
{
  "rate": 0.24,
  "currency": "EUR",
  "peak_hours": [18, 19, 20, 21, 22],
  "peak_rate": 0.32,
  "off_peak_rate": 0.18,
  "devices": [
    {"name": "Server", "watts": 150},
    {"name": "Monitor", "watts": 30},
    {"name": "Router", "watts": 15}
  ]
}
```

## Pricing

- **Free:** Basic monitoring
- **Pro ($10):** Peak optimization, alerts, history

---

**Save energy. Save money.** ⚡
