#!/bin/bash
set -euo pipefail
root="$(cd "$(dirname "$0")" && pwd)"
repo="${1:-/tmp/luft-source}"
expected="${2:?Pass the expected PR commit}"
base="${3:-507b603cb67df48d25c8d6cab3cba3d84d3833df}"
work="$(mktemp -d /tmp/luft-patch-check-XXXXXX)"
cleanup() { git -C "$repo" worktree remove --force "$work" >/dev/null 2>&1 || true; }
trap cleanup EXIT
git -C "$repo" worktree add --detach "$work" "$base" >/dev/null
git -C "$work" apply --check "$root/qa/pr-23.patch"
git -C "$work" apply "$root/qa/pr-23.patch"
git -C "$work" add -A -- '*.ftl'
actual="$(git -C "$work" write-tree)"
wanted="$(git -C "$repo" rev-parse "$expected^{tree}")"
test "$actual" = "$wanted"
printf 'base=%s\ncommit=%s\nreplayed_tree=%s\nexpected_tree=%s\n' "$base" "$expected" "$actual" "$wanted"
