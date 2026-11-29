#!/bin/bash
# Run from the pinned Lean project after its dependencies are built.
# The original locked engine and tracked main files are not modified or run.
set -u
export PATH="$HOME/.elan/bin:$PATH"
p=$(cd "$(dirname "$0")" && pwd)
for m in M02_overcap M03_zero_drive M04_stretch_two; do
  f="$p/mutants/$m.lean"; log="$p/mutants/$m.log.txt"
  echo "=== $m ===" > "$log"
  echo 'Command: unshare -rn lake env lean <mutant source>' >> "$log"
  unshare -rn lake env lean "$f" >> "$log" 2>&1
  status=$?
  echo "EXIT_STATUS=$status" >> "$log"
  sed -i "s|$p|<PACKAGE>|g; s|$HOME/.elan|<ELAN>|g; s|$PWD|<LEAN_PROJECT>|g" "$log"
  printf '%s exit=%s\n' "$m" "$status"
done
