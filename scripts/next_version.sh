#!/usr/bin/env bash
# Compute the next SemVer version from Conventional Commits without creating a tag.
set -euo pipefail

last_tag() {
  # Consider only stable SemVer tags reachable from this commit.
  git tag --merged HEAD --sort=-version:refname |
    awk '/^v(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)$/ && !found {
      print
      found = 1
    }'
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
    major) echo "v$((major + 1)).0.0" ;;
    minor) echo "v$major.$((minor + 1)).0" ;;
    patch) echo "v$major.$minor.$((patch + 1))" ;;
  esac
}

main() {
  local last type next
  last=$(last_tag)
  type=$(commits_since "$last" | bump_type)
  if [ "$type" = none ]; then
    echo "No feat, fix, or breaking change since ${last:-v0.0.0}. Skipping release."
    return 0
  fi
  next=$(next_version "${last:-v0.0.0}" "$type")
  echo "Previous: ${last:-v0.0.0}. Next: $next ($type)."
  if [ -n "${GITHUB_OUTPUT:-}" ]; then
    printf 'next=%s\n' "$next" >> "$GITHUB_OUTPUT"
  fi
}

if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then
  main "$@"
fi
