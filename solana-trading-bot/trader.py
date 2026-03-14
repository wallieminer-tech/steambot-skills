#!/usr/bin/env python3
"""
Trading Bot - Auto-buy dips, monitor positions
Strategy: Buy at -75% from ATH, Sell at +75% profit
"""

import json
import os
import time
import requests
from pathlib import Path
from datetime import datetime
from solders.keypair import Keypair

# Config - Edit these paths for your setup
DAEMON_DIR = Path(__file__).parent
WALLET_FILE = DAEMON_DIR / "wallet.key"
WATCHLIST_FILE = DAEMON_DIR / "watchlist.json"
STATE_FILE = DAEMON_DIR / "trade_state.json"
LOG_FILE = DAEMON_DIR / "logs" / "trader.log"

# Telegram alert - Set your chat ID in watchlist.json
TELEGRAM_CHAT = ""  # Will be loaded from watchlist.json
GATEWAY_URL = "http://127.0.0.1:18789/api/message"

# Jupiter API for swaps
JUPITER_QUOTE = "https://quote-api.jup.ag/v6/quote"
JUPITER_SWAP = "https://quote-api.jup.ag/v6/swap"

def log(msg):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] {msg}"
    print(entry)
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(LOG_FILE, "a") as f:
        f.write(entry + "\n")

def send_alert(msg):
    """Send Telegram alert"""
    if not TELEGRAM_CHAT:
        return
    try:
        requests.post(GATEWAY_URL, json={
            "channel": "telegram",
            "action": "send",
            "to": TELEGRAM_CHAT,
            "message": msg
        }, timeout=5)
    except:
        pass

def load_watchlist():
    """Load token watchlist from JSON"""
    try:
        if WATCHLIST_FILE.exists():
            data = json.loads(WATCHLIST_FILE.read_text())
            global TELEGRAM_CHAT
            TELEGRAM_CHAT = data.get("telegram_chat", "")
            return data.get("tokens", {})
    except Exception as e:
        log(f"❌ Failed to load watchlist: {e}")
    return {}

def load_wallet():
    """Load private key from file"""
    try:
        key_str = WALLET_FILE.read_text().strip()
        kp = Keypair.from_base58_string(key_str)
        return kp
    except Exception as e:
        log(f"❌ Failed to load wallet: {e}")
        return None

def get_sol_balance(pubkey_str: str) -> float:
    """Get SOL balance via RPC"""
    try:
        resp = requests.post('https://api.mainnet-beta.solana.com', json={
            "jsonrpc": "2.0",
            "id": 1,
            "method": "getBalance",
            "params": [pubkey_str]
        }, timeout=10)
        data = resp.json()
        if 'result' in data:
            lamports = data['result']['value']
            return lamports / 1_000_000_000
        return 0.0
    except Exception as e:
        log(f"❌ Balance check error: {e}")
        return 0.0

def get_price(contract: str) -> float:
    """Get current price from DexScreener"""
    try:
        url = f"https://api.dexscreener.com/latest/dex/tokens/{contract}"
        resp = requests.get(url, timeout=10)
        data = resp.json()
        
        for pair in data.get("pairs", []):
            price = pair.get("priceUsd")
            if price:
                return float(price)
        return 0.0
    except Exception as e:
        log(f"❌ Price fetch error: {e}")
        return 0.0

def load_state():
    """Load trading state"""
    try:
        if STATE_FILE.exists():
            return json.loads(STATE_FILE.read_text())
    except:
        pass
    return {"positions": {}, "trades": [], "pending_buys": []}

def save_state(state):
    """Save trading state"""
    STATE_FILE.write_text(json.dumps(state, indent=2))

def main():
    log("🚀 Trading Bot Starting...")
    
    # Load watchlist
    tokens = load_watchlist()
    if not tokens:
        log("❌ No tokens in watchlist. Add tokens to watchlist.json")
        return
    
    log(f"📊 Watching {len(tokens)} tokens")
    
    # Load wallet
    wallet = load_wallet()
    if not wallet:
        log("❌ No wallet loaded. Add your private key to wallet.key")
        return
    
    pubkey = wallet.pubkey()
    log(f"✅ Wallet loaded: {pubkey}")
    
    # Check SOL balance
    sol_balance = get_sol_balance(str(pubkey))
    log(f"💰 SOL Balance: {sol_balance:.6f}")
    
    if sol_balance < 0.01:
        log("⚠️ Low SOL balance, need at least 0.01 for fees")
        send_alert(f"⚠️ Trading Bot: Low SOL balance ({sol_balance:.4f}). Need 0.01+ for swaps.")
    
    # Load state
    state = load_state()
    
    log("📊 Starting monitoring loop...")
    
    check_count = 0
    
    while True:
        try:
            check_count += 1
            log("=== MARKET CHECK ===")
            
            for symbol, info in tokens.items():
                contract = info.get("contract")
                ath = info.get("ath", 0)
                buy_zone = info.get("buy_zone", 0)
                
                if not contract:
                    continue
                
                # Get current price
                price = get_price(contract)
                if price == 0:
                    continue
                
                # Calculate drop from ATH
                drop_pct = ((ath - price) / ath) * 100 if ath > 0 else 0
                
                log(f"📈 {symbol}: ${price:.8f} (-{drop_pct:.1f}% from ATH)")
                
                # Check if in buy zone
                if price <= buy_zone and price > 0:
                    log(f"🔥 {symbol} IN BUY ZONE! ${price:.8f} <= ${buy_zone:.8f}")
                    
                    # Check if we already have a position
                    if symbol in state.get("positions", {}):
                        position = state["positions"][symbol]
                        buy_price = position.get("buy_price", 0)
                        amount = position.get("amount", 0)
                        pnl = ((price - buy_price) / buy_price * 100) if buy_price > 0 else 0
                        log(f"  📊 Holding {amount:.2f} {symbol} @ ${buy_price:.8f} (PnL: {pnl:+.1f}%)")
                    else:
                        log(f"  ⚠️ No position in {symbol}")
                        # Alert user
                        if check_count % 5 == 1:  # Alert every 5 checks
                            send_alert(f"🔥 {symbol} in BUY ZONE!\nPrice: ${price:.8f}\nDrop: -{drop_pct:.1f}%\nBuy zone: ${buy_zone:.8f}")
            
            # Save state
            save_state(state)
            
            # Sleep before next check
            time.sleep(60)
            
        except KeyboardInterrupt:
            log("🛑 Stopping...")
            break
        except Exception as e:
            log(f"❌ Error: {e}")
            time.sleep(10)

if __name__ == "__main__":
    main()