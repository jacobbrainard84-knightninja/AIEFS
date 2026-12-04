#!/usr/bin/env python3
"""Static Lean-claim integrity checker for the AIEF repository.

WHAT THIS IS
------------
The integrator question is two questions sharing a word:

  1. Does a claim match what the Lean actually proves?
  2. Is that Lean theorem actually connected to the Python engine?

The first is about statement-to-statement correspondence. The second is about
object-to-object correspondence. This tool answers the parts of both that are
mechanically decidable, and it refuses to guess at the parts that are not.

IT DOES NOT RUN LEAN
--------------------
There is no `lean`, `lake` or `elan` in this environment. Nothing here can
certify a build, reproduce `#print axioms`, or prove a theorem. What it can do
is read 60 files against a registry and find the places where the claim and the
artifact disagree about what exists, what is cited, and what is named.

That distinction is the whole design. A checker that quietly substituted static
text analysis for verification would be worse than no checker, because it would
launder uncertainty into a green tick.

WHAT IT CHECKS (layer 1, mechanical)
------------------------------------
  A. artifact existence      every path a claim cites exists at that ref
  B. citation completeness   files that prove the claim's stated form but are
                             not in its supporting_artifacts
  C. marker scan             sorry / admit / native_decide / axiom / unsafe /
                             @[implemented_by] / @[extern] in Lean sources
  D. import resolution       every `import AIEFProofs.X` has a file
  E. orphans                 .lean files unreachable from the root module
  F. package coverage        Lean packages cited by zero claims

WHAT IT DOES NOT CHECK (layer 2, human/LLM judgment)
----------------------------------------------------
  * whether a theorem's CONCLUSION is the claim's conclusion
  * whether the HYPOTHESES are stronger than the claim admits
  * whether the scope note is narrower than the claim's scope
Those are emitted as a review sheet (--review-sheet) with the theorem
statements inlined, because they are judgments and this tool does not make them.

Usage:
    python3 check_lean_claims.py --ref origin/main
    python3 check_lean_claims.py --ref HEAD --review-sheet
    python3 check_lean_claims.py --all-refs
"""

from __future__ import annotations

import argparse
import csv
import json
import pathlib
import re
import subprocess
import sys

REPO = pathlib.Path(__file__).resolve().parents[2]
REGISTRY = REPO / "audits" / "literature" / "baseline" / "claims.csv"
HERE = pathlib.Path(__file__).resolve().parent

MARKER_RE = re.compile(
    r"(?<![A-Za-z_])(sorry|admit|native_decide)(?![A-Za-z_])"
    r"|^\s*axiom\s+(\w+)"
    r"|(?<![A-Za-z_])unsafe(?![A-Za-z_])"
    r"|@\[implemented_by|@\[extern",
    re.MULTILINE,
)
DECL_RE = re.compile(
    r"^\s*(?:@\[[^\]]*\]\s*)?"
    r"(?:noncomputable\s+)?(?:private\s+|protected\s+|partial\s+)?"
    r"(theorem|lemma|def|abbrev|structure|instance|example)\s+"
    r"([A-Za-z_][A-Za-z0-9_'.]*)?",
    re.MULTILINE,
)
IMPORT_RE = re.compile(r"^\s*import\s+(AIEF\w*(?:\.\w+)*)", re.MULTILINE)



