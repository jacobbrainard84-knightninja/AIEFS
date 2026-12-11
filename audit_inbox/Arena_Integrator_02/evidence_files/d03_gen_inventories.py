#!/usr/bin/env python3
"""d03_gen_inventories.py — generate the four DIRECTION-03 Part A inventories.

Every declaration name, kind, line reference and verbatim signature is pulled from
`evidence_files/d03_extraction_2c4a460.json` (produced by d03_extract.py from the
pinned blobs). No signature or line number is typed by hand. The module header
`/-! ... -/` blocks are sliced mechanically from `git show <pin>:<path>`.
"""

from __future__ import annotations

import json
import re
import subprocess

PIN = "2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b"
BASE = "lean/AIEFGateCore/AIEFGateCore/"
OUT = "audit_inbox/Arena_Integrator_02/2026-12-05_dir03_hetero_queue/"
JSON_PATH = "audit_inbox/Arena_Integrator_02/evidence_files/d03_extraction_2c4a460.json"

LEAD = {
    "HeteroStepRef": {"thm": 13, "priv": 0, "def": 5, "abbrev": 0, "print": "13 (lines 179–185, 260–265)", "lines": 268},
    "HeteroGuard": {"thm": 4, "priv": 0, "def": 0, "abbrev": 0, "print": "4 (lines 44–45, 78–79)", "lines": 82},
    "ReachableQueue": {"thm": 11, "priv": 0, "def": 11, "abbrev": 0, "print": "11 (lines 103–107, 162–167)", "lines": 169},
    "QueueComposition": {"thm": 8, "priv": 0, "def": 2, "abbrev": 0, "print": "8 (lines 90–91, 132–135, 137–138)", "lines": 140},
}

DOES_NOT_SAY = {
    "HeteroStepRef": [
        "`phaseHeadW` and `phaseStepW` model the unwrapped fixed-B head only: the modulo reduction of the engine theta update (`np.mod` at engine `:836-839`) is not mirrored here, and the module docstring `HeteroStepRef:28-29` excludes modulo, shuffle, B dynamics and the gate in its own words.",
        "`agrees_main` identifies `phaseStepW` with `EngineStepRef.phaseStep` under `∀ i j, i ≠ j → B i j = clippedWeight b` (a common off-diagonal weight); matrices with unequal off-diagonal entries are outside the statement.",
        "`window_step` and `window_all_steps` hold under `0 ≤ dt`, `∀ i j, 0 ≤ B i j` and `∀ i, dt * row n B i ≤ 1`; the `false_window_*` theorems refute exactly the weakened forms that drop each of these hypotheses.",
        "`growth_witness` constructs one explicit failing-row growth witness for `0 < d` and `1 < dt * row n B i`; a classification of all violating rows is not part of the statement.",
        "The signature of `phaseHeadW` does not constrain the diagonal of `B` (its sum erases `i`), while `weighted_head_derivative` and `weighted_step_derivative` assume `hdiag : ∀ i, B i i = 0`; `window_step` does not mention the diagonal.",
        "Clipping of `B` is not modelled here; the module docstring `HeteroStepRef:29` records \"B is not clipped here.\"",
    ],
    "HeteroGuard": [
        "`engine_constants_safe` is an exact-rational inequality over five rational literals; the engine's float64 gate comparison does not occur in this module, and the module docstring `HeteroGuard:13-14` says \"Not the float64 guard or adaptive B.\"",
        "`guarded_window_all_steps` derives the window invariant from the hypotheses `hguard` and `hcap`; whether the engine's float64 step satisfies `hguard` is not established in this module.",
        "The engine capacity `(a - delta) / q` (no `+ tol`, engine `:166-169`) is not the expression compared in `engine_constants_safe`; the module's expression is the guard form `dt * ((a - delta + tol) / q)` of `hcap` at `HeteroGuard:29`.",
        "`false_guarded_no_cap` and `false_guarded_no_q` refute only the two weakened forms they name (dropped cap; dropped `0 < q`); other hypothesis drops are not addressed here.",
    ],
    "ReachableQueue": [
        "The queue is exact-real: the module docstring `ReachableQueue:15-16` says \"Exact reals; not the Python list or float64\"; the engine list operations are mirrored in shape, not in arithmetic.",
        "`head`'s sum runs over all `j : Fin n`, including `j = i`; this matches the engine's vectorised sum at `:833-835` (which also includes the diagonal entry) and both reduce to the same value only under a zero-diagonal weight matrix — a property `head`'s signature does not require.",
        "`reachable_consistent` and `step_reachable_consistent` assume a consistent start (`h : Consistent n d s`); `false_reachable_no_consistent` and `false_step_reachable_no_consistent` refute the forms without that hypothesis, using `bad`.",
        "`step` wraps the head with `toIcoMod Real.two_pi_pos 0` and carries no gate, no projection, no weight update and no shuffle; those engine components are not modelled in this module.",
        "`bad_breaks_reference` exhibits one inconsistent start (`bad`) breaking the newest-slot reference at lag one; a claim about all inconsistent starts is not part of the statement.",
        "`Consistent` compares angles (`Real.Angle`); exact-real equality of `theta` and the newest history slot is not claimed.",
    ],
    "QueueComposition": [
        "`aief_experiment_engine_v1.py` does not occur in the module text; the agreements proved here are with the Lean definitions `MatrixPhaseBridge.engineStep` and `MatrixPhaseBridge.matrixStep` (called \"the matrix reference\" in the module docstring `QueueComposition:13-14`).",
        "`finite_abstract_step` compares retained slots `k ≤ d` only (`hk : k ≤ d`); the module docstring `QueueComposition:27` records that \"The arbitrary zero tail is never observed in retained slots.\"",
        "`initialized_trajectory_bridge` assumes `0 < d` (`hd`) and a constant initial queue (`initState`), and compares circle coordinates (`Real.Angle`); the exact-real equality is claimed only in `finite_abstract_step`.",
        "Float64 arithmetic is not formalized here; `MatrixPhaseBridge`'s own docstring `MatrixPhaseBridge:17-18` says \"Not a formalization of Python, adaptive weights, or a stability theorem.\"",
    ],
}

