#!/bin/bash
# Static Site Generator - Quick Build
# Usage: ./build.sh [COMMAND]

COMMAND=${1:-build}

case $COMMAND in
    build)
        python3 generator.py --build
        ;;
    serve)
        python3 generator.py --serve
        ;;
    new)
        python3 generator.py --new "$2"
        ;;
    deploy)
        python3 generator.py --deploy "$2"
        ;;
    *)
        echo "Usage: ./build.sh [build|serve|new|deploy]"
        ;;
esac