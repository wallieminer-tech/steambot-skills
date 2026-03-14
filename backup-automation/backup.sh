#!/bin/bash
# Backup Automation - Automated backups with encryption

set -e

DESTINATION=""
ENCRYPT=false
FILES=""

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        backup) COMMAND="backup"; shift ;;
        restore) COMMAND="restore"; shift ;;
        schedule) COMMAND="schedule"; shift ;;
        setup) COMMAND="setup"; shift ;;
        list) COMMAND="list"; shift ;;
        --destination) DESTINATION="$2"; shift 2 ;;
        --encrypt) ENCRYPT=true; shift ;;
        --files) FILES="$2"; shift 2 ;;
        --date) DATE="$2"; shift 2 ;;
        --daily) SCHEDULE="daily"; shift ;;
        --weekly) SCHEDULE="weekly"; shift ;;
        --time) TIME="$2"; shift 2 ;;
        *) shift ;;
    esac
done

BACKUP_DIR="$HOME/.backups"
CONFIG_FILE="$HOME/.backup-config.json"

setup_gdrive() {
    echo "🔧 Setting up Google Drive backup..."
    
    # Check if rclone is configured
    if ! rclone listremotes | grep -q "gdrive"; then
        echo "📝 Configure rclone for Google Drive:"
        rclone config
    fi
    
    # Create config
    mkdir -p "$BACKUP_DIR"
    cat > "$CONFIG_FILE" << EOF
{
    "destination": "gdrive",
    "remote": "gdrive:",
    "path": "/backups",
    "encrypt": false,
    "retention": {
        "daily": 7,
        "weekly": 4,
        "monthly": 12
    }
}
EOF
    
    echo "✅ Google Drive backup configured!"
}

setup_dropbox() {
    echo "🔧 Setting up Dropbox backup..."
    
    if ! rclone listremotes | grep -q "dropbox"; then
        echo "📝 Configure rclone for Dropbox:"
        rclone config
    fi
    
    mkdir -p "$BACKUP_DIR"
    cat > "$CONFIG_FILE" << EOF
{
    "destination": "dropbox",
    "remote": "dropbox:",
    "path": "/backups",
    "encrypt": false
}
EOF
    
    echo "✅ Dropbox backup configured!"
}

backup_files() {
    local source="$1"
    local dest_type=$(jq -r '.destination' "$CONFIG_FILE" 2>/dev/null || echo "local")
    
    echo "📦 Backing up $source..."
    
    # Create backup name with date
    local backup_name="backup-$(date +%Y-%m-%d-%H%M%S)"
    local backup_path="$BACKUP_DIR/$backup_name"
    
    mkdir -p "$backup_path"
    
    # Copy files
    if [ -d "$source" ]; then
        cp -r "$source"/* "$backup_path/"
    else
        cp "$source" "$backup_path/"
    fi
    
    # Encrypt if requested
    if [ "$ENCRYPT" = true ]; then
        echo "🔒 Encrypting backup..."
        tar -czf - -C "$BACKUP_DIR" "$backup_name" | \
            gpg --symmetric --cipher-algo AES256 -o "$backup_path.tar.gpg"
        rm -rf "$backup_path"
        backup_path="$backup_path.tar.gpg"
    fi
    
    # Upload to destination
    case "$dest_type" in
        gdrive)
            rclone copy "$backup_path" "gdrive:/backups/$backup_name"
            ;;
        dropbox)
            rclone copy "$backup_path" "dropbox:/backups/$backup_name"
            ;;
        local)
            # Already local
            ;;
    esac
    
    echo "✅ Backup complete: $backup_name"
}

restore_backup() {
    local date="$1"
    local dest_type=$(jq -r '.destination' "$CONFIG_FILE" 2>/dev/null || echo "local")
    
    echo "📥 Restoring backup from $date..."
    
    local backup_path="$BACKUP_DIR/backup-$date"
    
    case "$dest_type" in
        gdrive)
            rclone copy "gdrive:/backups/backup-$date" "$backup_path"
            ;;
        dropbox)
            rclone copy "dropbox:/backups/backup-$date" "$backup_path"
            ;;
    esac
    
    # Decrypt if needed
    if [ -f "$backup_path.tar.gpg" ]; then
        echo "🔓 Decrypting backup..."
        gpg -d "$backup_path.tar.gpg" | tar -xzf - -C "$BACKUP_DIR"
        rm "$backup_path.tar.gpg"
        backup_path="$BACKUP_DIR/backup-$date"
    fi
    
    echo "✅ Restored to $backup_path"
}

schedule_backup() {
    local schedule="$1"
    local time="${TIME:-02:00}"
    
    echo "📅 Scheduling $schedule backup..."
    
    case "$schedule" in
        daily)
            echo "0 $time * * * $HOME/.local/bin/backup-automation backup \$HOME" | crontab -
            ;;
        weekly)
            echo "0 $time * * 0 $HOME/.local/bin/backup-automation backup \$HOME" | crontab -
            ;;
    esac
    
    echo "✅ Scheduled $schedule backup at $time"
}

# Run command
case "$COMMAND" in
    setup)
        case "$DESTINATION" in
            gdrive) setup_gdrive ;;
            dropbox) setup_dropbox ;;
            *) echo "Usage: backup-automation setup --destination [gdrive|dropbox|local]" ;;
        esac
        ;;
    backup)
        backup_files "${FILES:-$HOME}"
        ;;
    restore)
        restore_backup "$DATE"
        ;;
    schedule)
        schedule_backup "$SCHEDULE"
        ;;
    list)
        echo "📋 Available backups:"
        ls -la "$BACKUP_DIR" 2>/dev/null || echo "No backups found"
        ;;
    *)
        echo "Usage: backup-automation [backup|restore|schedule|setup|list]"
        ;;
esac