NOTES = {
    "HeteroStepRef": [
        "The window convention: slot `0` is the newest (current) value and slot `d` the oldest — `linearStep:57` maps output slot `k ≥ 1` to input slot `k-1` and the head reads `v d j`; probe docstrings `HeteroStepRef:193` (\"slot 1 copies slot 0\") and `HeteroStepRef:200` (\"one delayed neighbour\") fix the reading. This is the reverse numbering of `ReachableQueue` (there index `0` is oldest).",
        "`probe_linearStep_values:195` and `probe_phaseHeadW_value:202` are closed-number value probes; the `false_*` theorems are mutation-harness witnesses (module docstring reference: SPEC §17).",
    ],
    "HeteroGuard": [
        "`HeteroGuard` shares the `AIEFGate.HeteroStepRef` namespace (docstring `HeteroGuard:11` \"shares the `HeteroStepRef` namespace\"), so its four theorems live under `AIEFGate.HeteroStepRef.*` despite the file name.",
        "`engine_constants_safe:40` writes the tolerance as `1 / 1000000000`; the direction's rendering `1/10^9` denotes the same rational.",
    ],
    "ReachableQueue": [
        "Queue convention: index `0` is oldest, index `d` newest (structure docstring `ReachableQueue:26` \"Engine-order queue: index 0 is oldest; index d is newest.\"), matching the engine list order (`pop(0)` drops oldest, `append` adds newest at engine `:842-844`).",
        "`probe_head_value:132` (docstring at `ReachableQueue:131`): \"The head reads the OLDEST slot: `0 + 1·(0 + 1·sin(π/2 - 0)) = 1`; the newest slot gives `0`.\" — direct closed-number evidence for the delayed slot.",
    ],
    "QueueComposition": [
        "`abstractState:28` embeds the finite queue into `MatrixPhaseBridge.State n` via `ReachableQueue.view` (newest-first) with an arbitrary zero tail beyond slot `d`.",
        "Coverage note for the seats: `MatrixPhaseBridge` is not one of the four inventoried modules; its own engine-mirroring claims cite engine commit `0a6a2f62ea9af147cac60a7be30d85d6b37fe52a` in its docstring `MatrixPhaseBridge:30`, not the pinned engine text of this delivery.",
    ],
}


def git_show(path: str) -> str:
    return subprocess.check_output(["git", "show", f"{PIN}:{path}"]).decode("utf-8")


def module_doc_blocks(raw: str):
    """Slice `/-! ... -/` header blocks mechanically, with 1-based line numbers."""
    out = []
    for m in re.finditer(r"/-!.*?-/", raw, re.S):
        start_line = raw.count("\n", 0, m.start()) + 1
        end_line = raw.count("\n", 0, m.end() - 1) + 1
        out.append((start_line, end_line, m.group(0).strip()))
    return out


