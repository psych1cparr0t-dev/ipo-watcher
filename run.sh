#!/bin/bash
cd "$(dirname "$0")"

pip3 install -r requirements.txt -q
python3 main.py

git add .
git commit -m "Auto-update IPO Watcher: $(date)"
git push origin main
