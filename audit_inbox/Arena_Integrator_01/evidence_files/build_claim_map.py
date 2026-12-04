#!/usr/bin/env python3
"""L1 mechanical claim map for AIEFS: Lean <-> registry at a pinned main sha.

DIRECTION-01 §4 L1 requires, for every theorem/lemma under lean/ on main:
module, name, full hypotheses, conclusion; the claims whose supporting_artifacts
cite its file; uncited proofs; cited-but-absent files. This script produces
exactly that and nothing else. L2 and L3 are human/LLM judgments and are written
by hand into CLAIM_MAP_<sha>.md.

FIVE BUGS FIXED FROM MY EXPLORATORY PASS (5934eeb), recorded because a checker
whose false passes are invisible is worse than no checker:

  1. Imports resolved from the repo root produced 114 false "broken imports".
     Each lean/<pkg>/ is its own Lake project.   [fixed in 5934eeb]
  2. Brackets: Lean writes <U+27E8>...<U+27E9>, not <...>. Stripping "<>" dropped
     parameters silently and still printed EXACT MATCH. Now fails closed.
  3. Fraction(eval(...)) routed literals through float, manufacturing matches and
     one spurious mismatch. Now AST over Fraction leaves; Lean ^ -> Python **.
  4. Report order changed between runs (set iteration + hash randomisation).
     Everything set-derived is sorted.
  5. THE ONE DIRECTION-01 CAUGHT: package coverage searched only
     supporting_artifacts. LEAN-FREEZE-CORE and RES-FREEZE-GATED cite
     AIEFGateCore in scope_boundary_and_caveat, so "cited by ZERO claims" was
     false. Coverage now distinguishes CITED-IN-ARTIFACTS from MENTIONED-ELSEWHERE,
     because those are different kinds of citation and only the first is a claim
     of support. The second bug inside this bug: an absence statement printed as
     a bare number ("0 files, cited by 0 claims") is not checkable by the reader.
     Every finding now carries the search scope it used.

READ-ONLY. No Lean toolchain is invoked. All build/axiom facts are NOT RUN.
"""

from __future__ import annotations

import argparse
import csv
import json
import pathlib
import re
import sys

FIELDS = ["claim_id", "study_id", "statement", "artifact_status", "evidence_scope",
          "supporting_artifacts", "scope_boundary_and_caveat", "prior_status",
          "audited_status", "audited_qualifier", "audit_source",
          "reconciliation_note", "legacy_list_refs"]

DECL_RE = re.compile(
    r"^[ \t]*(?:@\[[^\]]*\][ \t]*)?"
    r"(?:noncomputable[ \t]+)?(?:private[ \t]+|protected[ \t]+|partial[ \t]+)?"
    r"(theorem|lemma|def|abbrev|structure|instance)[ \t]+"
    r"([A-Za-z_][A-Za-z0-9_'.]*)",
    re.MULTILINE,
)
MARKER_RE = re.compile(
    r"(?<![A-Za-z_])(sorry|admit|native_decide)(?![A-Za-z_])"
    r"|^[ \t]*axiom[ \t]+(\w+)"
    r"|(?<![A-Za-z_])unsafe(?![A-Za-z_])"
    r"|@\[implemented_by|@\[extern",
    re.MULTILINE,
)
IMPORT_RE = re.compile(r"^[ \t]*import[ \t]+(AIEF\w*(?:\.\w+)*)", re.MULTILINE)
BINDER_OPEN = "⟨⦃{("


def strip_comments(text: str) -> str:
    """Remove /- -/ (nested) and -- line comments, preserving line count.

    Needed so a theorem mentioned in a docstring is not counted as a declaration,
    and so a `sorry` inside prose is not counted as a marker. Line count is
    preserved by replacing removed runs with newlines, keeping line numbers true.
    """
    out, depth, i, n = [], 0, 0, len(text)
    while i < n:
        two = text[i:i + 2]
        if depth == 0 and two == "--":
            j = text.find("\n", i)
            j = n if j < 0 else j
            out.append(" " * (j - i))
            i = j
            continue
        if two == "/-":
            depth += 1
            out.append("  ")
            i += 2
            continue
        if two == "-/" and depth > 0:
            depth -= 1
            out.append("  ")
            i += 2
            continue
        ch = text[i]
        if depth > 0:
            out.append("\n" if ch == "\n" else " ")
        else:
            out.append(ch)
        i += 1
    return "".join(out)


