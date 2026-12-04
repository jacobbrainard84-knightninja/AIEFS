#!/bin/bash
# Run from the pinned, built Lean project with the two baseline pin modules copied in.
# Mutates only a new local pin-surface copy; never modifies a tracked main file or engine.
set -u
export PATH="$HOME/.elan/bin:$PATH"
p=$(cd "$(dirname "$0")" && pwd)
target=AIEFGateCore/A3PinSurface.lean
restore() { cp "$p/A3PinSurface.lean" "$target"; }
trap restore EXIT
for m in M01_row_only M11_product M11_headline; do
 log="$p/pin_mutants/$m.log.txt"
 cp "$p/pin_mutants/$m.lean" "$target"
 { echo "=== $m: first build the mutated producer, then independently compile the unchanged consumer ===";
   echo 'COMMAND: unshare -rn lake build AIEFGateCore.A3PinSurface';
   unshare -rn lake build AIEFGateCore.A3PinSurface; producer=$?; echo "PRODUCER_EXIT=$producer";
   if [ "$producer" = 0 ]; then
     echo 'COMMAND: unshare -rn lake env lean AIEFGateCore/A3StatementPins.lean';
     unshare -rn lake env lean AIEFGateCore/A3StatementPins.lean; consumer=$?; echo "CONSUMER_EXIT=$consumer";
   else echo 'CONSUMER_NOT_RUN'; fi
 } > "$log" 2>&1
 sed -i "s|$p|<PACKAGE>|g; s|$HOME/.elan|<ELAN>|g; s|$PWD|<LEAN_PROJECT>|g" "$log"
 echo "$m $(grep -E '(PRODUCER_EXIT|CONSUMER_EXIT|CONSUMER_NOT_RUN)' "$log" | tr '\n' ' ')"
done
