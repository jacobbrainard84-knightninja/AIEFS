#!/usr/bin/env python3
"""d03_extract.py — independent extraction for Arena_Integrator_02 DIRECTION-03.

Subject: `main` @ 2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b (2c4a460). Read-only:
everything via `git show <sha>:<path>`; no Lean toolchain, no engine run. Run once
by the Integrator pre-deposit; the deposited copy is never run again.

COUNTING RULE (identical to the blessed d02 rule):
  1. Source text is the pinned blob, never the audit-inbox tree.
  2. `--` line comments and nested `/- ... -/` block comments (incl. `/-- -/`
     docstrings) are blanked in place before any match.
  3. A declaration is a line-start match (any indentation) of: optional
     `@[attr ...]` groups, optional modifiers (`private`, `protected`,
     `noncomputable`, `partial`), then `theorem|lemma|def|abbrev|structure|
     instance|example`, then the name. `private` counted by its modifier token.
     `namespace`/`section`/`variable`/`open`/`end` do not affect the count.
  4. A signature runs from the kind keyword to the first top-level `:=` (bracket
     depth 0; a `let` line's `:=` skipped) or top-level `where`, or else the next
     declaration start. Quotes are raw slices at the same offsets (byte-identical
     to the blob by construction), re-verified whitespace-normalised (fail closed).
  5. Line numbers are 1-based over the raw file, at the kind keyword.
  6. `#print axioms` commands are matched on the comment-blanked code only, so a
     `--` comment that merely mentions the phrase (QueueComposition line 136)
     is NOT counted as a command; comment mentions are recorded separately.

WHAT THIS IS NOT: not a Lean parser; `variable` binders not elaborated; the
binders/conclusion split is a bracket heuristic. The verbatim signature is the record.

OUTPUTS (one JSON):
  - `modules`: full extraction of HeteroStepRef, HeteroGuard, ReachableQueue,
    QueueComposition.
  - `context`: declaration heads (kind/name/line) of MatrixPhaseBridge and
    EngineStepRef, so prose references to out-of-scope files can be checked.
  - `engine`: sha256 plus every line matched by the anchor list below.
  - `ledger`: inputs for the three ledger rules (search terms stated).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys

PIN = "2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b"
ENGINE = "aief_experiment_engine_v1.py"
ENGINE_SHA256 = "ca4593fda86a1b0a3d450d68b5ce4bddd08583fdb93deaf17db20dd6b1acdede"
BASE = "lean/AIEFGateCore/AIEFGateCore/"
MODULES = ["HeteroStepRef", "HeteroGuard", "ReachableQueue", "QueueComposition"]
CONTEXT = ["MatrixPhaseBridge", "EngineStepRef"]
CLAIMS = "registry/claims.csv"
ARTIFACTS = "registry/artifacts_current.csv"

DECL_RE = re.compile(
    r"^[ \t]*(?:@\[[^\]]*\][ \t]*)?"
    r"(?:(?:private|protected|noncomputable|partial)[ \t]+)*"
    r"(theorem|lemma|def|abbrev|structure|instance|example)\b"
    r"(?:[ \t]+([A-Za-z_][A-Za-z0-9_'.]*))?",
    re.M,
)
MODIFIER_RE = re.compile(r"\b(private|protected|noncomputable|partial)\b")
PRINT_RE = re.compile(r"^[ \t]*#(print|eval|check|guard)\b.*$", re.M)
PRINT_MENTION_RE = re.compile(r"^[ \t]*--.*#print", re.M)
VARIABLE_RE = re.compile(r"^[ \t]*(variable|include|omit)\b.*$", re.M)
IMPORT_RE = re.compile(r"^[ \t]*import\b.*$", re.M)

PROSE_KEYWORDS = [
    "queue", "delay", "history", "oldest", "newest", "shift", "wrap", "modulo",
    "coupling", "sin", "phase", "theta", "window", "guard", "gap", "rational",
    "hetero", "toicomod", "mod 2", "head", "tail",
]

# engine anchors: (label, kind, regex [, end_regex | before, after])
ENGINE_ANCHORS = [
    ("FROZEN_DT", "line", r"^FROZEN_DT = "),
    ("FROZEN_A", "line", r"^FROZEN_A = "),
    ("FROZEN_Q", "line", r"^FROZEN_Q = "),
    ("FROZEN_DELTA", "line", r"^FROZEN_DELTA = "),
    ("FROZEN_GAP_TOL", "line", r"^FROZEN_GAP_TOL = "),
    ("FROZEN_ALPHA", "line", r"^FROZEN_ALPHA = "),
    ("FROZEN_CAPACITY", "line", r"^FROZEN_CAPACITY = "),
    ("capacity_property", "around", r"^    def capacity\(self\)", 1, 2),
    ("theta_update_region", "around", r"^    # Update theta$", 0, 9),
    ("history_region", "around", r"^    # Update history$", 0, 3),
    ("post_check", "span", r"    # Validate projection",
     r"        raise RuntimeError\(f\"Gap projection failed: g_min=\{g_min\}\"\)"),
    ("delayed_read_theta", "line", r"    delayed = state\.history\[0\]"),
    ("coupling", "span", r"    coupling = np\.sum\(", r"    \)"),
    ("theta_update", "span", r"    state\.theta = np\.mod\(", r"    \)"),
    ("history_append", "span", r"    state\.history\.append\(state\.theta\.copy\(\)\)",
     r"        state\.history\.pop\(0\)"),
]


def git_show(path: str, sha: str = PIN) -> str:
    return subprocess.check_output(["git", "show", f"{sha}:{path}"]).decode("utf-8")


def blank_comments(s: str):
    out = list(s)
    blocks = []
    i, depth, bstart = 0, 0, None
    n = len(s)
    while i < n:
        if depth == 0 and s.startswith("--", i):
            j = s.find("\n", i)
            j = n if j == -1 else j
            for k in range(i, j):
                out[k] = " "
            i = j
            continue
        if depth == 0 and s.startswith("/-", i):
            depth = 1
            bstart = i
            out[i] = out[i + 1] = " "
            i += 2
            continue
        if depth > 0 and s.startswith("/-", i):
            depth += 1
            out[i] = out[i + 1] = " "
            i += 2
            continue
        if depth > 0 and s.startswith("-/", i):
            depth -= 1
            out[i] = out[i + 1] = " "
            if depth == 0 and bstart is not None:
                blocks.append({"start": bstart, "end": i + 2, "text": s[bstart:i + 2]})
                bstart = None
            i += 2
            continue
        if depth > 0 and s[i] != "\n":
            out[i] = " "
        i += 1
    if depth != 0:
        raise ValueError("unclosed block comment")
    return "".join(out), blocks


OPENERS = "([{⟨⦃"
CLOSERS = ")]}⟩⦄"


def statement_end(code: str, start: int, limit):
    depth = 0
    i = start
    n = min(len(code) - 1, limit if limit is not None else len(code) - 1)
    while i < n:
        c = code[i]
        if c in OPENERS:
            depth += 1
        elif c in CLOSERS:
            depth -= 1
        elif depth == 0:
            if code.startswith(":=", i):
                line_start = code.rfind("\n", start, i) + 1
                if "let" in code[line_start:i]:
                    i += 2
                    continue
                return i, ":="
            if code.startswith("where", i):
                after = code[i + 5:i + 6]
                before = code[i - 1:i]
                if (not (before and (before.isalnum() or before == "_"))) and \
                        (not (after and (after.isalnum() or after == "_"))):
                    return i, "where"
        i += 1
    if limit is not None:
        return limit, "next-decl"
    raise ValueError(f"no statement end from offset {start}")


def norm_ws(s: str) -> str:
    return " ".join(s.split())


def split_binders(sig: str):
    depth = 0
    top_colons = []
    for i, c in enumerate(sig):
        if c in OPENERS:
            depth += 1
        elif c in CLOSERS:
            depth -= 1
        elif c == ":" and depth == 0:
            if sig.startswith(":=", i):
                continue
            top_colons.append(i)
    if not top_colons:
        return [], sig.strip()
    cut = top_colons[-1]
    head, conclusion = sig[:cut], sig[cut + 1:]
    binders = re.findall(r"[\(\{⦃⟨][^()\{\}⦃⦄⟨⟩]*?[:][^()\{\}⦃⦄⟨⟩]*?[\)\}⦃⟩]", head)
    return [b.strip() for b in binders], conclusion.strip()


def docstring_for(blocks, decl_start: int, raw: str):
    best = None
    for b in blocks:
        if b["end"] <= decl_start:
            gap = raw[b["end"]:decl_start]
            if gap.count("\n") <= 2 and re.match(r"^[ \t]*$", gap.replace("\n", "")):
                best = b
    return best["text"].strip() if best else ""


def extract_module(name: str, full: bool = True):
    path = BASE + name + ".lean"
    raw = git_show(path)
    code, blocks = blank_comments(raw)
    blob = subprocess.check_output(["git", "rev-parse", f"{PIN}:{path}"]).decode().strip()
    decls = []
    counts = {}
    private_names = []
    for m in DECL_RE.finditer(code):
        kind, dname = m.groups()
        head = m.group(0)
        mods = sorted(set(MODIFIER_RE.findall(head)))
        line = code.count("\n", 0, m.start()) + 1
        counts[kind] = counts.get(kind, 0) + 1
        is_private = "private" in mods
        if is_private:
            private_names.append({"name": dname, "kind": kind, "line": line})
        if not full:
            decls.append({"kind": kind, "name": dname, "line": line, "private": is_private})
            continue
        end, end_rule = statement_end(code, m.start(),
                                      (lambda nxt: nxt.start() if nxt else None)(DECL_RE.search(code, m.end())))
        sig_raw = raw[m.start():end]
        sig_code = code[m.start():end]
        try:
            blanked_sig, _ = blank_comments(sig_raw)
            verified = norm_ws(blanked_sig) == norm_ws(sig_code)
            verify_method = "comment-blanked"
        except ValueError:
            verified = norm_ws(sig_raw) == norm_ws(sig_code)
            verify_method = "raw-equal (comment straddles span; offsets by construction)"
        if not verified:
            raise ValueError(f"quote verification failed: {name}.{dname}")
        binders, conclusion = split_binders(sig_code.strip())
        decls.append({
            "kind": kind, "name": dname, "line": line,
            "modifiers": mods, "private": is_private,
            "signature_verbatim": sig_raw.strip(),
            "binders_heuristic": binders, "conclusion_heuristic": conclusion,
            "docstring": docstring_for(blocks, m.start(), raw),
            "end_rule": end_rule, "verified": verified,
            "verify_method": verify_method,
        })
    prints = [{"line": code.count("\n", 0, m.start()) + 1, "text": m.group(0).strip()}
              for m in PRINT_RE.finditer(code)]
    print_mentions_in_comments = [
        {"line": raw.count("\n", 0, m.start()) + 1, "text": m.group(0).strip()}
        for m in PRINT_MENTION_RE.finditer(raw)]
    imports = [m.group(0).strip() for m in IMPORT_RE.finditer(code)]
    out = {
        "module": name, "path": path, "git_blob": blob,
        "total_lines": raw.count("\n") + (0 if raw.endswith("\n") else 1),
        "sha256": hashlib.sha256(raw.encode()).hexdigest(),
        "counts": counts, "private_decl_count": len(private_names),
        "private_decls": private_names, "imports": imports,
        "print_eval_lines": prints,
        "print_mentions_in_comments": print_mentions_in_comments,
        "declarations": decls,
    }
    if full:
        out["variable_lines"] = [
            {"line": code.count("\n", 0, m.start()) + 1, "text": m.group(0).strip()}
            for m in VARIABLE_RE.finditer(code)]
    return out


def engine_map():
    raw = git_show(ENGINE)
    sha = hashlib.sha256(raw.encode()).hexdigest()
    if sha != ENGINE_SHA256:
        print("ENGINE SHA MISMATCH", sha, file=sys.stderr)
        sys.exit(1)
    lines = raw.splitlines()
    anchors = {}
    for entry in ENGINE_ANCHORS:
        label, kind, pat = entry[0], entry[1], entry[2]
        if kind == "line":
            hits = [i + 1 for i, l in enumerate(lines) if re.search(pat, l)]
            anchors[label] = {"kind": "line", "lines": hits,
                              "text": [lines[i - 1] for i in hits]}
        elif kind == "around":
            before, after = entry[3], entry[4]
            hits = []
            for i, l in enumerate(lines):
                if re.search(pat, l):
                    hits.extend(range(max(1, i + 1 - before), min(len(lines), i + 1 + after) + 1))
            hits = sorted(set(hits))
            anchors[label] = {"kind": "around", "lines": hits,
                              "text": [lines[n - 1] for n in hits]}
        else:
            end_pat = entry[3]
            spans = []
            i = 0
            while i < len(lines):
                if re.search(pat, lines[i]):
                    j = i
                    while j + 1 < len(lines) and not re.search(end_pat, lines[j + 1]):
                        j += 1
                    spans.append([i + 1, min(j + 2, len(lines))])
                    i = j + 1
                else:
                    i += 1
            covered = sorted({n for s in spans for n in range(s[0], s[1] + 1)})
            anchors[label] = {"kind": "span", "spans": spans, "lines": covered,
                              "text": [lines[n - 1] for n in covered[:8]]}
    return sha, anchors, len(lines)


def csv_rows(text: str):
    import csv
    import io
    yield from csv.DictReader(io.StringIO(text))


def ledger_inputs(decls_by_module):
    rows = list(csv_rows(git_show(CLAIMS)))
    fields = list(rows[0].keys()) if rows else []
    file_hits, name_hits, prose_candidates = [], [], []
    for mod, data in decls_by_module.items():
        terms = [f"{mod}.lean", f"{BASE}{mod}.lean", f"AIEFGateCore.{mod}"]
        for ri, row in enumerate(rows):
            for f in fields:
                v = row[f] or ""
                for t in terms:
                    if t in v:
                        file_hits.append({"module": mod, "row_index": ri,
                                          "claim_id": row.get("claim_id"), "field": f,
                                          "term": t, "snippet": v[:160]})
        thm_names = [d["name"] for d in data["declarations"]
                     if d["kind"] in ("theorem", "lemma", "def", "abbrev") and d["name"]]
        for ri, row in enumerate(rows):
            blob = " || ".join((row[f] or "") for f in fields)
            for t in thm_names:
                if re.search(r"(?<![\w'.])" + re.escape(t) + r"(?![\w'.])", blob):
                    name_hits.append({"module": mod, "row_index": ri,
                                      "claim_id": row.get("claim_id"), "name": t})
    for ri, row in enumerate(rows):
        blob = " || ".join((row[f] or "") for f in fields).lower()
        kws = sorted({k for k in PROSE_KEYWORDS if k in blob})
        if kws:
            prose_candidates.append({"row_index": ri, "claim_id": row.get("claim_id"),
                                     "keywords": kws,
                                     "statement_head": (row.get("statement") or "")[:120]})
    art = [line for line in git_show(ARTIFACTS).splitlines()
           if any(m + ".lean" in line for m in MODULES)]
    return {"claims_rows": len(rows), "claims_fields": fields,
            "file_level_hits": file_hits, "literal_name_hits": name_hits,
            "prose_candidates_flagged": prose_candidates,
            "artifacts_current_rows_for_modules": art}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    eng_sha, eng_anchors, eng_lines = engine_map()
    by_module = {name: extract_module(name) for name in MODULES}
    context = {name: extract_module(name, full=False) for name in CONTEXT}
    report = {
        "meta": {
            "direction": "DIRECTION-03",
            "pin": PIN, "engine_path": ENGINE, "engine_sha256": eng_sha,
            "engine_total_lines": eng_lines,
            "counting_rule": "d02 rule (comments blanked; line-start decls; print commands on blanked code)",
        },
        "modules": by_module,
        "context": context,
        "engine_anchors": eng_anchors,
        "ledger": ledger_inputs(by_module),
    }
    with open(args.out, "w") as fh:
        json.dump(report, fh, indent=1, sort_keys=True)
    for name, data in by_module.items():
        c = data["counts"]
        print(f"{name}: lines={data['total_lines']} blob={data['git_blob'][:12]} "
              f"thm={c.get('theorem', 0)} lem={c.get('lemma', 0)} def={c.get('def', 0)} "
              f"abbrev={c.get('abbrev', 0)} struct={c.get('structure', 0)} "
              f"priv={data['private_decl_count']} prints={len(data['print_eval_lines'])} "
              f"print_mentions_in_comments={len(data['print_mentions_in_comments'])}")


if __name__ == "__main__":
    main()