def lean_rat(expr: str):
    """Evaluate a Lean/Python numeric literal expression EXACTLY, as written.

    The first version of this function did `Fraction(eval(s))`, which routes the
    literal through a Python float before taking the fraction. That is wrong in
    both directions and the bug was not loud:

      * it turned Lean's `1 / 100` into the exact binary value of the float 0.01,
        so `dt`, `gamma` and `delta` were reported as matching by construction --
        a manufactured pass;
      * it compared that against an exactly-computed `cap`, producing a spurious
        MISMATCH from mixing float and rational arithmetic.

    Both sides are now evaluated by AST with Fraction leaves, so `0.01` means the
    decimal 1/100 exactly. That answers the question that matters -- do the two
    sources write the same number -- and leaves float64 representability to the
    separate `domain` note, where it belongs.
    """
    import ast
    from fractions import Fraction

    def ev(node):
        if isinstance(node, ast.Expression):
            return ev(node.body)
        if isinstance(node, ast.Constant):
            v = node.value
            if isinstance(v, bool) or not isinstance(v, (int, float)):
                raise ValueError(f"non-numeric literal {v!r}")
            return Fraction(repr(v)) if isinstance(v, float) else Fraction(v)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -ev(node.operand)
        if isinstance(node, ast.BinOp):
            a, b = ev(node.left), ev(node.right)
            if isinstance(node.op, ast.Add):
                return a + b
            if isinstance(node.op, ast.Sub):
                return a - b
            if isinstance(node.op, ast.Mult):
                return a * b
            if isinstance(node.op, ast.Div):
                return a / b
            if isinstance(node.op, ast.Pow):
                if b.denominator != 1:
                    raise ValueError("non-integer exponent")
                return a ** int(b)
        raise ValueError(f"unsupported node {type(node).__name__}")

    s = expr.strip()
    if not s:
        raise ValueError("empty")
    # Lean's `^` is exponentiation and binds TIGHTER than `/`. Python's `^` is
    # XOR and binds LOOSER, so `1 / 10 ^ 12` would parse as `(1/10) ^ 12`.
    # Translating at text level gives Python's `**`, whose precedence matches
    # Lean's, so the expression is read the way Lean reads it.
    s = s.replace("^", "**")
    return ev(ast.parse(s, mode="eval"))


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=REPO, capture_output=True,
                          text=True, check=True).stdout


def tree(ref: str) -> list[str]:
    out = git("ls-tree", "-r", "--name-only", ref)
    return [p for p in out.splitlines() if p]


def show(ref: str, path: str) -> str:
    try:
        return git("show", f"{ref}:{path}")
    except subprocess.CalledProcessError:
        return ""


def lean_files(ref: str) -> list[str]:
    """Lean files that belong to a Lake project (under lean/<pkg>/).

    Files elsewhere -- notably the recovery originals and axiom-check logs under
    "AI Agent Audits/" -- are evidence artifacts, not project source, and are
    reported separately rather than failing import or orphan checks.
    """
    return [p for p in tree(ref) if p.endswith(".lean")
            and "/.lake/" not in p and p.startswith("lean/")]


def unpackaged_lean(ref: str) -> list[str]:
    return [p for p in tree(ref) if p.endswith(".lean")
            and "/.lake/" not in p and not p.startswith("lean/")]


def package_of(path: str) -> str | None:
    parts = path.split("/")
    return parts[1] if len(parts) > 2 and parts[0] == "lean" else None


def module_map(ref: str) -> dict[str, str]:
    """Module name -> path, resolved PER PACKAGE.

    Each lean/<pkg>/ is its own Lake project, so `import AIEFGateCore.GateMap`
    means lean/AIEFGateCore/AIEFGateCore/GateMap.lean -- not
    lean.AIEFGateCore.AIEFGateCore.GateMap. Resolving from the repo root was a
    bug in the first version of this tool and produced 114 false "broken
    imports" against a tree that is in fact completely self-consistent.
    """
    out = {}
    for p in lean_files(ref):
        pkg = package_of(p)
        if pkg is None:
            continue
        rel = p[len(f"lean/{pkg}/"):]
        out[rel[:-5].replace("/", ".")] = p
    return out


def declarations(text: str) -> list[tuple[str, str]]:
    return [(m.group(1), m.group(2) or "anonymous")
            for m in DECL_RE.finditer(text)]


def load_claims() -> list[dict]:
    with REGISTRY.open(encoding="utf-8", newline="") as fh:
        return [r for r in csv.DictReader(fh) if r["claim_id"].startswith("LEAN-")]


def artifacts_of(claim: dict) -> list[str]:
    return [a.strip() for a in (claim.get("supporting_artifacts") or "").split(";")
            if a.strip()]


# ---------------------------------------------------------------- checks ----

def check_a_artifacts(ref: str, claims: list[dict]) -> list[dict]:
    present = set(tree(ref))
    out = []
    for c in claims:
        arts = artifacts_of(c)
        missing = [a for a in arts if a not in present]
        if missing:
            out.append({
                "check": "A. artifact existence",
                "claim": c["claim_id"],
                "detail": f"{len(missing)} of {len(arts)} cited artifacts absent at {ref}",
                "paths": missing,
            })
    return out


