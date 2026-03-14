#!/bin/bash
# Server Health Dashboard - Quick Check

case "$1" in
    check)
        python3 dashboard.py --check
        ;;
    add)
        python3 dashboard.py --add "$2" "$3" "$4"
        ;;
    local)
        python3 dashboard.py --local
        ;;
    json)
        python3 dashboard.py --check --json
        ;;
    *)
        python3 dashboard.py --check
        ;;
esac