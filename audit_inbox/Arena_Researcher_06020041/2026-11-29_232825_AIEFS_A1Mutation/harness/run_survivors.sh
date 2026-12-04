#!/usr/bin/env bash
set -u
here="$(cd "$(dirname "$0")" && pwd)"; root="$(dirname "$here")"
cd "${1:?usage: run_survivors.sh /path/to/disposable/lean/AIEFGateCore}" || exit 1
export PATH="$HOME/.elan/bin:$PATH"
src="$root/supporting/A1ComposedStep.lean"; target=AIEFGateCore/A1ComposedStep.lean
for f in A1SurvivorPins A1TransposePin; do cp "$root/supporting/$f.lean" AIEFGateCore/; done
for m in BASE S01 S02; do
 python3 "$here/mutate.py" "$m" "$src" "$target" "$root/diffs/survivor_$m.diff.txt"
 unshare -rn lake build AIEFGateCore.A1ComposedStep > "$root/logs/survivor_${m}_producer.log.txt" 2>&1; p=$?; echo "$m producer=$p"
 [ "$p" -eq 0 ] || continue
 case "$m" in S01) pin=AIEFGateCore.A1SurvivorPins;; S02) pin=AIEFGateCore.A1TransposePin;; *) pin=AIEFGateCore.A1SurvivorPins;; esac
 unshare -rn lake build "$pin" > "$root/logs/survivor_${m}_consumer.log.txt" 2>&1; echo "$m consumer=$? pin=$pin"
 if [ "$m" = BASE ]; then unshare -rn lake build AIEFGateCore.A1TransposePin > "$root/logs/survivor_BASE_transpose.log.txt" 2>&1; echo "BASE transpose=$?"; fi
done
cp "$src" "$target"
unshare -rn lake build AIEFGateCore.A1ComposedStep > "$root/logs/survivor_RESTORED.log.txt" 2>&1; echo "RESTORED=$?"
