#!/usr/bin/env bash
set -u
here="$(cd "$(dirname "$0")" && pwd)"; root="$(dirname "$here")"
cd "${1:?usage: run_m09_r.sh /path/to/disposable/lean/AIEFGateCore}" || exit 1
export PATH="$HOME/.elan/bin:$PATH"
src="$root/supporting/A1ComposedStep.lean"; target=AIEFGateCore/A1ComposedStep.lean
cp "$root/supporting/A1M09ReportedSurvivor.lean" AIEFGateCore/
python3 "$here/mutate.py" M09 "$src" "$target" "$root/diffs/M09_R.diff.txt"
unshare -rn lake build AIEFGateCore.A1ComposedStep > "$root/logs/M09_R_producer.log.txt" 2>&1; p=$?; echo "M09 producer=$p"
if [ "$p" -eq 0 ]; then unshare -rn lake build AIEFGateCore.A1M09ReportedSurvivor > "$root/logs/M09_R_survivor.log.txt" 2>&1; echo "M09 R survivor=$?"; fi
cp "$src" "$target"
unshare -rn lake build AIEFGateCore.A1ProbeCoherence > "$root/logs/M09_R_RESTORED.log.txt" 2>&1; echo "RESTORED=$?"
