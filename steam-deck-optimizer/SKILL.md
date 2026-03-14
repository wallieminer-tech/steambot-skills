---
name: steam-deck-optimizer
description: Optimize your Steam Deck for maximum performance. Overclocking, fan curves, TDP limits, VRAM, and more. Get the most out of your handheld.
metadata:
  clawdbot:
    emoji: 🎮
    os: [linux]
    category: gaming
    price: 15
    tags: [steam-deck, gaming, performance, optimization, handheld]
  openclaw:
    requires: [python3]
    version: 1.0.0
---

# Steam Deck Optimizer

Get the most out of your Steam Deck. Performance optimization made easy.

## Features

- 🚀 **Performance Mode** - Max FPS, min battery
- 🔋 **Battery Mode** - Max battery, good performance
- ⚖️ **Balanced Mode** - Best of both worlds
- 🌡️ **Fan Control** - Custom fan curves
- 📊 **Monitoring** - Real-time stats overlay
- 🔧 **Tweaks** - Proton, VRAM, TDP, GPU clocks

## What You Get

| Mode | FPS | Battery | Temp | Use Case |
|------|-----|---------|------|----------|
| **Performance** | 60 | 1-2h | 70-80°C | AAA games |
| **Balanced** | 45-60 | 3-4h | 60-70°C | Most games |
| **Battery** | 30-45 | 5-8h | 50-60°C | Indie games |

## Installation

```bash
# Copy to skills folder
cp -r steam-deck-optimizer ~/.openclaw/workspace/skills/

# Run
openclaw run steam-deck-optimizer
```

## Usage

### Interactive Mode

```bash
openclaw run steam-deck-optimizer

# Output:
# 🎮 Steam Deck Optimizer
# 
# Current: Balanced Mode
# Battery: 85%
# Temp: 65°C
# FPS: 45
# 
# Select Mode:
# 1. 🚀 Performance Mode
# 2. 🔋 Battery Mode
# 3. ⚖️ Balanced Mode
# 4. 🌡️ Custom Fan Curve
# 5. 📊 Monitoring Overlay
# 6. 🔧 Advanced Tweaks
# 
# Choose [1-6]:
```

### Quick Commands

```bash
# Set performance mode
openclaw run steam-deck-optimizer --mode performance

# Set battery mode
openclaw run steam-deck-optimizer --mode battery

# Set custom TDP
openclaw run steam-deck-optimizer --tdp 12

# Set custom GPU clock
openclaw run steam-deck-optimizer --gpu 1600

# Set custom fan curve
openclaw run steam-deck-optimizer --fan aggressive
```

## Performance Mode

```bash
# Apply performance settings
# - TDP: 15W
# - GPU: 1600 MHz
# - VRAM: 4GB
# - Fan: Aggressive
# - SMT: Disabled
```

**Best for:**
- AAA games (Elden Ring, Cyberpunk)
- Docked mode
- 60 FPS targets

**Trade-offs:**
- Battery: 1-2 hours
- Temp: 70-80°C
- Fan noise: Audible

## Battery Mode

```bash
# Apply battery settings
# - TDP: 8W
# - GPU: 1200 MHz
# - VRAM: 2GB
# - Fan: Conservative
# - SMT: Enabled
```

**Best for:**
- Indie games
- Travel
- Long sessions

**Trade-offs:**
- FPS: 30-45
- Graphics: Medium
- Temp: 50-60°C

## Advanced Tweaks

### TDP (Thermal Design Power)

```bash
# Set TDP to 12W
openclaw run steam-deck-optimizer --tdp 12

# Range: 4W - 15W
# Default: 15W
# Battery: 8W
```

### GPU Clock

```bash
# Set GPU clock to 1600 MHz
openclaw run steam-deck-optimizer --gpu 1600

# Range: 200 MHz - 1600 MHz
# Default: Auto (scales)
# Performance: 1600 MHz
```

### VRAM

```bash
# Set VRAM to 4GB
openclaw run steam-deck-optimizer --vram 4

# Range: 1GB - 4GB
# Default: Auto (1GB + dynamic)
# Performance: 4GB
```

### Fan Curves

```bash
# Aggressive fan (keeps cool, louder)
openclaw run steam-deck-optimizer --fan aggressive

# Conservative fan (quiet, warmer)
openclaw run steam-deck-optimizer --fan conservative

# Custom fan curve
openclaw run steam-deck-optimizer --fan custom --curve "50:3000,60:4000,70:5000,80:6000"
```

### SMT (Simultaneous Multithreading)

```bash
# Disable SMT for single-core games
openclaw run steam-deck-optimizer --smt off

# Enable SMT for multi-core games
openclaw run steam-deck-optimizer --smt on
```

## Monitoring Overlay

```bash
# Enable overlay
openclaw run steam-deck-optimizer --overlay on

# Shows:
# - FPS
# - Frame time
# - CPU usage
# - GPU usage
# - Temperature
# - Battery %
# - TDP
# - Fan speed
```

## Proton Tweaks

```bash
# Apply Proton optimizations
openclaw run steam-deck-optimizer --proton

# Applies:
# - DXVK_ASYNC=1
# - PROTON_NO_FSYNC=0
# - DXVK_STATE_CACHE_PATH=...
# - MANGOHUD_CONFIG=...
```

## Fan Control

| Temp | Fan Speed |
|------|-----------|
| <50°C | 0 RPM |
| 50-60°C | 3000 RPM |
| 60-70°C | 4000 RPM |
| 70-80°C | 5000 RPM |
| >80°C | 6000 RPM |

## Configuration

Edit `config.json`:

```json
{
  "mode": "balanced",
  "tdp": 15,
  "gpu_clock": "auto",
  "vram": "auto",
  "fan_curve": "balanced",
  "smt": true,
  "proton_tweaks": true,
  "overlay": false,
  "profiles": {
    "performance": {
      "tdp": 15,
      "gpu": 1600,
      "vram": 4,
      "fan": "aggressive"
    },
    "battery": {
      "tdp": 8,
      "gpu": 1200,
      "vram": 2,
      "fan": "conservative"
    }
  }
}
```

## Game Profiles

```bash
# Apply profile for Elden Ring
openclaw run steam-deck-optimizer --game "Elden Ring"

# Applies:
# - TDP: 13W
# - GPU: 1500 MHz
# - SMT: Off
# - Proton: Experimental
```

## Python API

```python
from steam_deck_optimizer import SteamDeckOptimizer

optimizer = SteamDeckOptimizer()

# Set mode
optimizer.set_mode("performance")

# Get current stats
stats = optimizer.get_stats()
print(f"FPS: {stats['fps']}")
print(f"Temp: {stats['temp']}")

# Apply custom settings
optimizer.set_tdp(12)
optimizer.set_gpu_clock(1500)
optimizer.set_fan_curve("aggressive")
```

## Safety

- ✅ All settings are reversible
- ✅ No permanent BIOS changes
- ✅ Safe temperature limits (max 85°C)
- ✅ Fan always active above 50°C
- ✅ Default profile saved

## Pricing

- **Free:** Basic modes (Performance, Battery, Balanced)
- **Pro ($15):** All tweaks, fan curves, game profiles, overlay

---

**Unleash your Steam Deck's potential.** 🎮