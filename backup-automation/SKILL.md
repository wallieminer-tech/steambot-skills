---
name: backup-automation
description: Automated backups to Google Drive, Dropbox, or local storage. Schedule backups, encrypt sensitive files, retention policies, and restore on demand. Never lose data again.
metadata:
  openclaw:
    requires:
      bins: ["rclone", "gpg"]
      env:
        - RCLONE_CONFIG (path to rclone.conf)
        - BACKUP_ENCRYPTION_KEY (optional)
    install:
      - id: rclone
        kind: bin
        package: rclone
---

# Backup Automation

Set-and-forget backups. Your data, automatically protected.

## Features

- **Multiple Destinations** — Google Drive, Dropbox, S3, local
- **Encryption** — AES-256 encryption for sensitive files
- **Retention Policies** — Keep daily, weekly, monthly backups
- **Scheduling** — Cron-style scheduling
- **Incremental Backups** — Only sync changes
- **Restore** — Easy restore from any backup

## Quick Start

```bash
# Setup Google Drive backup
backup-automation setup --destination gdrive

# Backup a folder
backup-automation backup /path/to/folder

# Schedule daily backup
backup-automation schedule --daily --time 02:00

# Restore from backup
backup-automation restore --date 2026-03-14
```

## Commands

### Setup

```bash
# Setup Google Drive
backup-automation setup --destination gdrive

# Setup Dropbox
backup-automation setup --destination dropbox

# Setup S3
backup-automation setup --destination s3 --bucket my-bucket

# Setup local backup
backup-automation setup --destination /mnt/backup
```

### Backup

```bash
# Backup folder
backup-automation backup /home/user/documents

# Backup with encryption
backup-automation backup /home/user/wallet --encrypt

# Backup specific files
backup-automation backup --files "*.json,*.md"

# Backup entire home
backup-automation backup /home/user --exclude ".cache,Downloads"
```

### Schedule

```bash
# Daily backup at 2 AM
backup-automation schedule --daily --time 02:00

# Weekly backup (Sunday)
backup-automation schedule --weekly --day sunday

# Monthly backup
backup-automation schedule --monthly --day 1

# View schedules
backup-automation schedule --list

# Remove schedule
backup-automation schedule --remove [id]
```

### Restore

```bash
# List available backups
backup-automation list

# Restore latest
backup-automation restore

# Restore specific date
backup-automation restore --date 2026-03-14

# Restore specific file
backup-automation restore --file wallet.key --date 2026-03-14

# Restore to different location
backup-automation restore --date 2026-03-14 --destination /tmp/restore
```

## Configuration

`config.json`:

```json
{
  "destinations": {
    "gdrive": {
      "type": "google",
      "remote": "gdrive:",
      "path": "/backups"
    },
    "dropbox": {
      "type": "dropbox",
      "remote": "dropbox:",
      "path": "/backups"
    },
    "local": {
      "type": "local",
      "path": "/mnt/backup-drive"
    }
  },
  "encryption": {
    "enabled": true,
    "algorithm": "aes256",
    "key_file": "~/.backup-key"
  },
  "retention": {
    "daily": 7,
    "weekly": 4,
    "monthly": 12
  },
  "excludes": [
    ".cache",
    ".local/share/Trash",
    "Downloads",
    "node_modules"
  ]
}
```

## Retention Policy

Default retention:
- **Daily backups** — Keep last 7 days
- **Weekly backups** — Keep last 4 weeks
- **Monthly backups** — Keep last 12 months
- **Yearly backups** — Keep last 3 years

Older backups are automatically deleted.

## Encryption

```bash
# Generate encryption key
backup-automation keygen

# Backup with encryption
backup-automation backup /path/to/sensitive --encrypt

# Restore encrypted backup
backup-automation restore --date 2026-03-14 --decrypt
```

## Examples

### Backup Trading Wallet

```bash
# One-time backup
backup-automation backup /home/deck/.openclaw/workspace/trading-daemon/wallet.key --encrypt --destination gdrive

# Schedule daily wallet backup
backup-automation schedule --daily --time 03:00 --path /home/deck/.openclaw/workspace/trading-daemon/wallet.key --encrypt
```

### Backup OpenClaw Workspace

```bash
# Full workspace backup
backup-automation backup /home/deck/.openclaw --destination gdrive --exclude "logs,*.log"

# Incremental (only changes)
backup-automation backup /home/deck/.openclaw --incremental
```

## Requirements

- `rclone` for cloud storage
- `gpg` for encryption (optional)
- `cron` for scheduling

## Files

- `backup.sh` — Main backup script
- `config.json` — Destinations and settings
- `retention.py` — Retention policy manager
- `logs/backup.log` — Backup history