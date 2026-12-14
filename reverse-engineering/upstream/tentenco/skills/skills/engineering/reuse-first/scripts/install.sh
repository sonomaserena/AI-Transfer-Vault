#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SCOPE="${1:-user}"

if ! command -v gh >/dev/null 2>&1; then
  echo "Error: GitHub CLI (gh) is required." >&2
  exit 1
fi

if ! gh skill --help >/dev/null 2>&1; then
  echo "Error: this gh version does not provide 'gh skill'. Update GitHub CLI first." >&2
  exit 1
fi

gh skill install "$ROOT" --from-local --agent codex --scope "$SCOPE"

echo
echo "Installed reuse-first for Codex at scope: $SCOPE"
echo "Restart Codex so it reloads installed skills."