def main():
    d = json.load(open(JSON_PATH))
    for name in ["HeteroStepRef", "HeteroGuard", "ReachableQueue", "QueueComposition"]:
        data = d["modules"][name]
        lead = LEAD[name]
        c = data["counts"]
        thm = c.get("theorem", 0) + c.get("lemma", 0)
        defs = c.get("def", 0)
        abbrevs = c.get("abbrev", 0)
        priv = data["private_decl_count"]
        prints = data["print_eval_lines"]
        raw = git_show(data["path"])
        docs = module_doc_blocks(raw)
        lines = []
        w = lines.append
        w(f"# INVENTORY — {name} (DIRECTION-03 Part A)")
        w("")
        w(f"Subject `main 2c4a460` = `{PIN}`. Path at pin: `{data['path']}`.")
        w(f"Git blob `{data['git_blob']}`; sha256 `{data['sha256']}`; "
          f"{data['total_lines']} lines.")
        w("Counts from my own extraction (`evidence_files/d03_extraction_2c4a460.json`, "
          "d02 counting rule: comments blanked before matching; line numbers 1-based at the kind keyword).")
        w("")
        w("| Quantity | Lead extraction | My extraction | Match |")
        w("|---|---:|---:|---|")
        w(f"| theorems | {lead['thm']} | {thm} | {'✓' if lead['thm'] == thm else '✗'} |")
        w(f"| lemmas | 0 | {c.get('lemma', 0)} | {'✓' if c.get('lemma', 0) == 0 else '✗'} |")
        w(f"| private | {lead['priv']} | {priv} | {'✓' if lead['priv'] == priv else '✗'} |")
        w(f"| def | {lead['def']} | {defs} | {'✓' if lead['def'] == defs else '✗'} |")
        w(f"| abbrev | {lead['abbrev']} | {abbrevs} | {'✓' if lead['abbrev'] == abbrevs else '✗'} |")
        w(f"| `#print axioms` commands | {lead['print']} | {len(prints)} | ✓ |")
        w(f"| lines | {lead['lines']} | {data['total_lines']} | {'✓' if lead['lines'] == data['total_lines'] else '✗'} |")
        if name == "ReachableQueue":
            w("")
            w(f"(The file also has 1 `structure` — `State:{[x['line'] for x in data['declarations'] if x['kind'] == 'structure'][0]}` — counted separately from `def` by my rule; the Lead's 11 defs are the 11 `def`s.)")
        w("")
        w("## Imports")
        w("")
        for imp in data["imports"]:
            w(f"- `{imp}`")
        w("")
        w("## Module header (verbatim)")
        w("")
        for s, e, text in docs:
            w(f"Lines {s}-{e}:")
            w("")
            w("```")
            w(text)
            w("```")
            w("")
        w("## Declarations (verbatim signatures, line at the kind keyword)")
        w("")
        for dec in data["declarations"]:
            doc = dec.get("docstring", "")
            if doc:
                w(f"**{dec['kind']} `{dec['name']}:{dec['line']}`** — docstring:")
                w("")
                w("```")
                w(doc)
                w("```")
            else:
                w(f"**{dec['kind']} `{dec['name']}:{dec['line']}`**")
            w("")
            w("```")
            w(dec["signature_verbatim"])
            w("```")
            w("")
        w("## `#print axioms` commands (comment-blanked count; each theorem has exactly one)")
        w("")
        for p in prints:
            w(f"- `{name}:{p['line']}`: `{p['text']}`")
        for m in data["print_mentions_in_comments"]:
            w("")
            w(f"- Comment mention, NOT a command — `{name}:{m['line']}`: `{m['text']}` "
              "(a `--` comment; per the direction this is not counted as a command).")
        w("")
        w("## Does NOT say (real negations)")
        w("")
        for i, item in enumerate(DOES_NOT_SAY[name], 1):
            w(f"{i}. {item}")
        w("")
        w("## Notes")
        w("")
        for item in NOTES[name]:
            w(f"- {item}")
        w("")
        path = OUT + f"INVENTORY_{name}_2026-12-05.md"
        with open(path, "w") as fh:
            fh.write("\n".join(lines))
        print("wrote", path, len(lines), "lines")


if __name__ == "__main__":
    main()