def check_b_citation_completeness(ref: str, claims: list[dict]) -> list[dict]:
    """Files whose statements look like the claim's own conclusion, uncited.

    Heuristic, deliberately narrow: for each claim we take the formal forms it
    asserts (things like 'n(n-3)/2', 'dim ker', 'C(n,2)') and look for a Lean
    file at this ref that proves a theorem of that shape but is not cited.
    Reported as a candidate, never as a defect, because it needs a human to
    confirm the file proves what the claim says.
    """
    present = set(tree(ref))
    out = []
    for c in claims:
        arts = set(artifacts_of(c))
        stmt = c.get("statement") or ""
        forms = [f for f in ("n(n-3)/2", "C(n,2)", "dim ker", "finrank")
                 if f in stmt]
        if not forms:
            continue
        cands = []
        # sorted(): iterating a set of strings is subject to per-process hash
        # randomisation, so the report ORDER changed between runs while the
        # findings did not. A report meant to be diffed must be byte-stable.
        for p in sorted(present):
            if not p.endswith(".lean") or p in arts or "/.lake/" in p:
                continue
            body = show(ref, p)
            if not body:
                continue
            named = re.sub(r"[\s\-]", "", body)
            hits = [f for f in forms if re.sub(r"[\s\-]", "", f) in named]
            if hits and re.search(r"theorem\s+\w*(ker|rank|dim)\w*", body):
                cands.append({"path": p, "matches": hits})
        if cands:
            out.append({"check": "B. citation completeness", "claim": c["claim_id"],
                        "detail": f"claim asserts {forms}; {len(cands)} uncited Lean file(s) mention them",
                        "candidates": cands})
    return out


def check_c_markers(ref: str) -> list[dict]:
    out = []
    for p in lean_files(ref):
        body = show(ref, p)
        hits = []
        for m in MARKER_RE.finditer(body):
            line = body.count("\n", 0, m.start()) + 1
            hits.append({"line": line, "text": m.group(0).strip()})
        if hits:
            out.append({"check": "C. marker scan", "path": p, "hits": hits})
    return out


def check_d_imports(ref: str) -> list[dict]:
    """Unresolved imports, resolved per package. Mathlib imports are ignored."""
    modules = module_map(ref)
    out = []
    for p in lean_files(ref):
        body = show(ref, p)
        for m in IMPORT_RE.finditer(body):
            mod = m.group(1)
            if mod.startswith("Mathlib"):
                continue
            if mod not in modules:
                line = body.count("\n", 0, m.start()) + 1
                out.append({"check": "D. import resolution", "path": p,
                            "line": line, "import": mod,
                            "detail": "no .lean file for this module in its package"})
    return out


def check_e_orphans(ref: str) -> list[dict]:
    """Project files not reachable from their package's root module."""
    modules = module_map(ref)
    by_pkg: dict[str, dict[str, str]] = {}
    for mod, path in modules.items():
        pkg = package_of(path)
        by_pkg.setdefault(pkg, {})[mod] = path

    out = []
    for pkg, mods in by_pkg.items():
        root = pkg
        reachable, queue = set(), [root]
        while queue:
            m = queue.pop()
            if m in reachable or m not in mods:
                continue
            reachable.add(m)
            for im in IMPORT_RE.finditer(show(ref, mods[m])):
                queue.append(im.group(1))
        for m, path in sorted(mods.items()):
            if m not in reachable:
                out.append({"check": "E. orphans", "path": path,
                            "detail": f"not reachable from root module `{root}`"})
    return out


def check_f_package_coverage(ref: str, claims: list[dict]) -> list[dict]:
    present = tree(ref)
    pkgs = sorted({p.split("/")[1] for p in present
                   if p.startswith("lean/") and p.count("/") > 1})
    bulk = " ".join(" ".join(str(v) for v in c.values()) for c in claims)
    out = []
    for pkg in pkgs:
        n = sum(1 for p in present if p.startswith(f"lean/{pkg}/") and p.endswith(".lean"))
        cited = pkg in bulk
        if not cited:
            out.append({"check": "F. package coverage", "package": pkg,
                        "lean_files": n,
                        "detail": f"{n} Lean files, cited by 0 LEAN-* claims"})
    return out


# --------------------------------------------------- layer 3: the bridge ----

