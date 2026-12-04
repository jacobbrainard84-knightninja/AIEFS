#!/usr/bin/env bash
# Run only in an expendable checkout. The source and tests are never modified in-place.
set -u
here="$(cd "$(dirname "$0")" && pwd)"; root="$(dirname "$here")"
project="${1:?usage: run_real_mutations.sh /path/to/disposable/lean/AIEFGateCore}"
cd "$project" || exit 1
export PATH="$HOME/.elan/bin:$PATH"
mkdir -p "$root/logs" "$root/diffs"
src="$root/supporting/A1ComposedStep.lean"
target=AIEFGateCore/A1ComposedStep.lean
# Copy only the original consumer chain, not mutated producer snapshots.
for name in A1InputQueue A1ExactProbe A1ProbeState A1ProbeCoherence; do cp "$root/supporting/$name.lean" "AIEFGateCore/$name.lean"; done
python3 "$here/mutate.py" BASE "$src" "$target" "$root/diffs/BASE.diff.txt"
unshare -rn lake build AIEFGateCore.A1ProbeCoherence > "$root/logs/BASE_consumer.log.txt" 2>&1
b=$?; echo "BASE consumer=$b"; if [ "$b" -ne 0 ]; then tail -20 "$root/logs/BASE_consumer.log.txt"; exit 1; fi
for m in M05 M06 M07 M08 M09 M10 M12; do
 python3 "$here/mutate.py" "$m" "$src" "$target" "$root/diffs/$m.diff.txt"
 unshare -rn lake build AIEFGateCore.A1ComposedStep > "$root/logs/${m}_producer.log.txt" 2>&1
 p=$?; echo "$m producer=$p"
 if [ "$p" -ne 0 ]; then echo "$m consumer=NOT_RUN"; continue; fi
 case "$m" in M05|M07|M08) consumer=AIEFGateCore.A1ProbeState;; M09) consumer=AIEFGateCore.A1InputQueue;; *) consumer=AIEFGateCore.A1ExactProbe;; esac
 unshare -rn lake build "$consumer" > "$root/logs/${m}_consumer.log.txt" 2>&1
 c=$?; echo "$m consumer=$c target=$consumer"
 grep -E '^error:|^✖' "$root/logs/${m}_consumer.log.txt" | head -8 || true
done
cp "$src" "$target"
unshare -rn lake build AIEFGateCore.A1ProbeCoherence > "$root/logs/RESTORED_consumer.log.txt" 2>&1
echo "RESTORED consumer=$?"
