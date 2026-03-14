---
name: tiktok-trend-hijacker
description: Find trending TikTok hashtags and content ideas. Jump on trends before they peak. Perfect for creators and marketers.
metadata:
  clawdbot:
    emoji: 🎵
    os: [linux, darwin, win32]
    category: social
    price: 15
    tags: [tiktok, trends, viral, marketing]
  openclaw:
    requires: [python3]
    version: 1.0.0
---

# TikTok Trend Hijacker

Find trends. Go viral.

## Features

- 🎵 **Trending Hashtags** - Discover viral tags
- 📊 **Trend Analysis** - Growth rate, peak time
- 🎯 **Niche Trends** - Trends by category
- 📱 **Content Ideas** - Generate ideas from trends
- ⏰ **Timing** - Best times to post

## What You Get

| Metric | Description |
|--------|-------------|
| **Hashtag** | Trending tag name |
| **Volume** | Post count |
| **Growth** | Growth rate % |
| **Peak** | Peak time |
| **Category** | Niche category |

## Installation

```bash
cp -r tiktok-trend-hijacker ~/.openclaw/workspace/skills/
openclaw run tiktok-trend-hijacker
```

## Usage

```bash
# Get trending hashtags
openclaw run tiktok-trend-hijacker --trending

# Find trends in niche
openclaw run tiktok-trend-hijacker --niche "gaming"

# Get content ideas
openclaw run tiktok-trend-hijacker --ideas

# Best posting times
openclaw run tiktok-trend-hijacker --timing
```

## Example Output

```
🎵 TikTok Trending Now
======================

Top 10 Hashtags:
1. #fyp (2.5B views, +15%)
2. #gaming (890M views, +32%)
3. #steamdeck (45M views, +85%)
4. #nintendoswitch (120M views, +12%)
5. #retrogaming (23M views, +45%)

🎮 Gaming Trends:
- #steamdeck: 45M views (+85% 🔥)
- #emulation: 12M views (+23%)
- #speedrun: 8M views (+15%)

💡 Content Ideas:
1. "Steam Deck vs Switch OLED - Which is better?"
2. "5 Must-Have Emulators for Steam Deck"
3. "How I setup RetroArch on Steam Deck"

⏰ Best Posting Times:
- Weekdays: 18:00-21:00
- Weekends: 12:00-15:00, 19:00-22:00
```

## Pricing

- **Free:** Top 5 trending hashtags
- **Pro ($15):** Full analysis, niche trends, ideas

---

**Ride the wave.** 🎵
