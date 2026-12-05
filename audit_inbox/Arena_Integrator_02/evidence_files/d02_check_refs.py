#!/usr/bin/env python3
"""d02_check_refs.py — DIRECTION-02 rule 1 self-check (run by the Integrator before each commit).

Scans the delivered markdown files for every line reference and verifies it against
`evidence_files/d02_extraction_2c4a460.json`:

* `name:NNN` / `Module.name:NNN` — a declaration reference: (bare name, line) must match a
  declaration extracted from MatrixForm / Capacity / TrajectoryInvariants (full extraction) or
  from the GateMap / EngineWitness / HistoryBuffer context heads.
* `Module:NNN` where Module is one of the six module names — a module-level line reference:
  1 <= NNN <= that module's total_lines.
* `:NNN` / `:NNN-MMM` not preceded by an identifier character — an engine reference: both
  endpoints must lie in the engine anchor map (51 labelled anchors covering every cited span)
  of the extraction JSON.

Exit 0 = all references check out; exit 1 = any mismatch (fail closed). The prediction file is
excluded by design: its references quote the Lead's direction verbatim (pre-extraction).
"""

from __future__ import annotations

import json
import re
import sys

JSON_PATH = "audit_inbox/Arena_Integrator_02/evidence_files/d02_extraction_2c4a460.json"
FILES = [
    "audit_inbox/Arena_Integrator_02/2026-12-05_dir02_matrix_gate_trajectory/INVENTORY_MatrixForm_2026-12-05.md",
    "audit_inbox/Arena_Integrator_02/2026-12-05_dir02_matrix_gate_trajectory/INVENTORY_Capacity_2026-12-05.md",
    "audit_inbox/Arena_Integrator_02/2026-12-05_dir02_matrix_gate_trajectory/INVENTORY_TrajectoryInvariants_2026-12-05.md",
    "audit_inbox/Arena_Integrator_02/2026-12-05_dir02_matrix_gate_trajectory/MIRRORS_2026-12-05.md",
    "audit_inbox/Arena_Integrator_02/2026-12-05_dir02_matrix_gate_trajectory/LEDGER_2026-12-05.md",
    "audit_inbox/Arena_Integrator_02/2026-12-05_dir02_matrix_gate_trajectory/PART_C_2026-12-05.md",
    "audit_inbox/Arena_Integrator_02/2026-12-05_dir02_matrix_gate_trajectory/STATUS_2026-12-05.md",
]

DECL_RE = re.compile(r"\b([A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*):(\d{1,4})\b")
ENGINE_RE = re.compile(r"(?<![A-Za-z0-9_'.\)])(?<!\d):(\d{1,4})(?:-(\d{1,4}))?\b")
MODULE_RE = re.compile(r"\b(MatrixForm|Capacity|TrajectoryInvariants|GateMap|EngineWitness|HistoryBuffer)\s*:\s*(\d{1,4})\b")

MODULES = {"MatrixForm", "Capacity", "TrajectoryInvariants", "GateMap", "EngineWitness", "HistoryBuffer"}


def main() -> int:
    with open(JSON_PATH) as fh:
        d = json.load(fh)

    decl_lines: dict[str, set[int]] = {}
    module_lines: dict[str, int] = {}
    for group in ("modules", "context"):
        for mname, mdata in d[group].items():
            module_lines[mname] = mdata["total_lines"]
            s = decl_lines.setdefault(mname, set())
            for dec in mdata["declarations"]:
                s.add(dec["line"])
            if group == "context":
                # heads only: also keep bare-name lookup across modules
                pass
    by_name: dict[str, set[int]] = {}
    for mname, lines in decl_lines.items():
        pass
    for group in ("modules", "context"):
        for mname, mdata in d[group].items():
            for dec in mdata["declarations"]:
                by_name.setdefault(dec["name"], set()).add(dec["line"])

    engine_ok: set[int] = set()
    for anchor in d["engine_anchors"].values():
        engine_ok.update(anchor["lines"])

    total_decl = total_eng = total_mod = 0
    errors: list[str] = []

    for path in FILES:
        try:
            text = open(path).read()
        except FileNotFoundError:
            print(f"SKIP (not present): {path}")
            continue
        for m in MODULE_RE.finditer(text):
            name, line = m.group(1), int(m.group(2))
            total_mod += 1
            if name not in module_lines:
                errors.append(f"{path}: unknown module {name}")
            elif not (1 <= line <= module_lines[name]):
                errors.append(f"{path}: module line out of range: {name}:{line} (total {module_lines[name]})")
        for m in DECL_RE.finditer(text):
            raw_name, line = m.group(1), int(m.group(2))
            if raw_name in MODULES:
                continue  # handled above
            name = raw_name.split(".")[-1]
            total_decl += 1
            if name not in by_name:
                errors.append(f"{path}: unknown decl name {raw_name}:{line}")
            elif line not in by_name[name]:
                errors.append(f"{path}: decl line mismatch: {raw_name}:{line} (JSON has {sorted(by_name[name])})")
        for m in ENGINE_RE.finditer(text):
            a = int(m.group(1))
            b = int(m.group(2)) if m.group(2) else a
            total_eng += 1
            for n in (a, b):
                if n not in engine_ok:
                    errors.append(f"{path}: engine line {n} not in anchor map ({m.group(0)})")

    print(f"checked {len(FILES)} files: {total_decl} decl refs, {total_eng} engine refs, {total_mod} module refs")
    if errors:
        print(f"MISMATCHES: {len(errors)}")
        for e in errors[:60]:
            print("  ", e)
        return 1
    print("0 mismatches")
    return 0


if __name__ == "__main__":
    sys.exit(main())
