#!/usr/bin/env bash
set -u
out="$(cd "$(dirname "$0")" && pwd)"
export PATH="$HOME/.elan/bin:$PATH"
for mode in BASE MUTANT; do
 if [ "$mode" = BASE ]; then cp "$out/A1NumericProducer_BASE.lean" AIEFGateCore/A1NumericMutantProducer.lean; else cp "$out/A1NumericMutantProducer.lean" AIEFGateCore/A1NumericMutantProducer.lean; fi
 unshare -rn lake build AIEFGateCore.A1NumericMutantProducer > "$out/numeric_${mode}_build.log.txt" 2>&1; p=$?; echo "$mode producer $p"; [ "$p" -eq 0 ] || continue
 for m in M07 M12; do
  cp "$out/${m}Consumer.lean" AIEFGateCore/
  unshare -rn lake env lean "AIEFGateCore/${m}Consumer.lean" > "$out/${m}_${mode}_consumer.log.txt" 2>&1
  echo "$m $mode consumer $?"
 done
done
