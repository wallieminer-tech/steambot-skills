#!/usr/bin/env python3
"""
NFT Floor Monitor - Track NFT collection floor prices
"""

import json
import requests
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional

class NFTMonitor:
    """Monitor NFT floor prices across marketplaces"""
    
    # Marketplace APIs (simulated)
    MARKETPLACES = {
        "magic_eden": {
            "chains": ["solana", "ethereum", "bitcoin"],
            "api": "https://api.magiceden.io/v2"
        },
        "tensor": {
            "chains": ["solana"],
            "api": "https://api.tensor.so/v1"
        },
        "opensea": {
            "chains": ["ethereum", "solana", "polygon"],
            "api": "https://api.opensea.io/v2"
        },
        "blur": {
            "chains": ["ethereum"],
            "api": "https://api.blur.io/v1"
        }
    }
    
    def __init__(self, config_path: str = None):
        self.config = self._load_config(config_path)
        self.collections = {}
        
    def _load_config(self, config_path: str) -> dict:
        if config_path and Path(config_path).exists():
            return json.loads(Path(config_path).read_text())
        return {
            "collections": [],
            "telegram_chat": "",
            "check_interval": 300
        }
    
    def get_floor_price(self, collection: str, chain: str = "solana") -> dict:
        """Get floor price for a collection"""
        # Simulated - in production use real APIs
        simulated_prices = {
            "degenerate_ape_academy": {"floor": 15.5, "currency": "SOL", "usd": 1550},
            "okay_bears": {"floor": 10.2, "currency": "SOL", "usd": 1020},
            "y00ts": {"floor": 5.8, "currency": "SOL", "usd": 580},
            "cets_on_cre": {"floor": 3.2, "currency": "SOL", "usd": 320},
            "claynosaurz": {"floor": 2.5, "currency": "SOL", "usd": 250}
        }
        
        collection_lower = collection.lower().replace(" ", "_")
        
        if collection_lower in simulated_prices:
            data = simulated_prices[collection_lower]
            return {
                "collection": collection,
                "chain": chain,
                "floor": data["floor"],
                "currency": data["currency"],
                "usd": data["usd"],
                "change_24h": 5.2,
                "change_7d": -12.8,
                "volume_24h": 450,
                "listed": 120,
                "total": 10000,
                "marketplace": "Magic Eden",
                "timestamp": datetime.now().isoformat()
            }
        
        return {"error": f"Collection {collection} not found"}
    
    def get_rarity(self, collection: str, nft_id: int) -> dict:
        """Get rarity ranking for an NFT"""
        # Simulated rarity
        rank = nft_id % 1000 + 1  # Simulated rank
        total = 10000
        
        if rank <= 100:
            tier = "Legendary"
            multiplier = 3.0
        elif rank <= 500:
            tier = "Epic"
            multiplier = 2.0
        elif rank <= 2000:
            tier = "Rare"
            multiplier = 1.5
        else:
            tier = "Common"
            multiplier = 1.0
        
        return {
            "collection": collection,
            "nft_id": nft_id,
            "rank": rank,
            "total": total,
            "percentile": rank / total * 100,
            "tier": tier,
            "value_multiplier": multiplier
        }
    
    def add_to_portfolio(self, collection: str, nft_id: int, chain: str = "solana"):
        """Add NFT to portfolio"""
        portfolio = self._load_portfolio()
        
        portfolio.append({
            "collection": collection,
            "nft_id": nft_id,
            "chain": chain,
            "added": datetime.now().isoformat()
        })
        
        self._save_portfolio(portfolio)
        return {"status": "added", "collection": collection, "nft_id": nft_id}
    
    def get_portfolio(self) -> List[dict]:
        """Get portfolio with current values"""
        portfolio = self._load_portfolio()
        
        for item in portfolio:
            floor = self.get_floor_price(item["collection"], item["chain"])
            rarity = self.get_rarity(item["collection"], item["nft_id"])
            
            if "error" not in floor:
                item["floor"] = floor["floor"]
                item["usd"] = floor["usd"]
                item["rank"] = rarity["rank"]
                item["tier"] = rarity["tier"]
                item["estimated_value"] = floor["usd"] * rarity["value_multiplier"]
        
        return portfolio
    
    def find_deals(self, collection: str, max_discount: float = 20) -> List[dict]:
        """Find undervalued NFTs"""
        # Simulated - in production scan marketplace
        deals = []
        
        for i in range(5):
            deals.append({
                "nft_id": 1000 + i * 100,
                "price": 5.0 + i * 0.5,
                "floor": 6.0,
                "rank": 50 + i * 10,
                "tier": "Rare",
                "discount": 15 - i * 2
            })
        
        return [d for d in deals if d["discount"] <= max_discount]
    
    def set_alert(self, collection: str, alert_type: str, threshold: float):
        """Set price alert"""
        alerts = self._load_alerts()
        
        alerts.append({
            "collection": collection,
            "type": alert_type,  # floor-below, floor-above, whale-buy, rare-listed
            "threshold": threshold,
            "created": datetime.now().isoformat()
        })
        
        self._save_alerts(alerts)
        return {"status": "alert_set", "collection": collection, "type": alert_type}
    
    def _load_portfolio(self) -> List[dict]:
        if Path("nft_portfolio.json").exists():
            return json.loads(Path("nft_portfolio.json").read_text())
        return []
    
    def _save_portfolio(self, portfolio: List[dict]):
        Path("nft_portfolio.json").write_text(json.dumps(portfolio, indent=2))
    
    def _load_alerts(self) -> List[dict]:
        if Path("nft_alerts.json").exists():
            return json.loads(Path("nft_alerts.json").read_text())
        return []
    
    def _save_alerts(self, alerts: List[dict]):
        Path("nft_alerts.json").write_text(json.dumps(alerts, indent=2))
    
    def format_collection_report(self, collection: str) -> str:
        """Format collection report"""
        floor = self.get_floor_price(collection)
        
        if "error" in floor:
            return f"❌ {floor['error']}"
        
        report = f"""
🖼️ {collection}

Floor: {floor['floor']} {floor['currency']} (${floor['usd']})
24h: {floor['change_24h']:+}%
7d: {floor['change_7d']:+}%
Volume: {floor['volume_24h']} {floor['currency']} (24h)
Listed: {floor['listed']} / {floor['total']} ({floor['listed']/floor['total']*100:.1f}%)

Marketplace: {floor['marketplace']}
Updated: {floor['timestamp']}
"""
        return report
    
    def format_portfolio_report(self) -> str:
        """Format portfolio report"""
        portfolio = self.get_portfolio()
        
        if not portfolio:
            return "💼 No NFTs in portfolio"
        
        report = "💼 Your NFT Portfolio\n\n"
        total_value = 0
        
        for item in portfolio:
            if "floor" in item:
                report += f"{item['collection']} #{item['nft_id']}\n"
                report += f"  Floor: {item['floor']} {item['currency']}\n"
                report += f"  Rank: #{item['rank']} ({item['tier']})\n"
                report += f"  Est. Value: ${item['estimated_value']:.0f}\n\n"
                total_value += item["estimated_value"]
        
        report += f"💰 Total Value: ${total_value:.0f}"
        return report


