---
name: content-calendar
description: Plan and schedule your content across all platforms. Social media, videos, blogs. Never miss a posting deadline.
metadata:
  clawdbot:
    emoji: 📅
    os: [linux, darwin, win32]
    category: productivity
    price: 10
    tags: [content, calendar, social-media, scheduling]
  openclaw:
    requires: [python3]
    version: 1.0.0
---

# Content Calendar

Plan. Schedule. Publish.

## Features

- 📅 **Calendar View** - See all content at a glance
- 📱 **Multi-Platform** - YouTube, TikTok, Instagram, Twitter
- ⏰ **Scheduling** - Schedule posts in advance
- 🎯 **Best Times** - Optimal posting times
- 📊 **Analytics** - Track performance
- 🔄 **Recurring** - Automate recurring posts

## Supported Platforms

| Platform | Scheduling | Analytics |
|----------|------------|-----------|
| **YouTube** | ✅ | ✅ |
| **TikTok** | ✅ | ✅ |
| **Instagram** | ✅ | ✅ |
| **Twitter/X** | ✅ | ✅ |
| **LinkedIn** | ✅ | ✅ |
| **Facebook** | ✅ | ✅ |

## Installation

```bash
cp -r content-calendar ~/.openclaw/workspace/skills/
openclaw run content-calendar
```

## Usage

```bash
# View calendar
openclaw run content-calendar

# Add content
openclaw run content-calendar --add "YouTube video" --date 2024-03-20

# Schedule post
openclaw run content-calendar --schedule "TikTok" --time "18:00"

# View analytics
openclaw run content-calendar --analytics
```

## Example Output

```
📅 Content Calendar - March 2024
==================================

Mon Tue Wed Thu Fri Sat Sun
                1   2   3
                📹   📱   📝
               YT  TT  Blog

4   5   6   7   8   9  10
📹  📱  📝  📹  📱  📝  📹
YT  TT  Blog  YT  TT  Blog  YT

11  12  13  14  15  16  17
📱  📝  📹  📱  📝  📹  📱
TT  Blog  YT  TT  Blog  YT  TT

LEGEND:
📹 YouTube
📱 TikTok/Reels
📝 Blog/Thread

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 BEST POSTING TIMES (Your Audience)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
YouTube: 18:00-20:00
TikTok: 12:00, 19:00
Instagram: 11:00, 19:00
Twitter: 09:00, 12:00, 18:00

⏰ TODAY'S SCHEDULE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
10:00 - Blog: "How to Setup Steam Deck"
14:00 - TikTok: Steam Deck Tips
19:00 - YouTube: "Best Emulators for Steam Deck"

Add content? [a]dd [v]iew [e]dit [d]elete:
```

## Content Types

| Type | Platforms | Frequency |
|------|-----------|-----------|
| **Video** | YouTube, TikTok | 3x/week |
| **Short** | TikTok, Reels | Daily |
| **Blog** | Blog, Medium | 2x/week |
| **Thread** | Twitter | 3x/week |

## Pricing

- **Free:** 1 platform, 1 week ahead
- **Pro ($10):** Unlimited platforms, unlimited scheduling

---

**Never miss a post.** 📅
