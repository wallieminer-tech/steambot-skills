#!/usr/bin/env python3
"""
Uptime Tracker - Multi-service availability monitoring
"""

import json
import time
import socket
import requests
from datetime import datetime
from pathlib import Path

class UptimeTracker:
    """Track uptime for multiple services"""
    
    def __init__(self, config_path: str = None):
        self.config = self._load_config(config_path)
    
    def _load_config(self, config_path: str) -> dict:
        if config_path and Path(config_path).exists():
            return json.loads(Path(config_path).read_text())
        return {"services": []}
    
    def check_http(self, url: str, timeout: int = 10) -> dict:
        """Check HTTP/HTTPS service"""
        result = {
            "url": url,
            "type": "https" if url.startswith("https") else "http",
            "timestamp": datetime.now().isoformat()
        }
        
        try:
            start = time.time()
            response = requests.get(url, timeout=timeout, verify=True)
            elapsed = time.time() - start
            
            result["status"] = "online"
            result["status_code"] = response.status_code
            result["response_time"] = round(elapsed * 1000)  # ms
            result["valid"] = response.status_code < 400
            
        except requests.exceptions.Timeout:
            result["status"] = "timeout"
            result["error"] = "Connection timeout"
            result["valid"] = False
            
        except requests.exceptions.SSLError as e:
            result["status"] = "ssl_error"
            result["error"] = str(e)
            result["valid"] = False
            
        except Exception as e:
            result["status"] = "offline"
            result["error"] = str(e)
            result["valid"] = False
        
        return result
    
    def check_tcp(self, host: str, port: int, timeout: int = 5) -> dict:
        """Check TCP port"""
        result = {
            "host": host,
            "port": port,
            "type": "tcp",
            "timestamp": datetime.now().isoformat()
        }
        
        try:
            start = time.time()
            sock = socket.create_connection((host, port), timeout=timeout)
            elapsed = time.time() - start
            sock.close()
            
            result["status"] = "online"
            result["response_time"] = round(elapsed * 1000)
            result["valid"] = True
            
        except socket.timeout:
            result["status"] = "timeout"
            result["error"] = "Connection timeout"
            result["valid"] = False
            
        except Exception as e:
            result["status"] = "offline"
            result["error"] = str(e)
            result["valid"] = False
        
        return result
    
    def check_service(self, service: dict) -> dict:
        """Check a service based on type"""
        url = service.get("url", "")
        service_type = service.get("type", "https")
        
        if url.startswith(("http://", "https://")):
            return self.check_http(url, service.get("timeout", 10))
        elif service_type == "tcp":
            return self.check_tcp(
                service.get("host", ""),
                service.get("port", 80),
                service.get("timeout", 5)
            )
        
        return {"error": "Unknown service type", "valid": False}
    
    def check_all(self) -> list:
        """Check all configured services"""
        results = []
        for service in self.config.get("services", []):
            result = self.check_service(service)
            result["service"] = service.get("name", "Unknown")
            results.append(result)
        return results
    
    def generate_report(self, results: list) -> str:
        """Generate status report"""
        report = "✅ Service Status Dashboard\n\n"
        
        online = sum(1 for r in results if r.get("valid"))
        total = len(results)
        
        for result in results:
            name = result.get("service", "Unknown")
            if result.get("valid"):
                response_time = result.get("response_time", "?")
                report += f"✅ {name}: Online ({response_time}ms)\n"
            else:
                error = result.get("error", "Unknown error")
                report += f"❌ {name}: Offline - {error}\n"
        
        report += f"\n📊 Overall: {online}/{total} online ({online/total*100:.1f}%)"
        return report


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="Uptime Tracker")
    parser.add_argument("--url", help="URL to check")
    parser.add_argument("--file", help="File with URLs (one per line)")
    parser.add_argument("--tcp", help="TCP check (host:port)")
    
    args = parser.parse_args()
    
    tracker = UptimeTracker()
    
    if args.url:
        result = tracker.check_http(args.url)
        if result.get("valid"):
            print(f"✅ {args.url}: Online ({result['response_time']}ms)")
        else:
            print(f"❌ {args.url}: Offline - {result.get('error', 'Unknown')}")
    
    elif args.tcp:
        host, port = args.tcp.split(":")
        result = tracker.check_tcp(host, int(port))
        if result.get("valid"):
            print(f"✅ {host}:{port}: Online ({result['response_time']}ms)")
        else:
            print(f"❌ {host}:{port}: Offline - {result.get('error', 'Unknown')}")
    
    elif args.file:
        urls = Path(args.file).read_text().strip().split("\n")
        results = [tracker.check_http(url) for url in urls if url]
        print(tracker.generate_report(results))


if __name__ == "__main__":
    main()