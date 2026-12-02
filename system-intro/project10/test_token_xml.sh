#!/usr/bin/env sh
set -eu

if [ $# -ne 1 ]; then
  echo "Usage: $0 <dir>"
  exit 1
fi

dir=$1
failed=0
found=0

for generated in "$dir"/test_*T.xml; do
  [ -e "$generated" ] || continue
  found=1
  expected="$(dirname "$generated")/$(basename "$generated" | sed 's/^test_//')"

  if [ ! -f "$expected" ]; then
    echo "MISSING $expected"
    failed=1
    continue
  fi

  if diff -w "$expected" "$generated"; then
    echo "OK   $(basename "$generated")"
  else
    echo "FAIL $(basename "$generated")"
    failed=1
  fi
done

if [ "$found" -eq 0 ]; then
  echo "No test_*T.xml in $dir"
  exit 1
fi

exit "$failed"