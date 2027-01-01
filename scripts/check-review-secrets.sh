#!/usr/bin/env bash
set -euo pipefail
if (( $# == 0 )); then
  printf 'Usage: %s PATH...\n' "$0" >&2
  exit 2
fi
command -v gitleaks >/dev/null
for path in "$@"; do
  [[ -e "$path" ]] || { printf 'Missing path: %s\n' "$path" >&2; exit 2; }
  gitleaks dir "$path" --redact=100 --no-banner --log-level error
done
