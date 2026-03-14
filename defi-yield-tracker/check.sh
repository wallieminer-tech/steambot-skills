#!/bin/bash
# DeFi Yield Tracker - Quick Check
# Usage: ./check.sh TOKEN [CHAIN]

TOKEN=${1:-SOL}
CHAIN=${2:-solana}

python3 tracker.py --token "$TOKEN" --chain "$CHAIN" --find-best