def check_g_engine_bridge(ref: str) -> dict:
    """Do the Lean engine-shaped definitions use the engine's real constants?

    This is the object-to-object question. We can check constants exactly. We
    cannot check that a Lean `def` mirrors a Python function's body -- that is
    layer 2 and is emitted for review instead.
    """
    engine = show(ref, "aief_experiment_engine_v1.py")
    py = dict(re.findall(r"^FROZEN_(\w+)\s*=\s*([^\n#]+)", engine, re.MULTILINE))
    py = {k: v.strip() for k, v in py.items()}

    lean_hits = {}
    for p in lean_files(ref):
        body = show(ref, p)
        for m in re.finditer(r"_ = (\d+\.\d+|\d+)\b", body):
            pass
        for key in ("0.04", "0.015", "0.03", "0.05", "1.5"):
            if key in body:
                lean_hits.setdefault(p, []).append(key)

    witness = ""
    for p in lean_files(ref):
        if p.endswith("EngineWitness.lean"):
            witness = show(ref, p)
            break
    pE = re.search(r"def\s+pE\s*:?[^:]*:?=\s*(.+)$", witness, re.MULTILINE)

    # Evaluate pE's exact rationals and compare to the Python floats.
    param_check = None
    if pE:
        from fractions import Fraction
        expr = pE.group(1).strip()
        # NOTE: Lean writes ⟨...⟩ (U+27E8/U+27E9), NOT <...>. Stripping only
        # "<>" silently dropped the first and last parameter, and the check
        # still reported "EXACT MATCH" -- a fail-open. Both are stripped now
        # and completeness is required below.
        expr = expr.strip().strip("⟨⟩").strip().strip("<>").strip()
        parts = [x.strip() for x in expr.split(",")]
        names = ["dt", "gamma", "cap", "epsilon", "a", "q", "delta"]
        lean_vals = {}
        for name, part in zip(names, parts):
            try:
                lean_vals[name] = lean_rat(part)
            except (ValueError, ZeroDivisionError, SyntaxError):
                pass
        py_map = {"dt": "DT", "gamma": "GAMMA", "epsilon": "ZERO_TOL",
                  "a": "A", "q": "Q", "delta": "DELTA"}
        agree, disagree = {}, []
        for name, pykey in py_map.items():
            if name not in lean_vals or pykey is None or pykey not in py:
                continue
            try:
                pv = lean_rat(py[pykey])
            except (ValueError, ZeroDivisionError, SyntaxError):
                continue
            ok = lean_vals[name] == pv
            agree[name] = {"lean": str(lean_vals[name]), "python": str(pv), "match": ok}
            if not ok:
                disagree.append(name)
        # capacity is derived, not a literal
        if "cap" in lean_vals and "A" in py and "Q" in py and "DELTA" in py:
            try:
                derived = (lean_rat(py["A"]) - lean_rat(py["DELTA"])) / lean_rat(py["Q"])
                ok = lean_vals["cap"] == derived
                agree["cap"] = {"lean": str(lean_vals["cap"]),
                                "python_derived": str(derived), "match": ok}
                if not ok:
                    disagree.append("cap")
            except ZeroDivisionError:
                pass
        # FAIL CLOSED: a comparison that silently skipped parameters is not a
        # comparison. Every parameter of pE must be accounted for, or the verdict
        # says so rather than reporting agreement on a subset.
        expected = [n for n in names]
        missing = [n for n in expected if n not in agree]
        if disagree:
            verdict = f"MISMATCH on {disagree}"
        elif missing:
            verdict = f"INCOMPLETE - could not evaluate {missing}; no match claimed"
        else:
            verdict = "EXACT MATCH as rationals (all 7 parameters)"
        param_check = {"agree": agree, "disagree": disagree,
                       "missing": missing, "verdict": verdict,
                       "fail_closed": bool(disagree or missing)}

    return {
        "check": "G. engine bridge",
        "python_frozen_constants": py,
        "lean_vs_python_parameters": param_check,
        "lean_files_quoting_engine_constants": lean_hits,
        "lean_engine_params_def": pE.group(1).strip() if pE else None,
        "note": ("Constants can be compared mechanically. Whether a Lean `def` "
                 "reproduces a Python function's BODY is layer 2 and is emitted "
                 "to the review sheet, not judged here."),
    }


# --------------------------------------------------------------- report ----

