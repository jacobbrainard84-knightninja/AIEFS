#!/usr/bin/env python3
"""rep4_extract_v2.py — independent extraction for Arena_Integrator_02 wave 4 replication.

Subject: `main` @ 2c4a4605c675ee6b99e4b2f5ac4820080a98ae5b (2c4a460). Read-only:
everything is read with `git show <sha>:<path>`; no Lean toolchain, no engine run,
no test. Run once by the Integrator before deposit; the deposited copy is never
run again.

COUNTING RULE (stated so a recount can disagree precisely):
  1. Source text is the pinned blob, never the audit-inbox tree.
  2. `--` line comments and nested `/- ... -/` block comments (including
     `/-- ... -/` docstrings) are blanked in place (same length, same line
     breaks) before any match. No declaration is ever matched inside a comment.
  3. A declaration is a line-start match (any indentation) of: optional
     `@[attr ...]` groups, optional modifier tokens (`private`, `protected`,
     `noncomputable`, `partial`), then one of the kind keywords
     `theorem|lemma|def|structure|abbrev|instance|example`, then the name.
     `private` is counted by the presence of the `private` modifier token in
     the matched head. `namespace`, `section`, `variable`, `open` and
     `end` lines do not affect the count. Indented declarations count.
  4. A signature runs from the kind keyword to the first top-level `:=`
     (bracket depth 0 over () [] {} ⟨⟩ ⦃ ⦄; a `:=` on a line whose prefix
     contains `let` is skipped) or, if none, the first top-level `where`.
     The stored quote is the raw slice at the same offsets, so it is
     byte-identical to the pinned blob by construction; each quote is
     re-verified by whitespace-normalised containment against the raw text
     and flagged `verified` (fail closed).
  5. Line numbers are 1-based over the raw file and refer to the kind keyword.

v2 CORRECTION (2026-12-05, same day, pre-delivery): v1's `statement_end` searched only
for a top-level `:=`/`where`, so a pattern-matching def with `|` equations and no `:=`
(e.g. `Phase.phaseTrace`, `PhaseCoherence.coherenceTrace`) quoted through the NEXT
declaration head. v2 ends such statements at the next declaration start and records
`end_rule` per decl (`:=`, `where`, or `next-decl`). Counts are unchanged; only the
two affected quotes are cut correctly. v1 remains deposited untouched (add-only).

WHAT THIS IS NOT: not a Lean parser. `variable` binders, `include`/`omit` and
implicit arguments are not elaborated; hypotheses/conclusion are a bracket
heuristic over the signature (binders = parenthesised groups containing a
top-level-in-group `:`; conclusion = text after the last top-level `:`).
The verbatim signature is the record; the split is a convenience.

LEDGER INPUTS (rules applied by hand in LEDGER_2026-12-05.md, using this output):
  - file-level: substring search of `<Name>.lean`, `lean/AIEFGateCore/AIEFGateCore/<Name>.lean`
    and `AIEFGateCore.<Name>` in every field of every row.
  - literal declaration name: each extracted theorem/lemma name as a whole word
    in every field.
  - prose candidates: rows flagged by keyword only (never counted as citations).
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
MODULES = ["PhaseIncrement", "PhaseCoherence", "CoherenceMotion", "FrequencyLock"]
CLAIMS = "registry/claims.csv"
ARTIFACTS = "registry/artifacts_current.csv"

DECL_RE = re.compile(
    r"^[ \t]*(?:@\[[^\]]*\][ \t]*)?"
    r"(?:(?:private|protected|noncomputable|partial)[ \t]+)*"
    r"(theorem|lemma|def|structure|abbrev|instance|example)\b"
    r"(?:[ \t]+([A-Za-z_][A-Za-z0-9_'.]*))?",
    re.M,
)
MODIFIER_RE = re.compile(r"\b(private|protected|noncomputable|partial)\b")
PRINT_RE = re.compile(r"^[ \t]*#(print|eval|check|guard)\b.*$", re.M)
VARIABLE_RE = re.compile(r"^[ \t]*(variable|include|omit)\b.*$", re.M)
IMPORT_RE = re.compile(r"^[ \t]*import\b.*$", re.M)
NS_RE = re.compile(r"^[ \t]*(namespace|section|end)\b.*$", re.M)

PROSE_KEYWORDS = [
    "lock", "phase", "coher", "ema", "alpha", "\u03b1", "delay",
    "increment", "wrap", "history", "frequen", "omega", "\u03c9",
]


def git_show(path: str, sha: str = PIN) -> str:
    return subprocess.check_output(["git", "show", f"{sha}:{path}"]).decode("utf-8")


def blank_comments(s: str):
    """Blank comments in place. Returns (blanked, blocks) where blocks is a list
    of dicts {start, end, text} for /- ... -/ blocks (raw text)."""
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


def statement_end(code: str, start: int, limit: int) -> tuple:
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
    """Heuristic: binders = parenthesised groups containing ':' before the last
    top-level ':'; conclusion = text after the last top-level ':'."""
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


def extract_module(name: str):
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
        nxt = DECL_RE.search(code, m.end())
        end, end_rule = statement_end(code, m.start(), nxt.start() if nxt else None)
        sig_raw = raw[m.start():end]
        sig_code = code[m.start():end]
        verified = norm_ws(sig_raw) == norm_ws(sig_code)
        if not verified:
            raise ValueError(f"quote verification failed: {name}.{dname}")
        binders, conclusion = split_binders(sig_code.strip())
        counts[kind] = counts.get(kind, 0) + 1
        is_private = "private" in mods
        if is_private:
            private_names.append({"name": dname, "kind": kind, "line": line})
        decls.append({
            "kind": kind,
            "name": dname,
            "line": line,
            "modifiers": mods,
            "private": is_private,
            "signature_verbatim": sig_raw.strip(),
            "binders_heuristic": binders,
            "conclusion_heuristic": conclusion,
            "docstring": docstring_for(blocks, m.start(), raw),
            "end_rule": end_rule,
            "verified": verified,
        })
    prints = [{"line": code.count("\n", 0, m.start()) + 1, "text": m.group(0).strip()}
              for m in PRINT_RE.finditer(code)]
    variables = [{"line": code.count("\n", 0, m.start()) + 1, "text": m.group(0).strip()}
                 for m in VARIABLE_RE.finditer(code)]
    imports = [m.group(0).strip() for m in IMPORT_RE.finditer(code)]
    ns_lines = [{"line": code.count("\n", 0, m.start()) + 1, "text": m.group(0).strip()}
                for m in NS_RE.finditer(code)]
    return {
        "module": name,
        "path": path,
        "git_blob": blob,
        "total_lines": raw.count("\n") + (0 if raw.endswith("\n") else 1),
        "sha256": hashlib.sha256(raw.encode()).hexdigest(),
        "counts": counts,
        "private_decl_count": len(private_names),
        "private_decls": private_names,
        "imports": imports,
        "namespace_section_lines": ns_lines,
        "variable_lines": variables,
        "print_eval_lines": prints,
        "declarations": decls,
    }


def ledger_inputs(decls_by_module):
    rows_text = git_show(CLAIMS)
    rows = list(csv_rows(rows_text))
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
                     if d["kind"] in ("theorem", "lemma") and d["name"]]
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
                                     "keywords": kws, "statement_head": (row.get("statement") or "")[:120]})
    art = []
    art_text = git_show(ARTIFACTS)
    for line in art_text.splitlines():
        if any(m + ".lean" in line for m in MODULES):
            art.append(line)
    return {
        "claims_rows": len(rows),
        "claims_fields": fields,
        "file_level_hits": file_hits,
        "literal_name_hits": name_hits,
        "prose_candidates_flagged": prose_candidates,
        "artifacts_current_rows_for_modules": art,
    }


def csv_rows(text: str):
    import csv
    import io
    yield from csv.DictReader(io.StringIO(text))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    engine_raw = git_show(ENGINE)
    engine_sha = hashlib.sha256(engine_raw.encode()).hexdigest()
    if engine_sha != ENGINE_SHA256:
        print(f"ENGINE SHA MISMATCH: {engine_sha}", file=sys.stderr)
        sys.exit(1)
    by_module = {}
    for name in MODULES:
        by_module[name] = extract_module(name)
    report = {
        "subject_sha": PIN,
        "engine_sha256_verified": engine_sha,
        "counting_rule": "see docstring of rep4_extract_v2.py (comment-blanked matching, "
                         "line-start declarations, signature to first top-level := or where)",
        "limitations": "text extraction only; variable binders and implicit arguments "
                       "not elaborated; binders/conclusion split is a bracket heuristic; "
                       "keyword and name hits are not semantic coverage",
        "modules": by_module,
        "ledger": ledger_inputs(by_module),
    }
    with open(args.out, "w") as fh:
        json.dump(report, fh, indent=1, sort_keys=True)
        fh.write("\n")
    for name, data in by_module.items():
        print(name, data["git_blob"], data["total_lines"], data["counts"],
              "private:", data["private_decl_count"], file=sys.stderr)
    print("ledger rows:", report["ledger"]["claims_rows"],
          "file-level hits:", len(report["ledger"]["file_level_hits"]),
          "literal-name hits:", len(report["ledger"]["literal_name_hits"]),
          "prose candidates:", len(report["ledger"]["prose_candidates_flagged"]),
          file=sys.stderr)


if __name__ == "__main__":
    main()
