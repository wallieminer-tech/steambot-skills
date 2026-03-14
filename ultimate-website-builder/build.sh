#!/bin/bash
# Ultimate Website Builder - Quick Build
# Usage: ./build.sh [TYPE] [FRAMEWORK] [NAME]

TYPE=${1:-landing}
FRAMEWORK=${2:-nextjs}
NAME=${3:-MyApp}

python3 builder.py --type "$TYPE" --framework "$FRAMEWORK" --name "$NAME"