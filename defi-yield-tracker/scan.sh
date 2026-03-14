#!/bin/bash
# Wallet Security Scanner - Quick Scan
# Usage: ./scan.sh WALLET_ADDRESS

WALLET=$1

if [ -z "$WALLET" ]; then
    echo "Usage: ./scan.sh WALLET_ADDRESS"
    echo "Example: ./scan.sh ABC123..."
    exit 1
fi

python3 scanner.py --wallet "$WALLET"