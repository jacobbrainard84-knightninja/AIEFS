#!/usr/bin/env python3
"""d03_check_refs.py — DIRECTION-03 self-check (run by the Integrator before each commit).

Scans the delivered markdown files for every line reference and verifies it against
`evidence_files/d03_extraction_2c4a460.json`:

* `name:NNN` / `Module.name:NNN` — a declaration reference: (bare name, line) must match a
  declaration extracted from HeteroStepRef / HeteroGuard / ReachableQueue / QueueComposition
  (full extraction) or from the MatrixPhaseBridge / EngineStepRef context heads. Dotted names
  resolve by their last component.
* `Module:NNN` / `Module:NNN-MMM` where Module is one of the six module names — a module-level
  line reference: 1 <= NNN (<= MMM) <= that module's total_lines.
* `:NNN` / `:NNN-MMM` not preceded by an identifier character — an engine reference: both
  endpoints must lie in the engine anchor map of the extraction JSON (fail closed).

The verbatim-falsifier block in MIRRORS (section "## Falsifiers (verbatim from
DIRECTION-03...)") is excluded from scanning: it quotes the Lead's direction text, which
predates extraction and uses Lead shorthand (the same exclusion rule as the prediction file).

Exit 0 = all references check out; exit 1 = any mismatch (fail closed).
"""

from __future__ import annotations

import json
import re
import sys

JSON_PATH = "audit_inbox/Arena_Integrator_02/evidence_files/d03_extraction_2c4a460.json"
FILES = [
    "audit_inbox/Arena_Integrator_02/2026-12-05_dir03_hetero_queue/INVENTORY_HeteroStepRef_2026-12-05.md",
    "audit_inbox/Arena_Integrator_02/2026-12-05_dir03_hetero_queue/INVENTORY_HeteroGuard_2026-12-05.md",
    "audit_inbox/Arena_Integrator_02/2026-12-05_dir03_hetero_queue/INVENTORY_ReachableQueue_2026-12-05.md",
    "audit_inbox/Arena_Integrator_02/2026-12-05_dir03_hetero_queue/INVENTORY_QueueComposition_2026-12-05.md",
    "audit_inbox/Arena_Integrator_02/2026-12-05_dir03_hetero_queue/MIRRORS_2026-12-05.md",
    "audit_inbox/Arena_Integrator_02/2026-12-05_dir03_hetero_queue/LEDGER_2026-12-05.md",
    "audit_inbox/Arena_Integrator_02/2026-12-05_dir03_hetero_queue/PART_C_2026-12-05.md",
    "audit_inbox/Arena_Integrator_02/2026-12-05_dir03_hetero_queue/STATUS_2026-12-05.md",
]

MODULES = {"HeteroStepRef", "HeteroGuard", "ReachableQueue", "QueueComposition",
           "MatrixPhaseBridge", "EngineStepRef"}

DECL_RE = re.compile(r"\b([A-Za-z_][A-Za-z0-9_']*(?:\.[A-Za-z_][A-Za-z0-9_']*)*):(\d{1,4})\b")
ENGINE_RE = re.compile(r"(?<![A-Za-z0-9_'.\)])(?<!\d):(\d{1,4})(?:-(\d{1,4}))?\b")
MODULE_RE = re.compile(r"\b(" + "|".join(sorted(MODULES)) + r"):(\d{1,4})(?:-(\d{1,4}))?\b")

SKIP_SECTIONS = [
    "## Falsifiers (verbatim from DIRECTION-03",  # until next '## '
]


def strip_skipped(text: str) -> str:
    lines = text.splitlines(keepends=True)
    out, skipping = [], False
    for ln in lines:
        if ln.startswith("## "):
            skipping = any(ln.startswith(p) for p in SKIP_SECTIONS)
        if not skipping:
            out.append(ln)
    return "".join(out)


def main() -> int:
    with open(JSON_PATH) as fh:
        d = json.load(fh)

    by_name: dict[str, set[int]] = {}
    module_lines: dict[str, int] = {}
    for group in ("modules", "context"):
        for mname, mdata in d[group].items():
            module_lines[mname] = mdata["total_lines"]
            for dec in mdata["declarations"]:
                if dec.get("name"):
                    by_name.setdefault(dec["name"], set()).add(dec["line"])

    eng_lines: set[int] = set()
    for a in d["engine_anchors"].values():
        eng_lines.update(a["lines"])

    failures, total = [], 0
    for path in FILES:
        with open(path) as fh:
            text = strip_skipped(fh.read())
        # module refs first: mark them so decl/engine passes ignore those spans
        consumed = [False] * len(text)
        for m in MODULE_RE.finditer(text):
            total += 1
            mod, a, b = m.group(1), int(m.group(2)), m.group(3)
            end = int(b) if b else a
            limit = module_lines.get(mod)
            if limit is None or not (1 <= a <= end <= limit):
                failures.append((path, m.group(0), f"module ref out of range (total {limit})"))
            for i in range(m.start(), m.end()):
                consumed[i] = True
        for m in DECL_RE.finditer(text):
            if consumed[m.start():m.end()].count(True) == len(m.group(0)) and m.group(0):
                pass
            if any(consumed[i] for i in range(m.start(), m.end())):
                continue
            total += 1
            name, line = m.group(1), int(m.group(2))
            if name in module_lines and name not in by_name:
                # module name without MODULE_RE span match — treat as module ref
                if not (1 <= line <= module_lines[name]):
                    failures.append((path, m.group(0), "module ref out of range"))
                continue
            lines = by_name.get(name) or by_name.get(name.split(".")[-1])
            if lines is None or line not in lines:
                failures.append((path, m.group(0), f"decl line not found (have {sorted(lines) if lines else 'nothing'})"))
            for i in range(m.start(), m.end()):
                consumed[i] = True
        for m in ENGINE_RE.finditer(text):
            if any(consumed[i] for i in range(m.start(), m.end())):
                continue
            total += 1
            a = int(m.group(1))
            b = int(m.group(2)) if m.group(2) else a
            for n in (a, b):
                if n not in eng_lines:
                    failures.append((path, m.group(0), f"engine line {n} not in anchor map"))

    if failures:
        print(f"MISMATCHES: {len(failures)} of {total} references")
        for f in failures:
            print("  ", f)
        return 1
    print(f"OK: {total} references, 0 mismatches over {len(FILES)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
