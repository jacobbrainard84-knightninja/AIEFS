#!/usr/bin/env bash
set -u
here="$(cd "$(dirname "$0")" && pwd)"; root="$(dirname "$here")"
cd "${1:?usage: run_m10_affine.sh /path/to/disposable/lean/AIEFGateCore}" || exit 1
export PATH="$HOME/.elan/bin:$PATH"
src="$root/supporting/A1ComposedStep.lean"; target=AIEFGateCore/A1ComposedStep.lean
cp "$root/supporting/A1M10FeedbackWitness.lean" AIEFGateCore/
python3 "$here/mutate.py" M10 "$src" "$target" "$root/diffs/M10_affine.diff.txt"
unshare -rn lake build AIEFGateCore.A1ComposedStep > "$root/logs/M10_affine_producer.log.txt" 2>&1; p=$?; echo "M10 affine producer=$p"
if [ "$p" -eq 0 ]; then
 unshare -rn lake build AIEFGateCore.A1M10FeedbackWitness > "$root/logs/M10_affine_witness.log.txt" 2>&1; echo "M10 affine witness=$?"
 unshare -rn lake build AIEFGateCore.A1ExactProbe > "$root/logs/M10_affine_consumer.log.txt" 2>&1; echo "M10 unchanged consumer=$?"
fi
cp "$src" "$target"
unshare -rn lake build AIEFGateCore.A1ProbeCoherence > "$root/logs/M10_affine_RESTORED.log.txt" 2>&1; echo "RESTORED=$?"
