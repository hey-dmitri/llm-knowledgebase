#!/usr/bin/env bash
set -euo pipefail

repo_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
temp_dir="$(mktemp -d)"
trap 'rm -rf "$temp_dir"' EXIT

python3 "$repo_dir/scripts/package_skill.py" \
  "$repo_dir/llm-knowledge-base" \
  "$temp_dir/llm-knowledge-base.skill"

cmp "$repo_dir/llm-knowledge-base.skill" "$temp_dir/llm-knowledge-base.skill"
unzip -t "$repo_dir/llm-knowledge-base.skill"

echo "Package matches source."
