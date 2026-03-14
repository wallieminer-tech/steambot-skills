#!/bin/bash
# Steam Deck Optimizer - Quick Commands

case "$1" in
    performance)
        python3 optimizer.py --mode performance
        ;;
    battery)
        python3 optimizer.py --mode battery
        ;;
    balanced)
        python3 optimizer.py --mode balanced
        ;;
    tdp)
        python3 optimizer.py --tdp "$2"
        ;;
    gpu)
        python3 optimizer.py --gpu "$2"
        ;;
    vram)
        python3 optimizer.py --vram "$2"
        ;;
    fan)
        python3 optimizer.py --fan "$2"
        ;;
    smt)
        python3 optimizer.py --smt "$2"
        ;;
    *)
        python3 optimizer.py --interactive
        ;;
esac