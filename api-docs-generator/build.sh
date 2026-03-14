#!/bin/bash
# API Docs Generator - Quick Build
# Usage: ./build.sh SPEC_FILE [TITLE]

SPEC=${1:-openapi.yaml}
TITLE=${2:-"API Documentation"}

python3 generator.py --spec "$SPEC" --title "$TITLE"