def review_sheet(ref: str, claims: list[dict]) -> str:
    """Layer 2 queue: the judgments a text checker must not make."""
    lines = [f"# Lean claim review sheet — `{ref}`", "",
             "Layer 2 is the judgment layer. For each claim below, answer:", "",
             "1. Is the Lean theorem's **conclusion** the claim's conclusion?",
             "2. Are its **hypotheses** stronger than the claim admits?",
             "3. Is its **scope note** narrower than the claim's scope?", ""]
    present = set(tree(ref))
    for c in claims:
        lines += [f"## `{c['claim_id']}`", "",
                  f"**Claim states:** {(c.get('statement') or '').strip()}", "",
                  f"**Scope/caveat:** {(c.get('scope_boundary_and_caveat') or '(none)').strip()}", "",
                  "**Cited artifacts and their declarations:**", ""]
        for a in artifacts_of(c):
            if a not in present:
                lines.append(f"- `{a}` — **ABSENT at this ref**")
                continue
            decls = declarations(show(ref, a))
            names = ", ".join(f"`{n}`" for _, n in decls[:14])
            lines.append(f"- `{a}` — {len(decls)} declarations: {names}")
        lines.append("")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", default="origin/main")
    ap.add_argument("--all-refs", action="store_true")
    ap.add_argument("--review-sheet", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    refs = [args.ref]
    if args.all_refs:
        base = git("rev-parse", "--abbrev-ref", "--symbolic-full-name", "@{u}").strip()
        refs = list(dict.fromkeys([base, "origin/main"]))

    claims = load_claims()
    report = {}
    for ref in refs:
        files = lean_files(ref)
        report[ref] = {
            "lean_files": len(files),
            "findings": {
                "A": check_a_artifacts(ref, claims),
                "B": check_b_citation_completeness(ref, claims),
                "C": check_c_markers(ref),
                "D": check_d_imports(ref),
                "E": check_e_orphans(ref),
                "F": check_f_package_coverage(ref, claims),
            },
            "bridge": check_g_engine_bridge(ref),
            "unpackaged_lean": sorted(unpackaged_lean(ref)),
        }

    if args.json:
        print(json.dumps(report, indent=2))
        return 0

    for ref, r in report.items():
        print(f"\n=== {ref}: {r['lean_files']} Lean files, {len(claims)} LEAN-* claims ===")
        f = r["findings"]
        print(f"  A artifact existence   : {len(f['A'])} claim(s) with absent cited files")
        for x in f["A"]:
            print(f"      {x['claim']}: {x['detail']}")
            for p in x["paths"]:
                print(f"        missing: {p}")
        print(f"  B citation completeness: {len(f['B'])} claim(s) with uncited candidate proofs")
        for x in f["B"]:
            print(f"      {x['claim']}: {x['detail']}")
            for cnd in x["candidates"]:
                print(f"        candidate: {cnd['path']}  {cnd['matches']}")
        print(f"  C marker scan          : {len(f['C'])} file(s) with sorry/admit/axiom/native_decide")
        for x in f["C"]:
            print(f"      {x['path']}: {[h['text'] for h in x['hits']]}")
        print(f"  D import resolution    : {len(f['D'])} broken import(s)")
        for x in f["D"]:
            print(f"      {x['path']}:{x['line']} imports {x['import']}  <- no such file")
        print(f"  E orphans              : {len(f['E'])} unreachable file(s)")
        print(f"  F package coverage     : {len(f['F'])} package(s) cited by no claim")
        for x in f["F"]:
            print(f"      {x['package']}: {x['detail']}")
        up = r["unpackaged_lean"]
        print(f"  H unpackaged .lean    : {len(up)} file(s) outside any Lake project")
        for p in up[:6]:
            print(f"      {p}")
        if len(up) > 6:
            print(f"      ... and {len(up)-6} more")
        b = r["bridge"]
        print(f"  G engine bridge        : Lean pE = {b['lean_engine_params_def']}")
        pc = b.get("lean_vs_python_parameters")
        if pc:
            print(f"      exact-rational comparison vs aief_experiment_engine_v1.py:")
            for k, v in pc["agree"].items():
                print(f"        {k:8s} lean={v['lean']:<12s} python={v.get('python', v.get('python_derived')):<12s} {'ok' if v['match'] else 'MISMATCH'}")
            print(f"        -> {pc['verdict']}")
        print(f"      files quoting engine constants: {len(b['lean_files_quoting_engine_constants'])}")

    if args.review_sheet:
        out = HERE / "REVIEW_SHEET.md"
        out.write_text(review_sheet(refs[-1], claims), encoding="utf-8")
        print(f"\nwrote {out}  (layer 2: judgments this tool does not make)")

    return 0


if __name__ == "__main__":
    sys.exit(main())
