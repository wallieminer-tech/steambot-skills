#!/bin/bash
# Gas Price Optimizer - Quick Check
# Usage: ./check.sh CHAIN

CHAIN=${1:-ethereum}

python3 optimizer.py --chain "$CHAIN"