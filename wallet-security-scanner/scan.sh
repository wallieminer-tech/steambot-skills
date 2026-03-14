#!/bin/bash
# Wallet Security Scanner - Quick Scan
# Usage: ./scan.sh WALLET_ADDRESS

WALLET=$1

if [ -z "$WALLET" ]; then
    echo "Usage: ./scan.sh WALLET_ADDRESS"
    exit 1
fi

python3 scanner.py --wallet "$WALLET"