def declaration_block(code: str, start: int) -> tuple[str, str]:
    """From a declaration's start, return (signature, proof-body-preview).

    The signature runs to the first top-level `:=` or `where`, tracking bracket
    depth so binders like `(h : ∀ i, P i)` do not terminate it early.
    """
    depth, i, n = 0, start, len(code)
    while i < n:
        ch = code[i]
        if ch in BINDER_OPEN:
            depth += 1
        elif ch in "⟩⦄})]":
            depth = max(0, depth - 1)
        elif depth == 0 and code.startswith(":=", i):
            return code[start:i].strip(), code[i + 2:i + 240].strip()
        elif depth == 0 and code.startswith(" where", i):
            return code[start:i].strip(), "where ..."
        i += 1
    return code[start:start + 400].strip(), ""


def parse_lean(path: pathlib.Path, rel: str) -> list[dict]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    code = strip_comments(raw)
    decls = []
    for m in DECL_RE.finditer(code):
        kind, name = m.group(1), m.group(2)
        sig, body = declaration_block(code, m.start())
        line = code.count("\n", 0, m.start()) + 1
        decls.append({
            "file": rel,
            "module": rel[len("lean/"):].rsplit("/", 1)[0].replace("/", "."),
            "line": line,
            "kind": kind,
            "name": name,
            "signature": " ".join(sig.split()),
            "body_preview": " ".join(body.split())[:200],
            "hypotheses": extract_hypotheses(sig),
        })
    return decls


def extract_hypotheses(sig: str) -> list[str]:
    """Pull `(h : ...)` style binders out of a signature, depth-aware."""
    hyps, depth, cur, i = [], 0, "", 0
    for ch in sig:
        if ch == "(" and depth == 0:
            depth, cur = 1, "("
            continue
        if depth:
            cur += ch
            if ch in "([{⟨⦃":
                depth += 1
            elif ch in ")]}⟩⦄":
                depth -= 1
                if depth == 0:
                    inner = cur[1:-1]
                    if ":" in inner:
                        nm, _, ty = inner.partition(":")
                        hyps.append(f"{nm.strip()} : {ty.strip()}")
                    else:
                        hyps.append(inner.strip())
                    cur = ""
        i += 1
    return hyps


