#!/bin/bash
# Double-click this file in Finder to start Tapestry (macOS opens Terminal).
cd "$(dirname "$0")"
echo ""
echo "Installing Flask if needed..."
pip3 install -q -r requirements.txt 2>/dev/null || pip3 install -q flask
echo ""
python3 app.py
echo ""
read -r -p "Press Enter to close..."
