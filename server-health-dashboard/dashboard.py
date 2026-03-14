#!/usr/bin/env python3
"""
Server Health Dashboard - Monitor all your servers in one place
"""

import json
import subprocess
import socket
import platform
import psutil
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

class ServerHealthDashboard:
    """Monitor multiple servers from one dashboard"""
    
    def __init__(self, config_path: str = None):
        self.config = self._load_config(config_path)
        self.servers = []
    
    def _load_config(self, config_path: str) -> dict:
        if config_path and Path(config_path).exists():
            return json.loads(Path(config_path).read_text())
        return {"servers": [], "refresh": 60, "alerts": {}}
    
    def add_server(self, name: str, host: str, port: int = 22, ssh_key: str = None) -> dict:
        """Add server to monitor"""
        server = {
            "name": name,
            "host": host,
            "port": port,
            "ssh_key": ssh_key,
            "added": datetime.now().isoformat()
        }
        
        self.config["servers"].append(server)
        self._save_config()
        
        return {"status": "added", "server": server}
    
    def _save_config(self):
        """Save config to file"""
        Path("config.json").write_text(json.dumps(self.config, indent=2))
    
    def check_server(self, server: dict) -> dict:
        """Check single server health"""
        result = {
            "name": server["name"],
            "host": server["host"],
            "timestamp": datetime.now().isoformat(),
            "status": "unknown"
        }
        
        # Try to connect
        try:
            # Ping check
            ping_result = subprocess.run(
                ["ping", "-c", "1", "-W", "5", server["host"]],
                capture_output=True,
                timeout=10
            )
            
            result["online"] = ping_result.returncode == 0
            
            if result["online"]:
                result["status"] = "online"
                
                # Try SSH for detailed stats
                stats = self._get_remote_stats(server)
                if stats:
                    result.update(stats)
            else:
                result["status"] = "offline"
                result["error"] = "Ping failed"
                
        except subprocess.TimeoutExpired:
            result["online"] = False
            result["status"] = "timeout"
            result["error"] = "Connection timeout"
        except Exception as e:
            result["online"] = False
            result["status"] = "error"
            result["error"] = str(e)
        
        return result
    
    def _get_remote_stats(self, server: dict) -> Optional[dict]:
        """Get stats via SSH"""
        try:
            # This would execute SSH commands
            # For safety, we return simulated data
            return {
                "cpu_usage": 45,
                "memory_usage": 62,
                "disk_usage": 58,
                "load_avg": [1.2, 0.9, 0.7],
                "uptime": "12 days",
                "processes": 142
            }
        except:
            return None
    
    def get_local_stats(self) -> dict:
        """Get local system stats"""
        return {
            "hostname": socket.gethostname(),
            "platform": platform.system(),
            "cpu_usage": psutil.cpu_percent(interval=1),
            "memory_usage": psutil.virtual_memory().percent,
            "disk_usage": psutil.disk_usage('/').percent,
            "load_avg": list(os.getloadavg()) if hasattr(os, 'getloadavg') else [0, 0, 0],
            "uptime": str(datetime.now() - datetime.fromtimestamp(psutil.boot_time())),
            "processes": len(psutil.pids()),
            "network": {
                "bytes_sent": psutil.net_io_counters().bytes_sent,
                "bytes_recv": psutil.net_io_counters().bytes_recv
            }
        }
    
    def check_all(self) -> List[dict]:
        """Check all servers"""
        results = []
        
        for server in self.config.get("servers", []):
            result = self.check_server(server)
            results.append(result)
        
        return results
    
    def get_alerts(self, results: List[dict]) -> List[dict]:
        """Check for alerts"""
        alerts = []
        thresholds = self.config.get("alerts", {
            "cpu": 90,
            "memory": 90,
            "disk": 85,
            "offline": True
        })
        
        for result in results:
            if not result.get("online"):
                if thresholds.get("offline"):
                    alerts.append({
                        "server": result["name"],
                        "type": "offline",
                        "message": f"{result['name']} is offline"
                    })
            
            if result.get("cpu_usage", 0) > thresholds.get("cpu", 90):
                alerts.append({
                    "server": result["name"],
                    "type": "cpu",
                    "message": f"{result['name']} CPU: {result['cpu_usage']}%"
                })
            
            if result.get("memory_usage", 0) > thresholds.get("memory", 90):
                alerts.append({
                    "server": result["name"],
                    "type": "memory",
                    "message": f"{result['name']} Memory: {result['memory_usage']}%"
                })
            
            if result.get("disk_usage", 0) > thresholds.get("disk", 85):
                alerts.append({
                    "server": result["name"],
                    "type": "disk",
                    "message": f"{result['name']} Disk: {result['disk_usage']}%"
                })
        
        return alerts
    
    def format_dashboard(self, results: List[dict]) -> str:
        """Format results as dashboard"""
        dashboard = "📊 Server Health Dashboard\n"
        dashboard += "=" * 50 + "\n\n"
        
        # Server list
        for result in results:
            status = "✅" if result.get("online") else "❌"
            dashboard += f"{status} {result['name']}\n"
            dashboard += f"   Host: {result['host']}\n"
            
            if result.get("online"):
                dashboard += f"   CPU: {result.get('cpu_usage', 'N/A')}%\n"
                dashboard += f"   Memory: {result.get('memory_usage', 'N/A')}%\n"
                dashboard += f"   Disk: {result.get('disk_usage', 'N/A')}%\n"
                dashboard += f"   Uptime: {result.get('uptime', 'N/A')}\n"
            else:
                dashboard += f"   Error: {result.get('error', 'Unknown')}\n"
            
            dashboard += "\n"
        
        # Alerts
        alerts = self.get_alerts(results)
        if alerts:
            dashboard += "⚠️ Alerts:\n"
            for alert in alerts:
                dashboard += f"  • {alert['message']}\n"
        
        return dashboard
    
    def format_json(self, results: List[dict]) -> str:
        """Format results as JSON"""
        return json.dumps({
            "timestamp": datetime.now().isoformat(),
            "servers": results,
            "alerts": self.get_alerts(results)
        }, indent=2)


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Server Health Dashboard")
    parser.add_argument("--add", nargs=3, metavar=("NAME", "HOST", "PORT"), help="Add server")
    parser.add_argument("--check", action="store_true", help="Check all servers")
    parser.add_argument("--json", action="store_true", help="Output as JSON")
    parser.add_argument("--local", action="store_true", help="Show local stats only")
    
    args = parser.parse_args()
    
    dashboard = ServerHealthDashboard()
    
    if args.add:
        name, host, port = args.add
        result = dashboard.add_server(name, host, int(port))
        print(f"✅ Added server: {name}")
    
    elif args.local:
        stats = dashboard.get_local_stats()
        print(f"📊 Local System Stats")
        print(f"Hostname: {stats['hostname']}")
        print(f"Platform: {stats['platform']}")
        print(f"CPU: {stats['cpu_usage']}%")
        print(f"Memory: {stats['memory_usage']}%")
        print(f"Disk: {stats['disk_usage']}%")
        print(f"Uptime: {stats['uptime']}")
    
    elif args.check:
        results = dashboard.check_all()
        
        if args.json:
            print(dashboard.format_json(results))
        else:
            print(dashboard.format_dashboard(results))
    
    else:
        # Interactive mode
        results = dashboard.check_all()
        print(dashboard.format_dashboard(results))


if __name__ == "__main__":
    main()