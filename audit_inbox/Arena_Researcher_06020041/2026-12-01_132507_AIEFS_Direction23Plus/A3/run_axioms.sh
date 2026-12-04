#!/usr/bin/env bash
set -u
p="$(cd "$(dirname "$0")" && pwd)"; cd "${1:?disposable project}" || exit 1
export PATH="$HOME/.elan/bin:$PATH"
cp "$p"/supporting/*AxiomAudit.lean AIEFGateCore/
restore() { cp "$p/supporting/A3PinSurface.lean" AIEFGateCore/A3PinSurface.lean; }
trap restore EXIT
for m in M02_overcap M03_zero_drive; do
 unshare -rn lake env lean "AIEFGateCore/A3${m}AxiomAudit.lean" > "$p/evidence_files/${m}_axioms.log.txt" 2>&1; echo "$m axioms=$?"
done
for m in M01_row_only M11_product M11_headline; do
 cp "$p/pin_mutants/$m.lean" AIEFGateCore/A3PinSurface.lean
 unshare -rn lake build AIEFGateCore.A3PinSurface > "$p/evidence_files/${m}_axiom_producer.log.txt" 2>&1; r=$?; echo "$m producer=$r"
 if [ "$r" = 0 ]; then unshare -rn lake env lean AIEFGateCore/A3PinAxiomAudit.lean > "$p/evidence_files/${m}_axioms.log.txt" 2>&1; echo "$m axioms=$?"; fi
done
restore
unshare -rn lake build AIEFGateCore.A3StatementPins > "$p/evidence_files/AXIOMS_RESTORED.log.txt" 2>&1; echo "RESTORED=$?"
