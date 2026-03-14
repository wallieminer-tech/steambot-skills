---
name: retroarch-configurator
description: Configure RetroArch like a pro. Optimize cores, shaders, overlays, and controls for every system. Perfect for retro gaming.
metadata:
  clawdbot:
    emoji: 🎮
    os: [linux, darwin, win32]
    category: gaming
    price: 15
    tags: [retroarch, emulation, gaming, retro]
  openclaw:
    requires: [python3]
    version: 1.0.0
---

# RetroArch Configurator

RetroArch made easy.

## Features

- 🎮 **Core Configs** - Optimize for each system
- 🖼️ **Shaders** - CRT, LCD, scanlines
- 🎛️ **Overlays** - Custom bezels
- 🕹️ **Controls** - Controller mapping
- ⚡ **Performance** - Run-ahead, frame delay
- 💾 **Save States** - Manage saves

## Supported Systems

| System | Core | Optimal Settings |
|--------|------|------------------|
| NES | mesen | CRT shader, 4:3 |
| SNES | snes9x | CRT shader, 4:3 |
| N64 | mupen64 | 1080p, AA |
| PS1 | beetle | CRT shader, 4:3 |
| PS2 | pcsx2 | 1080p, upscaling |
| GameCube | dolphin | 1080p, HD texture |
| Wii | dolphin | 1080p, motion |
| Dreamcast | flycast | 1080p, AA |
| Saturn | beetle | CRT shader |
| Genesis | genesis_plus_gx | CRT shader, 4:3 |

## Installation

```bash
cp -r retroarch-configurator ~/.openclaw/workspace/skills/
openclaw run retroarch-configurator
```

## Usage

```bash
# Interactive config
openclaw run retroarch-configurator

# Configure specific system
openclaw run retroarch-configurator --system snes

# Apply shader preset
openclaw run retroarch-configurator --shader crt

# Configure controller
openclaw run retroarch-configurator --controller

# Performance mode
openclaw run retroarch-configurator --performance
```

## Example Output

```
🎮 RetroArch Configurator
==========================

SELECT SYSTEM:
1. NES (Nintendo)
2. SNES (Super Nintendo)
3. N64 (Nintendo 64)
4. PS1 (PlayStation)
5. PS2 (PlayStation 2)
6. GameCube
7. Wii
8. Dreamcast
9. Genesis / Mega Drive
10. Game Boy Advance

Choose [1-10]: 2

🎮 SNES CONFIGURATION
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Core: snes9x (current)
Region: Auto
Aspect: 4:3
Scaling: Integer

SHADER PRESETS:
1. CRT Easy Mode (Realistic)
2. CRT Geom (Curved screen)
3. Scanlines (Classic)
4. LCD (Handheld)
5. None (Raw pixels)

Choose [1-5]: 1

✅ APPLIED:
- Core: snes9x
- Shader: crt-easymode
- Aspect: 4:3
- Integer scaling: ON
- Run-ahead: 1 frame
- Audio sync: ON

Save as default? [y/N]: y
```

## Performance Tweaks

| Setting | Effect | Use Case |
|---------|--------|----------|
| **Run-Ahead** | Remove input lag | Action games |
| **Frame Delay** | Reduce latency | Competitive |
| **Audio Sync** | Prevent crackle | All games |
| **Rewind** | Enable save states | Casual |
| **Auto-Save** | Save on exit | All games |

## Shaders

| Shader | Description | Systems |
|--------|-------------|---------|
| **crt-easymode** | Realistic CRT | NES, SNES, PS1 |
| **crt-geom** | Curved screen | NES, SNES |
| **scanlines** | Classic scanlines | All 2D |
| **lcd** | LCD display | GBA, DS |
| **vhs** | VHS effect | PS1, N64 |

## Controller Mapping

```bash
# Map controller buttons
openclaw run retroarch-configurator --controller

# Output:
# 🎮 Controller Mapping
# 
# Press each button when prompted:
# 
# D-Pad Up:    [Detected]
# D-Pad Down:  [Detected]
# D-Pad Left:  [Detected]
# D-Pad Right: [Detected]
# A Button:   [Detected]
# B Button:   [Detected]
# Start:      [Detected]
# Select:     [Detected]
# 
# ✅ Controller mapped successfully!
```

## Pricing

- **Free:** Basic configuration
- **Pro ($15):** All systems, shaders, performance tweaks

---

**Configure retro gaming like a pro.** 🎮
