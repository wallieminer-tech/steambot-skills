#!/bin/bash
# SEO Optimizer - Quick Audit
# Usage: ./audit.sh URL

URL=${1:-"https://example.com"}

python3 optimizer.py --url "$URL"