def main():
    import argparse
    
    parser = argparse.ArgumentParser(description="NFT Floor Monitor")
    parser.add_argument("--collection", help="Collection name")
    parser.add_argument("--chain", default="solana", help="Chain (solana, ethereum)")
    parser.add_argument("--nft-id", type=int, help="NFT ID for rarity check")
    parser.add_argument("--add", nargs=2, metavar=("COLLECTION", "NFT_ID"), help="Add to portfolio")
    parser.add_argument("--portfolio", action="store_true", help="Show portfolio")
    parser.add_argument("--deals", action="store_true", help="Find deals")
    parser.add_argument("--alert", nargs=3, metavar=("COLLECTION", "TYPE", "THRESHOLD"), help="Set alert")
    
    args = parser.parse_args()
    
    monitor = NFTMonitor()
    
    if args.collection and not args.nft_id:
        print(monitor.format_collection_report(args.collection))
    
    elif args.collection and args.nft_id:
        rarity = monitor.get_rarity(args.collection, args.nft_id)
        print(f"🎯 Rarity: #{rarity['rank']} / {rarity['total']} ({rarity['tier']})")
    
    elif args.add:
        collection, nft_id = args.add
        monitor.add_to_portfolio(collection, int(nft_id), args.chain)
        print(f"✅ Added {collection} #{nft_id} to portfolio")
    
    elif args.portfolio:
        print(monitor.format_portfolio_report())
    
    elif args.deals and args.collection:
        deals = monitor.find_deals(args.collection)
        print("🎯 Undervalued NFTs:\n")
        for deal in deals:
            print(f"#{deal['nft_id']} - {deal['price']} {floor['currency']}")
            print(f"  Rank: #{deal['rank']} ({deal['tier']})")
            print(f"  Discount: {deal['discount']}%")
            print()
    
    elif args.alert:
        collection, alert_type, threshold = args.alert
        monitor.set_alert(collection, alert_type, float(threshold))
        print(f"✅ Alert set for {collection}: {alert_type} {threshold}")
    
    else:
        # Default: show popular collections
        for col in ["degenerate_ape_academy", "okay_bears", "y00ts"]:
            print(monitor.format_collection_report(col))


if __name__ == "__main__":
    main()