#!/usr/bin/env bash
# Double-click in Finder to start the Tapestry Flask dev server (macOS).
cd "$(dirname "$0")" || exit 1
exec python3 app.py
