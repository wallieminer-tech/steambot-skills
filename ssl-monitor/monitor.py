#!/usr/bin/env python3
"""
SSL Certificate Monitor - Track certificate expiry dates
"""

import json
import ssl
import socket
from datetime import datetime
from pathlib import Path

class SSLMonitor:
    """Monitor SSL certificate expiry"""
    
    def __init__(self, config_path: str = None):
        self.config = self._load_config(config_path)
    
    def _load_config(self, config_path: str) -> dict:
        if config_path and Path(config_path).exists():
            return json.loads(Path(config_path).read_text())
        return {"domains": [], "alert_days": [30, 14, 7, 1]}
    
    def check_domain(self, domain: str, port: int = 443) -> dict:
        """Check SSL certificate for a domain"""
        result = {
            "domain": domain,
            "port": port,
            "valid": False,
            "error": None
        }
        
        try:
            # Connect and get certificate
            context = ssl.create_default_context()
            with socket.create_connection((domain, port), timeout=10) as sock:
                with context.wrap_socket(sock, server_hostname=domain) as ssock:
                    cert = ssock.getpeercert()
            
            # Parse certificate
            result["subject"] = dict(x[0] for x in cert.get("subject", ()))
            result["issuer"] = dict(x[0] for x in cert.get("issuer", ()))
            result["version"] = cert.get("version")
            result["serial"] = cert.get("serialNumber")
            
            # Get validity dates
            not_before = cert.get("notBefore")
            not_after = cert.get("notAfter")
            
            if not_before and not_after:
                result["valid_from"] = not_before
                result["valid_until"] = not_after
                
                # Calculate days until expiry
                expiry = datetime.strptime(not_after, "%b %d %H:%M:%S %Y %Z")
                days_left = (expiry - datetime.now()).days
                result["days_left"] = days_left
                result["valid"] = days_left > 0
            
            # Get SANs
            result["sans"] = []
            for ext in cert.get("extensions", ()):
                if ext[0] == "subjectAltName":
                    for san in ext[1]:
                        result["sans"].append(san[1])
            
        except Exception as e:
            result["error"] = str(e)
        
        return result
    
    def check_all(self) -> list:
        """Check all configured domains"""
        results = []
        for domain_config in self.config.get("domains", []):
            domain = domain_config.get("domain")
            if domain:
                result = self.check_domain(domain)
                result["config"] = domain_config
                results.append(result)
        return results
    
    def needs_alert(self, result: dict) -> bool:
        """Check if domain needs alert"""
        if not result.get("valid"):
            return True
        
        days_left = result.get("days_left", 0)
        alert_days = result.get("config", {}).get("alert_days", self.config.get("alert_days", [30, 14, 7, 1]))
        
        return any(days_left <= d for d in alert_days)
    
    def generate_report(self, results: list) -> str:
        """Generate status report"""
        report = "🔒 SSL Certificate Status\n\n"
        
        for result in results:
            if result.get("error"):
                report += f"❌ {result['domain']}: ERROR - {result['error']}\n"
            elif result.get("valid"):
                days = result.get("days_left", 0)
                status = "✅" if days > 30 else "⚠️" if days > 7 else "🔴"
                report += f"{status} {result['domain']}: {days} days left\n"
            else:
                report += f"🔴 {result['domain']}: EXPIRED\n"
        
        return report


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="SSL Certificate Monitor")
    parser.add_argument("--domain", help="Domain to check")
    parser.add_argument("--file", help="File with domains (one per line)")
    parser.add_argument("--alert-days", type=int, default=30, help="Alert if days left <= this")
    
    args = parser.parse_args()
    
    monitor = SSLMonitor()
    
    if args.domain:
        result = monitor.check_domain(args.domain)
        print(monitor.generate_report([result]))
    elif args.file:
        domains = Path(args.file).read_text().strip().split("\n")
        results = [monitor.check_domain(d) for d in domains]
        print(monitor.generate_report(results))


if __name__ == "__main__":
    main()