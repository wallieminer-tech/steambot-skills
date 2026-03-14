#!/usr/bin/env python3
"""
DeFi Yield Tracker - Find the best yields across protocols
"""

import json
import requests
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

class YieldTracker:
    """Track DeFi yields across multiple protocols"""
    
    # Protocol data (simulated - in production use real APIs)
    PROTOCOLS = {
        "solana": {
            "marinade": {"apy": 8.5, "tvl": 500000000, "risk": "low"},
            "raydium": {"apy": 15.8, "tvl": 80000000, "risk": "medium"},
            "orca": {"apy": 12.3, "tvl": 120000000, "risk": "medium"},
            "jupiter": {"apy": 8.2, "tvl": 200000000, "risk": "low"},
            "drift": {"apy": 25.2, "tvl": 25000000, "risk": "high"}
        },
        "ethereum": {
            "lido": {"apy": 4.2, "tvl": 15000000000, "risk": "low"},
            "aave": {"apy": 3.5, "tvl": 8000000000, "risk": "low"},
            "uniswap": {"apy": 12.5, "tvl": 5000000000, "risk": "medium"},
            "curve": {"apy": 8.3, "tvl": 3000000000, "risk": "low"},
            "convex": {"apy": 15.2, "tvl": 2000000000, "risk": "medium"}
        }
    }
    
    def __init__(self, config_path: str = None):
        self.config = self._load_config(config_path)
        self.positions = []
        
    def _load_config(self, config_path: str) -> dict:
        if config_path and Path(config_path).exists():
            return json.loads(Path(config_path).read_text())
        return {
            "chains": ["solana", "ethereum"],
            "min_apy": 5,
            "min_tvl": 1000000,
            "telegram_chat": ""
        }
    
    def get_best_yields(self, token: str, chain: str = None) -> List[dict]:
        """Find best yields for a token"""
        results = []
        
        for chain_name, protocols in self.PROTOCOLS.items():
            if chain and chain_name != chain:
                continue
            
            for protocol, data in protocols.items():
                if data["apy"] >= self.config.get("min_apy", 5):
                    results.append({
                        "chain": chain_name,
                        "protocol": protocol,
                        "apy": data["apy"],
                        "tvl": data["tvl"],
                        "risk": data["risk"]
                    })
        
        # Sort by APY descending
        results.sort(key=lambda x: x["apy"], reverse=True)
        return results
    
    def add_position(self, protocol: str, amount: float, token: str, chain: str = "solana"):
        """Add a position to track"""
        self.positions.append({
            "protocol": protocol,
            "amount": amount,
            "token": token,
            "chain": chain,
            "added": datetime.now().isoformat()
        })
        self._save_positions()
    
    def _save_positions(self):
        """Save positions to file"""
        Path("positions.json").write_text(json.dumps(self.positions, indent=2))
    
    def _load_positions(self):
        """Load positions from file"""
        if Path("positions.json").exists():
            self.positions = json.loads(Path("positions.json").read_text())
    
    def get_positions(self) -> List[dict]:
        """Get all positions with current yields"""
        self._load_positions()
        
        for pos in self.positions:
            chain = pos["chain"]
            protocol = pos["protocol"]
            
            if chain in self.PROTOCOLS and protocol in self.PROTOCOLS[chain]:
                data = self.PROTOCOLS[chain][protocol]
                pos["current_apy"] = data["apy"]
                pos["daily_yield"] = pos["amount"] * (data["apy"] / 100 / 365)
                pos["monthly_yield"] = pos["amount"] * (data["apy"] / 100 / 12)
        
        return self.positions
    
    def calculate_earnings(self, amount: float, token: str, protocol: str, chain: str = "solana") -> dict:
        """Calculate potential earnings"""
        if chain in self.PROTOCOLS and protocol in self.PROTOCOLS[chain]:
            data = self.PROTOCOLS[chain][protocol]
            apy = data["apy"]
            
            return {
                "protocol": protocol,
                "amount": amount,
                "token": token,
                "apy": apy,
                "daily": amount * (apy / 100 / 365),
                "weekly": amount * (apy / 100 / 52),
                "monthly": amount * (apy / 100 / 12),
                "yearly": amount * (apy / 100)
            }
        
        return {"error": f"Protocol {protocol} not found on {chain}"}
    
    def set_alert(self, chain: str, protocol: str, threshold: float):
        """Set APY change alert"""
        # Store alert configuration
        alert = {
            "chain": chain,
            "protocol": protocol,
            "threshold": threshold,
            "created": datetime.now().isoformat()
        }
        
        alerts = []
        if Path("alerts.json").exists():
            alerts = json.loads(Path("alerts.json").read_text())
        
        alerts.append(alert)
        Path("alerts.json").write_text(json.dumps(alerts, indent=2))
        
        return alert
    
    def format_yield_report(self, yields: List[dict]) -> str:
        """Format yield report for display"""
        report = "💰 Best Yields\n\n"
        report += "Protocol | APY | TVL | Risk\n"
        report += "---------|-----|-----|------\n"
        
        for y in yields[:10]:
            risk_emoji = "✅" if y["risk"] == "low" else "⚠️" if y["risk"] == "medium" else "🔴"
            tvl_m = y["tvl"] / 1_000_000
            report += f"{y['protocol']} | {y['apy']}% | ${tvl_m:.0f}M | {risk_emoji}\n"
        
        return report
    
    def format_positions_report(self) -> str:
        """Format positions report"""
        positions = self.get_positions()
        
        if not positions:
            return "📊 No positions tracked"
        
        report = "📊 Your DeFi Positions\n\n"
        total_daily = 0
        total_monthly = 0
        
        for pos in positions:
            apy = pos.get("current_apy", 0)
            daily = pos.get("daily_yield", 0)
            monthly = pos.get("monthly_yield", 0)
            
            report += f"{pos['protocol']} | {pos['amount']} {pos['token']} | {apy}% | Daily: {daily:.4f}\n"
            total_daily += daily
            total_monthly += monthly
        
        report += f"\n💰 Total Daily: {total_daily:.4f} | Monthly: {total_monthly:.4f}"
        return report


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="DeFi Yield Tracker")
    parser.add_argument("--token", help="Token to find yields for")
    parser.add_argument("--chain", help="Chain to search (solana, ethereum)")
    parser.add_argument("--find-best", action="store_true", help="Find best yields")
    parser.add_argument("--add-position", nargs=3, metavar=("PROTOCOL", "AMOUNT", "TOKEN"), help="Add position")
    parser.add_argument("--positions", action="store_true", help="Show positions")
    parser.add_argument("--calculate", nargs=3, metavar=("AMOUNT", "TOKEN", "PROTOCOL"), help="Calculate earnings")
    
    args = parser.parse_args()
    
    tracker = YieldTracker()
    
    if args.find_best and args.token:
        yields = tracker.get_best_yields(args.token, args.chain)
        print(tracker.format_yield_report(yields))
    
    elif args.add_position:
        protocol, amount, token = args.add_position
        tracker.add_position(protocol, float(amount), token)
        print(f"✅ Added position: {amount} {token} in {protocol}")
    
    elif args.positions:
        print(tracker.format_positions_report())
    
    elif args.calculate:
        amount, token, protocol = args.calculate
        earnings = tracker.calculate_earnings(float(amount), token, protocol)
        print(f"💰 Earnings for {amount} {token} in {protocol}:")
        print(f"   Daily: {earnings['daily']:.6f}")
        print(f"   Monthly: {earnings['monthly']:.6f}")
        print(f"   Yearly: {earnings['yearly']:.6f}")
    
    else:
        # Default: show all yields
        yields = tracker.get_best_yields("SOL")
        print(tracker.format_yield_report(yields))


if __name__ == "__main__":
    main()