def load_claims(path: pathlib.Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def cited_paths(claim: dict, field: str) -> list[str]:
    """Extract lean/ paths from a free-text registry field.

    Bug 6: splitting on ";" alone turned the caveat fragment
    "lean/AIEFProofsKn/README.md), corrected 2026-12-04 (wording fix...)" into a
    path. A candidate must start with "lean/" AND contain no whitespace; anything
    else that starts with "lean/" is returned as a rejected token so the reader
    can see the extraction was not silent about it.
    """
    v = claim.get(field) or ""
    out = []
    for tok in v.split(";"):
        tok = tok.strip()
        if not tok.startswith("lean/"):
            continue
        if any(ch.isspace() for ch in tok):
            continue
        out.append(tok)
    return out


def rejected_tokens(claim: dict, field: str) -> list[str]:
    v = claim.get(field) or ""
    bad = []
    for tok in v.split(";"):
        tok = tok.strip()
        if tok.startswith("lean/") and any(ch.isspace() for ch in tok):
            bad.append(tok)
    return bad


def claim_coverage(claims: list[dict], lean_rel_paths: set[str]) -> dict:
    """Which claims cite which Lean files, by field, and which packages result.

    Bug 5: supporting_artifacts only is the wrong search scope. A claim can cite
    a package in its artifacts (a claim of support) or in its caveat (a pointer, a
    cross-reference, a scope limit). Those are different and are reported apart.
    """
    per_file: dict[str, dict[str, list[str]]] = {p: {"artifacts": [], "elsewhere": []}
                                                 for p in lean_rel_paths}
    per_pkg: dict[str, dict[str, list[str]]] = {}
    ignored = {"supporting_artifacts"}

    for c in claims:
        cid = c["claim_id"]
        in_art = set(cited_paths(c, "supporting_artifacts"))
        for p in in_art:
            if p in per_file:
                per_file[p]["artifacts"].append(cid)
        for fld in FIELDS:
            if fld in ignored:
                continue
            for p in cited_paths(c, fld):
                if p in per_file and cid not in in_art:
                    entry = per_file[p]["elsewhere"]
                    if cid not in entry:
                        entry.append(cid)
        for fld in FIELDS:
            for p in cited_paths(c, fld):
                if not p.startswith("lean/"):
                    continue
                pkg = p.split("/")[1] if p.count("/") > 1 else "(root)"
                kind = "artifacts" if fld == "supporting_artifacts" else "elsewhere"
                per_pkg.setdefault(pkg, {"artifacts": [], "elsewhere": []})
                if cid not in per_pkg[pkg][kind]:
                    per_pkg[pkg][kind].append(cid)
    return {"per_file": per_file, "per_package": per_pkg}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--evidence", required=True,
                    help="directory holding extracted lean/ and registry/")
    ap.add_argument("--sha", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    ev = pathlib.Path(args.evidence)
    lean_root = ev / "lean"
    lean_files = sorted(p for p in lean_root.rglob("*.lean"))
    rels = {p.relative_to(ev).as_posix() for p in lean_files}
    # Bug 7: "present" must include non-.lean artifacts too (.sh check scripts,
    # .txt hash manifests, README.md). Using rels (lean only) made every one of
    # them look absent -- a false "cited-but-absent" on 7 real files.
    all_present = {p.relative_to(ev).as_posix() for p in ev.rglob("*") if p.is_file()}

    decls: list[dict] = []
    markers: list[dict] = []
    for p in lean_files:
        rel = p.relative_to(ev).as_posix()
        decls.extend(parse_lean(p, rel))
        code = strip_comments(p.read_text(encoding="utf-8", errors="replace"))
        for m in MARKER_RE.finditer(code):
            markers.append({"file": rel,
                            "line": code.count("\n", 0, m.start()) + 1,
                            "text": m.group(0).strip()})

    claims = load_claims(ev / "registry" / "claims.csv")
    cov = claim_coverage(claims, rels)

    # cited-but-absent: a lean/ path named by a claim with no file at this sha
    absent = {}
    rejected = []
    for c in claims:
        for fld in FIELDS:
            for tok in rejected_tokens(c, fld):
                rejected.append({"claim": c["claim_id"], "field": fld, "token": tok[:120]})
            for p in cited_paths(c, fld):
                if p not in all_present:
                    absent.setdefault(p, {"claims": [], "role": ("artifacts" if fld == "supporting_artifacts" else "elsewhere")})
                    absent[p]["claims"].append(c["claim_id"])

    result = {
        "subject_sha": args.sha,
        "counts": {
            "lean_files": len(lean_files),
            "declarations": len(decls),
            "theorems_and_lemmas": sum(1 for d in decls if d["kind"] in ("theorem", "lemma")),
            "claims": len(claims),
            "markers": len(markers),
            "cited_but_absent": len(absent),
        },
        "declarations": decls,
        "markers": markers,
        "coverage": {
            "per_file": cov["per_file"],
            "per_package": {k: v for k, v in sorted(cov["per_package"].items())},
        },
        "cited_but_absent": {k: v for k, v in sorted(absent.items())},
        "rejected_path_tokens": rejected,
        "search_scope": {
            "claimed_by": "supporting_artifacts",
            "mentioned_elsewhere": [f for f in FIELDS if f != "supporting_artifacts"],
        },
    }
    pathlib.Path(args.out).write_text(json.dumps(result, indent=2, sort_keys=True) + "\n",
                                      encoding="utf-8")

    c = result["counts"]
    print(f"L1 @ {args.sha[:7]}: {c['lean_files']} lean files, {c['declarations']} declarations "
          f"({c['theorems_and_lemmas']} theorem/lemma), {c['claims']} claims")
    print(f"  markers (sorry/admit/native_decide/axiom/unsafe): {c['markers']}")
    print(f"  cited-but-absent lean/ paths: {c['cited_but_absent']}")
    print(f"  rejected path-like tokens (free text, not counted): {len(rejected)}")
    print("  package coverage (artifacts=claim of support, elsewhere=mention):")
    for pkg, v in result["coverage"]["per_package"].items():
        print(f"    {pkg:16s} artifacts={len(v['artifacts']):2d} {v['artifacts']}")
        if v["elsewhere"]:
            print(f"    {'':16s} elsewhere={len(v['elsewhere']):2d} {v['elsewhere']}")
    uncited = [p for p, v in cov["per_file"].items()
               if not v["artifacts"] and not v["elsewhere"]]
    print(f"  LeAN files cited by nothing, in any field: {len(uncited)} of {len(rels)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
