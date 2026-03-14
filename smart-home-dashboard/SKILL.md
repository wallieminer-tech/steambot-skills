---
name: smart-home-dashboard
description: Control all your smart home devices from one dashboard. Lights, thermostats, cameras, sensors. Home Assistant on steroids.
metadata:
  clawdbot:
    emoji: 🏠
    os: [linux, darwin]
    category: iot
    price: 25
    tags: [smart-home, iot, dashboard, automation]
  openclaw:
    requires: [python3]
    version: 1.0.0
---

# Smart Home Dashboard

One dashboard. All your devices.

## Features

- 💡 **Lights** - Control all lights
- 🌡️ **Climate** - Thermostats, fans
- 📹 **Cameras** - View all cameras
- 🔒 **Security** - Locks, alarms
- 📊 **Energy** - Usage monitoring
- 🤖 **Automation** - Create scenes

## Supported Platforms

| Platform | Support | Devices |
|----------|---------|---------|
| **Home Assistant** | Full | All |
| **Philips Hue** | Native | Lights |
| **Google Home** | API | All |
| **Alexa** | API | All |
| **Tasmota** | MQTT | All |
| **Zigbee** | Bridge | All |

## Installation

```bash
cp -r smart-home-dashboard ~/.openclaw/workspace/skills/
openclaw run smart-home-dashboard
```

## Usage

```bash
# Start dashboard
openclaw run smart-home-dashboard

# Control lights
openclaw run smart-home-dashboard --lights on

# Set temperature
openclaw run smart-home-dashboard --temp 21

# View cameras
openclaw run smart-home-dashboard --cameras

# Run scene
openclaw run smart-home-dashboard --scene "movie night"
```

## Example Output

```
🏠 Smart Home Dashboard
========================

💡 LIGHTS
┌─────────┬────────┬─────────┐
│ Room    │ State  │ Bright │
├─────────┼────────┼─────────┤
│ Living  │ ON     │ 80%    │
│ Bedroom │ OFF    │ -      │
│ Kitchen │ ON     │ 100%   │
│ Office  │ ON     │ 60%    │
└─────────┴────────┴─────────┘

🌡️ CLIMATE
Temperature: 21°C (Target: 21°C)
Humidity: 45%
Mode: Heat

🔒 SECURITY
Front Door: Locked ✅
Back Door: Locked ✅
Alarm: Armed ✅

📊 ENERGY
Current: 1.2 kW
Today: 8.5 kWh
Cost: €2.04

🎬 QUICK SCENES
1. Movie Night (Dim lights, TV on)
2. Good Morning (Lights on, coffee)
3. Good Night (All off, alarm)
4. Away (All off, alarm, cameras)

Choose scene [1-4]: 
```

## Automation

Create custom automations:

```json
{
  "name": "Morning Routine",
  "trigger": "time: 07:00",
  "actions": [
    {"device": "bedroom_light", "action": "on", "brightness": 50},
    {"device": "kitchen_light", "action": "on", "brightness": 100},
    {"device": "thermostat", "action": "set", "temp": 21},
    {"device": "coffee_maker", "action": "on"}
  ]
}
```

## Pricing

- **Free:** 5 devices
- **Pro ($25):** Unlimited devices, scenes, automation

---

**Control everything.** 🏠
