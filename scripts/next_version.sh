#!/usr/bin/env bash
# Compute the next SemVer version from Conventional Commits without creating a tag.
set -euo pipefail

last_tag() {
  # Compare both tag formats without losing the name used by Git.
  git tag --merged HEAD |
    awk -F. '/^v?(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$/ {
      tag = $0
      sub(/^v/, "", $1)
      print $1, $2, $3, tag
    }' |
    LC_ALL=C sort -k1,1nr -k2,2nr -k3,3nr |
    awk 'NR == 1 { print $4 }'
}

commits_since() {
  if [ -z "$1" ]; then
    git log --format='%s%n%b' HEAD
  else
    git log --format='%s%n%b' "$1..HEAD"
  fi
}

bump_type() {
  local log
  log=$(cat)
  if grep -qE '^[a-z]+(\([^)]+\))?!:|^BREAKING[ -]CHANGE:' <<< "$log"; then
    echo major
  elif grep -qE '^feat(\([^)]+\))?:' <<< "$log"; then
    echo minor
  elif grep -qE '^fix(\([^)]+\))?:' <<< "$log"; then
    echo patch
  else
    echo none
  fi
}

next_version() {
  local major minor patch
  IFS=. read -r major minor patch <<< "${1#v}"
  case "$2" in
    major) echo "$((major + 1)).0.0" ;;
    minor) echo "$major.$((minor + 1)).0" ;;
    patch) echo "$major.$minor.$((patch + 1))" ;;
  esac
}

main() {
  local last type next
  last=$(last_tag)
  type=$(commits_since "$last" | bump_type)
  if [ "$type" = none ]; then
    echo "No feat, fix, or breaking change since ${last:-0.0.0}. Skipping release."
    return 0
  fi
  next=$(next_version "${last:-0.0.0}" "$type")
  echo "Previous: ${last:-0.0.0}. Next: $next ($type)."
  if [ -n "${GITHUB_OUTPUT:-}" ]; then
    printf 'next=%s\n' "$next" >> "$GITHUB_OUTPUT"
  fi
}

if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then
  main "$@"
fi
