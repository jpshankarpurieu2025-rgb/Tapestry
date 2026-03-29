#!/bin/bash
set -e
cd "$(dirname "$0")"

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  TAPESTRY → GitHub"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "  NOW: Your browser may open."
echo "  Log in as GitHub user:  jpshankarpurieu2025-rgb"
echo "  (If you only use one GitHub account, use that one —"
echo "   it must be allowed to push to jpshankarpurieu2025-rgb/Tapestry)"
echo ""
read -r -p "Press Enter to start GitHub login (web)…"

# Adds or refreshes login; use web flow so you approve in browser
gh auth login --hostname github.com --git-protocol https --web

echo ""
echo "  Switching active GitHub user to jpshankarpurieu2025-rgb (if that login exists)…"
gh auth switch --hostname github.com --user jpshankarpurieu2025-rgb || {
  echo "  (If that failed, run: gh auth switch   and pick the right account)"
}

echo ""
echo "  Pushing to origin main…"
git push -u origin main

echo ""
echo "  Done. Open: https://github.com/jpshankarpurieu2025-rgb/Tapestry"
echo ""
read -r -p "Press Enter to close this window…"
