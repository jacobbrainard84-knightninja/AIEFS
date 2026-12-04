#!/usr/bin/env bash
# Disposable checkout only. Individual status codes must be inspected.
set -u
root="$(cd "$(dirname "$0")/.." && pwd)"
cd "${1:?disposable lean project}" || exit 1
export PATH="$HOME/.elan/bin:$PATH"
src="$root/supporting/A1ComposedStep.lean"; target=AIEFGateCore/A1ComposedStep.lean
for name in A1InputQueue A1ExactProbe A1ProbeState A1ProbeCoherence A1M06Fixture A1M08BaselineWitness A1M08ActualWitness; do cp "$root/supporting/$name.lean" "AIEFGateCore/$name.lean"; done
restore() { cp "$src" "$target"; }
trap restore EXIT
run() { label=$1; shift; unshare -rn lake build "$@" > "$root/evidence_files/$label.log.txt" 2>&1; r=$?; echo "$label=$r"; }
python3 "$root/harness/mutate.py" BASE "$src" "$target" "$root/diffs/BASE.diff.txt" || exit 1
run baseline_producer AIEFGateCore.A1ComposedStep
run baseline_witness AIEFGateCore.A1M08BaselineWitness
run wrong_mutant_witness_on_baseline AIEFGateCore.A1M08ActualWitness
python3 "$root/harness/mutate.py" M08 "$src" "$target" "$root/diffs/M08.diff.txt" || exit 1
run mutant_producer AIEFGateCore.A1ComposedStep
run mutant_witness AIEFGateCore.A1M08ActualWitness
run wrong_baseline_witness_on_mutant AIEFGateCore.A1M08BaselineWitness
restore
run restored_baseline AIEFGateCore.A1M08BaselineWitness
