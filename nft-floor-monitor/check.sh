#!/bin/bash
# NFT Floor Monitor - Quick Check
# Usage: ./check.sh COLLECTION [CHAIN]

COLLECTION=${1:-degenerate_ape_academy}
CHAIN=${2:-solana}

python3 monitor.py --collection "$COLLECTION" --chain "$CHAIN"