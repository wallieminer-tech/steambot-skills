---
name: tailscale-manager
description: Manage Tailscale VPN networks from CLI. Setup new devices, check status, manage ACLs, share nodes, and monitor connectivity. Perfect for homelab and remote access.
metadata:
  openclaw:
    requires:
      bins: ["tailscale"]
      env:
        - TAILSCALE_AUTH_KEY (optional)
    install:
      - id: tailscale
        kind: bin
        package: tailscale
---

# Tailscale Manager

VPN management made simple. Connect all your devices securely.

## Features

- **One-Command Setup** — Install and connect devices
- **Status Dashboard** — See all connected nodes
- **ACL Management** — Control who can access what
- **Node Sharing** — Share nodes with team members
- **Exit Nodes** — Route traffic through specific device
- **DNS Integration** — Use Pi-hole with Tailscale

## Quick Start

```bash
# Install on current device
tailscale-manager install

# Install on remote device
tailscale-manager install --host [ip] --user [user]

# Check network status
tailscale-manager status

# List all nodes
tailscale-manager nodes
```

## Commands

### Install

```bash
# Install and authenticate
tailscale-manager install

# Install with auth key
tailscale-manager install --auth-key [key]

# Install on remote device
tailscale-manager install --host [ip] --user [user] --auth-key [key]
```

### Status

```bash
# Network status
tailscale-manager status

# Check specific node
tailscale-manager status --node [name]

# Ping test
tailscale-manager ping --node [name]
```

### ACLs

```bash
# List ACL rules
tailscale-manager acl list

# Add rule
tailscale-manager acl add --source [tag] --dest [tag] --port [port]

# Remove rule
tailscale-manager acl remove --id [id]

# Apply ACL file
tailscale-manager acl apply --file acl.json
```

### Exit Nodes

```bash
# List exit nodes
tailscale-manager exit-nodes

# Use as exit node
tailscale-manager exit-node --use [node-name]

# Stop using exit node
tailscale-manager exit-node --stop
```

### DNS

```bash
# Set Pi-hole as DNS
tailscale-manager dns --pihole [ip]

# Set custom DNS
tailscale-manager dns --server [ip]

# View DNS config
tailscale-manager dns --show
```

## Node Management

```bash
# List all nodes
tailscale-manager nodes

# Rename node
tailsale-manager rename --node [id] --name [new-name]

# Remove node
tailscale-manager remove --node [id]

# Share node
tailscale-manager share --node [id] --email [email]
```

## Example: Pi-hole Setup

```bash
# Install Tailscale on Pi
tailscale-manager install --host pihole --user wal

# Set Pi-hole as network DNS
tailscale-manager dns --pihole 100.x.x.x

# All devices now use Pi-hole for DNS
tailscale-manager status
```

## ACL Configuration

`acl.json` example:

```json
{
  "acls": [
    {"action": "accept", "src": ["tag:server"], "dst": ["*:*"]},
    {"action": "accept", "src": ["tag:client"], "dst": ["tag:server:22,80,443"]},
    {"action": "accept", "src": ["tag:admin"], "dst": ["*:*"]}
  ],
  "tagOwners": {
    "tag:server": ["autogroup:admin"],
    "tag:client": ["autogroup:member"],
    "tag:admin": ["wal@wallieminer.com"]
  }
}
```

## Requirements

- Tailscale account (free for personal use)
- Auth key from admin console
- Root/sudo access for installation

## Files

- `install.sh` — Installation script
- `config.json` — Network settings
- `acl.json` — ACL rules