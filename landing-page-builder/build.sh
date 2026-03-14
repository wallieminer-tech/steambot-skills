#!/bin/bash
# Landing Page Builder - Quick Build
# Usage: ./build.sh TEMPLATE NAME [TITLE]

TEMPLATE=${1:-saas}
NAME=${2:-MyApp}
TITLE=${3:-"$NAME - Landing Page"}

python3 builder.py --template "$TEMPLATE" --name "$NAME" --title "$TITLE"