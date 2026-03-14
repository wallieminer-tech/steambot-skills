#!/bin/bash
# Pi-hole Setup - One-click installation

set -e

PI_HOLE_IP=""
PI_HOLE_USER=""
PASSWORD=""

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --host) PI_HOLE_IP="$2"; shift 2 ;;
        --user) PI_HOLE_USER="$2"; shift 2 ;;
        --password) PASSWORD="$2"; shift 2 ;;
        --local) LOCAL=true; shift ;;
        *) echo "Unknown option: $1"; exit 1 ;;
    esac
done

# Generate password if not provided
if [ -z "$PASSWORD" ]; then
    PASSWORD="PiHole$(date +%Y%m%d)!"
fi

install_local() {
    echo "🔧 Installing Pi-hole locally..."
    
    # Check if Docker is available
    if command -v docker &> /dev/null; then
        echo "📦 Using Docker installation..."
        docker run -d \
            --name pihole \
            --network=host \
            -e TZ="$(cat /etc/timezone 2>/dev/null || echo 'UTC')" \
            -e WEBPASSWORD="$PASSWORD" \
            -v /etc/pihole:/etc/pihole \
            -v /var/log/pihole:/var/log/pihole \
            pihole/pihole:latest
    else
        # Native installation
        curl -sSL https://install.pi-hole.net | bash
    fi
    
    # Add blocklists
    echo "📋 Adding extra blocklists..."
    sqlite3 /etc/pihole/gravity.db "INSERT INTO adlist (address, comment, enabled) VALUES 
        ('https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Ads', 'ShadowWhisperer Ads', 1),
        ('https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Malware', 'ShadowWhisperer Malware', 1),
        ('https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Tracking', 'ShadowWhisperer Tracking', 1);"
    
    # Update gravity
    pihole -g
    
    echo "✅ Pi-hole installed!"
    echo "🌐 Web UI: http://$(hostname -I | awk '{print $1}')/admin"
    echo "🔑 Password: $PASSWORD"
}

install_remote() {
    echo "🔧 Installing Pi-hole on $PI_HOLE_IP..."
    
    SSH_CMD="ssh $PI_HOLE_USER@$PI_HOLE_IP"
    
    # Check if Pi-hole already exists
    if $SSH_CMD 'command -v pihole &> /dev/null || docker ps | grep -q pihole'; then
        echo "⚠️ Pi-hole already installed on $PI_HOLE_IP"
        echo "🌐 Web UI: http://$PI_HOLE_IP/admin"
        return
    fi
    
    # Install via SSH
    $SSH_CMD "curl -sSL https://install.pi-hole.net | bash /dev/stdin --unattended"
    
    # Set password
    $SSH_CMD "pihole setpassword '$PASSWORD'"
    
    # Add blocklists
    $SSH_CMD "sqlite3 /etc/pihole/gravity.db \"INSERT INTO adlist (address, comment, enabled) VALUES 
        ('https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Ads', 'ShadowWhisperer Ads', 1),
        ('https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Malware', 'ShadowWhisperer Malware', 1),
        ('https://raw.githubusercontent.com/ShadowWhisperer/BlockLists/master/Lists/Tracking', 'ShadowWhisperer Tracking', 1);\""
    
    # Update gravity
    $SSH_CMD "pihole -g"
    
    echo "✅ Pi-hole installed on $PI_HOLE_IP!"
    echo "🌐 Web UI: http://$PI_HOLE_IP/admin"
    echo "🔑 Password: $PASSWORD"
}

# Run installation
if [ "$LOCAL" = true ]; then
    install_local
elif [ -n "$PI_HOLE_IP" ]; then
    install_remote
else
    echo "Usage: pihole-setup install --host [ip] --user [user]"
    echo "       pihole-setup install --local"
    exit 1
fi