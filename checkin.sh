#!/usr/bin/env bash
set -euo pipefail

# Safe Git check-in helper for AIEngg
# Usage: ./checkin.sh "Commit message"

MSG="${1:-}"
if [[ -z "$MSG" ]]; then
  echo "Usage: ./checkin.sh \"Commit message\""
  exit 1
fi

echo "=== Current Git Status ==="
git status --short

echo ""
echo "=== Scanning for accidental API keys ==="
if git grep -I -E 'sk-(proj-)?[A-Za-z0-9_-]{20,}' -- ':!checkin.sh' >/dev/null 2>&1; then
  echo "ERROR: Possible OpenAI API key detected in:"
  git grep -I -l -E 'sk-(proj-)?[A-Za-z0-9_-]{20,}' -- ':!checkin.sh'
  echo "Aborting commit. Remove the secret or add the file to .gitignore."
  exit 1
fi
echo "OK: No API key patterns found."

git add -A
if git diff --cached --quiet; then
  echo "Nothing to commit."
  exit 0
fi

git commit -m "$MSG"
git push
echo "Done: committed and pushed."
