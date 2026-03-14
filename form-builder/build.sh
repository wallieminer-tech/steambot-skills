#!/bin/bash
# Form Builder - Quick Generate
# Usage: ./build.sh TYPE [STYLE]

TYPE=${1:-contact}
STYLE=${2:-modern}

python3 builder.py --type "$TYPE" --style "$STYLE"