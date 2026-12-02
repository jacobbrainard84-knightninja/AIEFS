#!/usr/bin/env bash
set -u
root="$(cd "$(dirname "$0")/.." && pwd)"; cd "${1:?disposable Lean project}" || exit 1
export PATH="$HOME/.elan/bin:$PATH"
src="$root/supporting/A1ComposedStep.lean"; target=AIEFGateCore/A1ComposedStep.lean
for name in A1M07CrossingFixture A1M07ActualWitness A1M07BaselineWitness; do cp "$root/supporting/$name.lean" "AIEFGateCore/$name.lean"; done
restore() { cp "$src" "$target"; }
trap restore EXIT
run() { label=$1; shift; unshare -rn lake build "$@" > "$root/evidence_files/$label.log.txt" 2>&1; echo "$label=$?"; }
python3 "$root/harness/mutate.py" BASE "$src" "$target" "$root/diffs/BASE.diff.txt" || exit 1
run baseline_producer AIEFGateCore.A1ComposedStep
run baseline_witness AIEFGateCore.A1M07BaselineWitness
run wrong_mutant_witness_on_baseline AIEFGateCore.A1M07ActualWitness
python3 "$root/harness/mutate.py" M07 "$src" "$target" "$root/diffs/M07.diff.txt" || exit 1
run mutant_producer AIEFGateCore.A1ComposedStep
run mutant_witness AIEFGateCore.A1M07ActualWitness
run wrong_baseline_witness_on_mutant AIEFGateCore.A1M07BaselineWitness
restore
run restored_baseline AIEFGateCore.A1M07BaselineWitness
