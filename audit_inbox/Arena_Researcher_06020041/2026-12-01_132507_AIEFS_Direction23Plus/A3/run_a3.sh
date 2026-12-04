#!/usr/bin/env bash
# Use only disposable checkout. Individual results and diagnostics matter.
set -u
p="$(cd "$(dirname "$0")" && pwd)"
cd "${1:?disposable Lean project}" || exit 1
export PATH="$HOME/.elan/bin:$PATH"
for file in "$p"/supporting/*.lean; do cp "$file" AIEFGateCore/; done
restore() { cp "$p/supporting/A3PinSurface.lean" AIEFGateCore/A3PinSurface.lean; }
trap restore EXIT
run() { name=$1; shift; unshare -rn "$@" > "$p/evidence_files/$name.log.txt" 2>&1; result=$?; echo "$name=$result"; }
run BASE_producer lake build AIEFGateCore.A3ReachableGate AIEFGateCore.A3PinSurface
run BASE_consumer lake build AIEFGateCore.A3StatementPins
for m in M02_overcap M03_zero_drive M04_stretch_two; do
 run "${m}_producer" lake build "AIEFGateCore.A3${m}Producer"
 run "${m}_consumer" lake env lean "AIEFGateCore/A3${m}Consumer.lean"
done
for m in M01_row_only M11_product M11_headline; do
 cp "$p/pin_mutants/$m.lean" AIEFGateCore/A3PinSurface.lean
 run "${m}_producer" lake build AIEFGateCore.A3PinSurface
 run "${m}_consumer" lake env lean AIEFGateCore/A3StatementPins.lean
done
restore
run RESTORED_consumer lake build AIEFGateCore.A3StatementPins
