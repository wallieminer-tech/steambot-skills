#!/usr/bin/env python3
"""
Pi Temperature Monitor - Monitor Raspberry Pi temps and alert on overheating
"""

import json
import subprocess
import time
from pathlib import Path
from datetime import datetime

CONFIG_FILE = Path(__file__).parent / "config.json"
LOG_FILE = Path(__file__).parent / "logs" / "temp.log"

def log(msg):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] {msg}"
    print(entry)
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG_FILE, "a") as f:
        f.write(entry + "\n")

def load_config():
    if CONFIG_FILE.exists():
        return json.loads(CONFIG_FILE.read_text())
    return {
        "hosts": [{
            "name": "your-pi",
            "ip": "100.x.x.x",
            "user": "your-username",
            "thresholds": {"cpu": 70, "gpu": 80, "board": 60}
        }],
        "check_interval": 300,
        "alert_channel": "telegram"
    }

def get_temps(host):
    """Get temperatures from Pi via SSH"""
    cmd = f"ssh {host['user']}@{host['ip']} 'cat /sys/class/thermal/thermal_zone*/temp 2>/dev/null'"
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=10)
        temps = [int(t) / 1000 for t in result.stdout.strip().split('\n') if t.strip()]
        return {
            "cpu": temps[0] if len(temps) > 0 else 0,
            "gpu": temps[1] if len(temps) > 1 else temps[0],
            "board": temps[2] if len(temps) > 2 else temps[0]
        }
    except Exception as e:
        log(f"❌ Failed to get temps for {host['name']}: {e}")
        return None

def check_pihole_status(host):
    """Check Pi-hole status"""
    cmd = f"ssh {host['user']}@{host['ip']} 'pihole status 2>/dev/null | head -5'"
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=10)
        return result.stdout.strip()
    except:
        return "Unknown"

def format_temp(temp, threshold):
    """Format temperature with status"""
    status = "✅" if temp < threshold * 0.85 else "⚠️" if temp < threshold else "🚨"
    return f"{temp:.1f}°C {status}"

def check_all_hosts():
    """Check all configured hosts"""
    config = load_config()
    alerts = []
    
    for host in config["hosts"]:
        temps = get_temps(host)
        if not temps:
            continue
        
        thresholds = host.get("thresholds", {"cpu": 70, "gpu": 80, "board": 60})
        
        log(f"📊 {host['name']} ({host['ip']})")
        log(f"├── CPU: {format_temp(temps['cpu'], thresholds['cpu'])}")
        log(f"├── GPU: {format_temp(temps['gpu'], thresholds['gpu'])}")
        log(f"└── Board: {format_temp(temps['board'], thresholds['board'])}")
        
        # Check for critical temps
        if temps["cpu"] >= thresholds["cpu"]:
            alerts.append(f"🚨 {host['name']} CPU: {temps['cpu']:.1f}°C (critical: {thresholds['cpu']}°C)")
        if temps["gpu"] >= thresholds["gpu"]:
            alerts.append(f"🚨 {host['name']} GPU: {temps['gpu']:.1f}°C (critical: {thresholds['gpu']}°C)")
        if temps["board"] >= thresholds["board"]:
            alerts.append(f"🚨 {host['name']} Board: {temps['board']:.1f}°C (critical: {thresholds['board']}°C)")
    
    return alerts

def send_alert(alerts):
    """Send alerts via Telegram"""
    if not alerts:
        return
    
    import requests
    msg = "\n".join(alerts)
    
    try:
        requests.post("http://127.0.0.1:18789/api/message", json={
            "channel": "telegram",
            "action": "send",
            "to": "YOUR_CHAT_ID",
            "message": msg
        }, timeout=5)
    except:
        pass

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Pi Temperature Monitor")
    parser.add_argument("--check", action="store_true", help="Single check")
    parser.add_argument("--daemon", action="store_true", help="Continuous monitoring")
    parser.add_argument("--pihole", action="store_true", help="Check Pi-hole status")
    args = parser.parse_args()
    
    if args.check:
        alerts = check_all_hosts()
        if alerts:
            send_alert(alerts)
    elif args.daemon:
        config = load_config()
        interval = config.get("check_interval", 300)
        log(f"🔄 Starting daemon (interval: {interval}s)")
        while True:
            alerts = check_all_hosts()
            if alerts:
                send_alert(alerts)
            time.sleep(interval)
    elif args.pihole:
        config = load_config()
        for host in config["hosts"]:
            status = check_pihole_status(host)
            print(f"📊 {host['name']}:\n{status}")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()