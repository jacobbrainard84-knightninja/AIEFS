#!/usr/bin/env bash
# Only in a disposable checkout. Inspect individual build logs and statuses.
set -u
root="$(cd "$(dirname "$0")/.." && pwd)"
cd "${1:?disposable lean project}" || exit 1
export PATH="$HOME/.elan/bin:$PATH"
src="$root/supporting/A1ComposedStep.lean"; target=AIEFGateCore/A1ComposedStep.lean
for name in A1InputQueue A1ExactProbe A1ProbeState A1M05ActualWitness A1M05BaselineWitness; do cp "$root/supporting/$name.lean" "AIEFGateCore/$name.lean"; done
restore() { cp "$src" "$target"; }
trap restore EXIT
run() { label=$1; shift; unshare -rn lake build "$@" > "$root/logs/$label.log.txt" 2>&1; r=$?; echo "$label=$r"; }
python3 "$root/harness/mutate.py" BASE "$src" "$target" "$root/diffs/BASE.diff.txt" || exit 1
run baseline_producer AIEFGateCore.A1ComposedStep
run baseline_witness AIEFGateCore.A1M05BaselineWitness
run wrong_mutant_witness_on_baseline AIEFGateCore.A1M05ActualWitness
python3 "$root/harness/mutate.py" M05 "$src" "$target" "$root/diffs/M05.diff.txt" || exit 1
run mutant_producer AIEFGateCore.A1ComposedStep
run mutant_witness AIEFGateCore.A1M05ActualWitness
run wrong_baseline_witness_on_mutant AIEFGateCore.A1M05BaselineWitness
restore
run restored_baseline AIEFGateCore.A1M05BaselineWitness
