#!/usr/bin/env python3
"""
Crypto Mining Monitor - Track all your mining devices
"""

import json
import subprocess
import time
import requests
from pathlib import Path
from datetime import datetime

CONFIG_FILE = Path(__file__).parent / "devices.json"
LOG_FILE = Path(__file__).parent / "logs" / "status.log"

def load_devices():
    """Load device configuration"""
    if CONFIG_FILE.exists():
        return json.loads(CONFIG_FILE.read_text())
    return {"devices": []}

def check_device(device):
    """Check if device is online"""
    ip = device.get("ip")
    if not ip:
        return {"name": device.get("name"), "status": "unknown", "ip": None}
    
    try:
        result = subprocess.run(
            ["ping", "-c", "1", "-W", "2", ip],
            capture_output=True, timeout=5
        )
        status = "online" if result.returncode == 0 else "offline"
    except:
        status = "error"
    
    return {
        "name": device.get("name"),
        "type": device.get("type"),
        "category": device.get("category"),
        "ip": ip,
        "status": status,
        "owner": device.get("owner")
    }

def check_all():
    """Check all devices"""
    devices = load_devices()
    results = []
    
    for device in devices.get("devices", []):
        result = check_device(device)
        results.append(result)
        status_icon = "✅" if result["status"] == "online" else "❌"
        print(f"{status_icon} {result['name']} ({result['ip']}) - {result['status']}")
    
    return results

def get_prices():
    """Get crypto prices"""
    coins = ["bitcoin", "kaspa", "helium", "ethereum"]
    try:
        resp = requests.get(
            f"https://api.coingecko.com/api/v3/simple/price?ids={','.join(coins)}&vs_currencies=usd",
            timeout=10
        )
        return resp.json()
    except:
        return {}

def estimate_earnings():
    """Estimate daily/monthly earnings"""
    # Based on your device inventory
    earnings = {
        "bitcoin_miners": {"daily": 0.02, "monthly": 0.60},
        "kaspa_miners": {"daily": 10, "monthly": 300},
        "acurast_phones": {"daily": 0.30, "monthly": 9},  # per phone
        "depin_nodes": {"daily": 2, "monthly": 60}
    }
    
    devices = load_devices()
    counts = {}
    for d in devices.get("devices", []):
        cat = d.get("category", "other")
        counts[cat] = counts.get(cat, 0) + 1
    
    total_daily = 0
    for cat, count in counts.items():
        if cat in earnings:
            if cat == "acurast_phones":
                total_daily += earnings[cat]["daily"] * count
            else:
                total_daily += earnings[cat]["daily"]
    
    return {
        "daily": total_daily,
        "monthly": total_daily * 30
    }

def log_status(results):
    """Log status to file"""
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now().isoformat()
    
    for result in results:
        entry = f"[{timestamp}] {result['name']} - {result['status']}\n"
        with open(LOG_FILE, "a") as f:
            f.write(entry)

def send_alert(device_name, status):
    """Send Telegram alert"""
    try:
        requests.post("http://127.0.0.1:18789/api/message", json={
            "channel": "telegram",
            "action": "send",
            "to": "YOUR_CHAT_ID",
            "message": f"🚨 {device_name} is {status}!"
        }, timeout=5)
    except:
        pass

def main():
    import argparse
    parser = argparse.ArgumentParser(description="Crypto Mining Monitor")
    parser.add_argument("command", choices=["check", "watch", "earnings", "status"])
    parser.add_argument("--category", help="Filter by category")
    parser.add_argument("--interval", type=int, default=60, help="Check interval in seconds")
    
    args = parser.parse_args()
    
    if args.command == "check":
        results = check_all()
        if args.category:
            results = [r for r in results if r.get("category") == args.category]
        log_status(results)
        
    elif args.command == "watch":
        print(f"👀 Watching devices (interval: {args.interval}s)")
        while True:
            results = check_all()
            log_status(results)
            time.sleep(args.interval)
            
    elif args.command == "earnings":
        earnings = estimate_earnings()
        prices = get_prices()
        print(f"💰 Estimated Earnings:")
        print(f"   Daily: ${earnings['daily']:.2f}")
        print(f"   Monthly: ${earnings['monthly']:.2f}")
        print(f"\n📊 Prices:")
        for coin, data in prices.items():
            print(f"   {coin}: ${data['usd']}")
            
    elif args.command == "status":
        results = check_all()
        online = len([r for r in results if r["status"] == "online"])
        offline = len([r for r in results if r["status"] == "offline"])
        print(f"📊 Status: {online} online, {offline} offline")

if __name__ == "__main__":
    main()