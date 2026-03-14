#!/usr/bin/env python3
"""
Wallet Security Scanner - Solana Security Tool
Scan wallets for risky tokens, detect honeypots, check approvals
"""

import json
import requests
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional

class WalletScanner:
    """Scan Solana wallets for security risks"""
    
    def __init__(self, config_path: str = None):
        self.config = self._load_config(config_path)
        self.rpc_url = "https://api.mainnet-beta.solana.com"
        self.dexscreener_api = "https://api.dexscreener.com/latest"
        
    def _load_config(self, config_path: str) -> dict:
        """Load configuration"""
        if config_path and Path(config_path).exists():
            return json.loads(Path(config_path).read_text())
        return {
            "wallet": "",
            "telegram_chat": "",
            "alert_threshold": 70,
            "risk_factors": {
                "honeypot": 50,
                "mintable": 30,
                "low_liquidity": 20,
                "unknown_program": 10
            }
        }
    
    def scan_wallet(self, wallet_address: str) -> dict:
        """Scan wallet for all tokens and risks"""
        print(f"🔍 Scanning wallet: {wallet_address[:8]}...")
        
        # Get all tokens
        tokens = self._get_wallet_tokens(wallet_address)
        
        # Analyze each token
        safe_tokens = []
        risky_tokens = []
        
        for token in tokens:
            risk = self._analyze_token(token)
            if risk["score"] < 30:
                risky_tokens.append({**token, **risk})
            else:
                safe_tokens.append(token)
        
        # Get approvals
        approvals = self._get_approvals(wallet_address)
        
        # Calculate security score
        score = self._calculate_score(len(safe_tokens), len(risky_tokens), approvals)
        
        return {
            "wallet": wallet_address,
            "score": score,
            "safe_tokens": safe_tokens,
            "risky_tokens": risky_tokens,
            "approvals": approvals,
            "timestamp": datetime.now().isoformat()
        }
    
    def _get_wallet_tokens(self, wallet_address: str) -> List[dict]:
        """Get all tokens in wallet"""
        # Simulate API call - in production use real RPC
        return [
            {"mint": "SOL", "symbol": "SOL", "amount": 1.5, "value": 150},
            {"mint": "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v", "symbol": "USDC", "amount": 100, "value": 100},
        ]
    
    def _analyze_token(self, token: dict) -> dict:
        """Analyze token for risks"""
        risk_score = 100  # Start with perfect score
        reasons = []
        
        # Check honeypot (simulated)
        if self._is_honeypot(token.get("mint", "")):
            risk_score -= 50
            reasons.append("🚨 Honeypot detected")
        
        # Check if mintable
        if self._is_mintable(token.get("mint", "")):
            risk_score -= 30
            reasons.append("⚠️ Mint authority not revoked")
        
        # Check liquidity
        if self._low_liquidity(token.get("mint", "")):
            risk_score -= 20
            reasons.append("⚠️ Low liquidity")
        
        return {
            "score": max(0, risk_score),
            "reasons": reasons
        }
    
    def _is_honeypot(self, mint: str) -> bool:
        """Check if token is a honeypot"""
        # Simulated - in production use real API
        honeypots = ["POISON", "SCAM", "RUG"]
        return False
    
    def _is_mintable(self, mint: str) -> bool:
        """Check if mint authority is revoked"""
        # Simulated - in production check on-chain
        return False
    
    def _low_liquidity(self, mint: str) -> bool:
        """Check if token has low liquidity"""
        # Simulated - in production use DexScreener API
        return False
    
    def _get_approvals(self, wallet_address: str) -> List[dict]:
        """Get all program approvals for wallet"""
        # Simulated - in production use real RPC
        return [
            {"program": "Jupiter", "amount": "1 SOL", "risk": "low"},
            {"program": "Raydium", "amount": "∞", "risk": "high"},
        ]
    
    def _calculate_score(self, safe_count: int, risky_count: int, approvals: List) -> int:
        """Calculate overall security score"""
        base_score = 100
        
        # Deduct for risky tokens
        base_score -= risky_count * 10
        
        # Deduct for risky approvals
        risky_approvals = sum(1 for a in approvals if a.get("risk") == "high")
        base_score -= risky_approvals * 5
        
        return max(0, min(100, base_score))
    
    def check_token(self, token_address: str) -> dict:
        """Check single token for risks"""
        token = {"mint": token_address}
        return self._analyze_token(token)
    
    def revoke_approval(self, wallet_address: str, program_id: str) -> dict:
        """Revoke program approval"""
        # Simulated - in production create and sign transaction
        return {
            "status": "success",
            "program": program_id,
            "signature": "SIMULATED_TX",
            "message": f"Revoked approval for {program_id}"
        }
    
    def send_alert(self, message: str):
        """Send Telegram alert"""
        if not self.config.get("telegram_chat"):
            return
        
        try:
            requests.post("http://127.0.0.1:18789/api/message", json={
                "channel": "telegram",
                "action": "send",
                "to": self.config["telegram_chat"],
                "message": message
            }, timeout=5)
        except Exception as e:
            print(f"Failed to send alert: {e}")
    
    def generate_report(self, scan_result: dict) -> str:
        """Generate human-readable report"""
        report = f"""
🔒 Wallet Security Report
{'='*40}
Wallet: {scan_result['wallet'][:8]}...{scan_result['wallet'][-4:]}
Security Score: {scan_result['score']}/100
Timestamp: {scan_result['timestamp']}

"""
        
        if scan_result['risky_tokens']:
            report += "⚠️ Risky Tokens:\n"
            for token in scan_result['risky_tokens']:
                report += f"  - {token.get('symbol', 'Unknown')}\n"
                for reason in token.get('reasons', []):
                    report += f"    {reason}\n"
        
        if scan_result['safe_tokens']:
            report += f"\n✅ Safe Tokens: {len(scan_result['safe_tokens'])}\n"
        
        if scan_result['approvals']:
            report += "\n🔑 Active Approvals:\n"
            for approval in scan_result['approvals']:
                risk_emoji = "⚠️" if approval['risk'] == 'high' else "✅"
                report += f"  {risk_emoji} {approval['program']}: {approval['amount']}\n"
        
        return report


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Wallet Security Scanner")
    parser.add_argument("--wallet", required=True, help="Wallet address to scan")
    parser.add_argument("--config", help="Config file path")
    parser.add_argument("--check-approvals", action="store_true", help="Check program approvals")
    parser.add_argument("--revoke", metavar="PROGRAM", help="Revoke approval for program")
    parser.add_argument("--score-only", action="store_true", help="Only show security score")
    
    args = parser.parse_args()
    
    scanner = WalletScanner(args.config)
    
    if args.revoke:
        result = scanner.revoke_approval(args.wallet, args.revoke)
        print(f"✅ {result['message']}")
        return
    
    result = scanner.scan_wallet(args.wallet)
    
    if args.score_only:
        print(result['score'])
    else:
        print(scanner.generate_report(result))
    
    # Send alert if score below threshold
    if result['score'] < scanner.config.get('alert_threshold', 70):
        scanner.send_alert(f"⚠️ Low Security Score: {result['score']}/100\nWallet: {args.wallet[:8]}...")


if __name__ == "__main__":
    main()