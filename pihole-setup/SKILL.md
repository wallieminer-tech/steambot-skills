---
name: pihole-setup
description: One-click Pi-hole DNS ad blocker setup for Raspberry Pi and Linux. Installs Pi-hole, configures blocklists, sets up Tailscale integration, and secures your network. Includes auto-detection of existing Pi-hole.
metadata:
  openclaw:
    requires:
      bins: ["ssh", "curl"]
      env:
        - PI_HOLE_IP (optional, auto-detected)
    install:
      - id: curl
        kind: bin
        package: curl
---

# Pi-hole Setup

Network-wide ad blocking in 5 minutes. No more ads on any device in your network.

## Features

- **One-Command Install** — Detects Pi or Linux, installs Pi-hole automatically
- **Blocklists** — 800K+ ad domains blocked out of the box
- **Tailscale Integration** — Access Pi-hole from anywhere
- **Auto-Detection** — Finds existing Pi-hole installations
- **DNS Over HTTPS** — Secure DNS queries
- **Dashboard** — Web UI at `http://[IP]/admin`

## Quick Start

```bash
# Install Pi-hole on remote device
pihole-setup install --host pihole --user wal

# Or install locally
pihole-setup install --local
```

## What It Does

1. **Detects OS** — Raspberry Pi OS, Ubuntu, Debian, Fedora
2. **Installs Pi-hole** — Via official installer or Docker
3. **Configures blocklists** — Ads, malware, tracking
4. **Sets password** — Secure admin access
5. **Tailscale** — Optional VPN for remote access
6. **DNS Setup** — Points router/devices to Pi-hole

## Blocklists Included

| Category | Domains | Source |
|----------|---------|--------|
| Ads | 400K+ | StevenBlack, ShadowWhisperer |
| Malware | 400K+ | Blocklist Project |
| Tracking | 100K+ | AdGuard, ShadowWhisperer |
| **Total** | **866K+** | Combined |

## Commands

```bash
# Install
pihole-setup install --host [ip/host] --user [user]

# Status
pihole-setup status

# Update blocklists
pihole-setup update

# Add custom blocklist
pihole-setup add-blocklist [url]

# Whitelist domain
pihole-setup whitelist [domain]

# View logs
pihole-setup logs
```

## Configuration

Default blocklists can be customized in `config.json`:

```json
{
  "blocklists": [
    "https://raw.githubusercontent.com/StevenBlack/hosts/master/hosts",
    "https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Ads"
  ],
  "password": "auto",
  "tailscale": true
}
```

## Requirements

- Raspberry Pi or Linux server
- Root/sudo access
- Port 53 available (DNS)
- Port 80 available (web UI)

## After Install

1. **Set DNS on router** — Point to Pi-hole IP
2. **Visit admin panel** — `http://[pi-hole-ip]/admin`
3. **Login** — Password shown in install output
4. **Check stats** — See blocked queries in real-time

## Troubleshooting

| Issue | Solution |
|-------|----------|
| DNS not blocking | Check router DNS settings |
| Web UI not loading | Port 80 in use? Check `pihole-FTL` |
| Docker conflicts | Stop Docker, use native install |
| IPv6 leaks | Disable IPv6 DNS on router |

## Files

- `install.sh` — Main installer
- `config.json` — Blocklists and settings
- `logs/pihole-setup.log` — Install logs