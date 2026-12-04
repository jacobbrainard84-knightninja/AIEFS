#!/usr/bin/env bash
set -u
here="$(cd "$(dirname "$0")" && pwd)"; root="$(dirname "$here")"
cd "${1:?usage: run_targeted.sh /path/to/disposable/lean/AIEFGateCore}" || exit 1
export PATH="$HOME/.elan/bin:$PATH"
src="$root/supporting/A1ComposedStep.lean"; target=AIEFGateCore/A1ComposedStep.lean
for name in A1RangeStatementPin A1M10FeedbackWitness; do cp "$root/supporting/$name.lean" "AIEFGateCore/$name.lean"; done
for kind in BASE M07 M10; do
 python3 "$here/mutate.py" "$kind" "$src" "$target" "$root/diffs/targeted_${kind}.diff.txt"
 unshare -rn lake build AIEFGateCore.A1ComposedStep > "$root/logs/targeted_${kind}_producer.log.txt" 2>&1; p=$?; echo "$kind producer=$p"
 if [ "$p" -ne 0 ]; then continue; fi
 if [ "$kind" = M10 ]; then module=AIEFGateCore.A1M10FeedbackWitness; else module=AIEFGateCore.A1RangeStatementPin; fi
 unshare -rn lake build "$module" > "$root/logs/targeted_${kind}_consumer.log.txt" 2>&1; echo "$kind $module=$?"
done
cp "$src" "$target"
unshare -rn lake build AIEFGateCore.A1ProbeCoherence > "$root/logs/targeted_RESTORED.log.txt" 2>&1; echo "RESTORED=$?"
