#!/usr/bin/env python3
"""
aic02_scan_decls.py -- AIC02's own declaration scanner for the Lean audit.

Reads a .lean file, strips comments (nested /- -/ and --), and reports every
top-level-ish `theorem` / `lemma` / `def` / `structure` / `abbrev` / `instance`
/ `example` declaration with its 1-based line number, its name, whether it is
`private`, its namespace at that point, and (optionally) its verbatim signature.

Written independently of the worker's tools: no worker output is read here.

Input : file paths, OR  --git REV:PATH  to read a pinned blob.
Output: JSON + a human table.

Usage:
  python3 aic02_scan_decls.py [--json out.json] [--sig N] <file>...
  python3 aic02_scan_decls.py --json x.json --git 2c4a460:lean/AIEFGateCore/AIEFGateCore/PhaseCoherence.lean
"""
import argparse, json, re, subprocess, sys


def strip_comments(src):
    """Remove nested /- -/, -- comments and string literals, preserving newlines
    and character offsets so line numbers stay exact."""
    out, i, depth, n = [], 0, 0, len(src)
    while i < n:
        if src.startswith("/-", i):
            depth += 1; i += 2; continue
        if depth and src.startswith("-/", i):
            depth -= 1; i += 2; continue
        if depth:
            out.append("\n" if src[i] == "\n" else " "); i += 1; continue
        if src.startswith("--", i):
            j = src.find("\n", i); i = n if j < 0 else j; continue
        if src[i] == '"':
            j = i + 1
            while j < n and src[j] != '"':
                j += 2 if src[j] == "\\" else 1
            out.append(" " * (j + 1 - i)); i = j + 1; continue
        out.append(src[i]); i += 1
    return "".join(out)


# A declaration may carry attributes, modifiers, and a `noncomputable` marker.
DECL = re.compile(
    r"^(?P<indent>\s*)"
    r"(?P<attrs>(?:@\[[^\]]*\]\s*)*)"
    r"(?P<mods>(?:(?:private|protected|noncomputable|partial|unsafe|@\[[^\]]*\])\s+)*)"
    r"(?P<kind>theorem|lemma|def|structure|abbrev|instance|example)\b"
    r"(?:\s+(?P<name>[^\s:({\[]+))?",
    re.M)

NS_OPEN = re.compile(r"^\s*namespace\s+(\S+)")
NS_END = re.compile(r"^\s*end\s+(\S+)")


def scan(text):
    src = strip_comments(text)
    raw_lines = text.splitlines()
    stripped_lines = src.splitlines()
    ns, decls = [], []
    # walk line by line so namespace tracking and declaration detection agree
    for lineno, sline in enumerate(stripped_lines, start=1):
        m = NS_OPEN.match(sline)
        if m:
            ns.append(m.group(1)); continue
        m = NS_END.match(sline)
        if m and ns and ns[-1] == m.group(1):
            ns.pop(); continue
        m = DECL.match(sline)
        if not m:
            continue
        mods = (m.group("mods") or "").split()
        decls.append({
            "line": lineno,
            "kind": m.group("kind"),
            "name": (m.group("name") or "").rstrip(),
            "namespace": ".".join(ns),
            "private": "private" in mods,
            "text": raw_lines[lineno - 1].strip() if lineno - 1 < len(raw_lines) else "",
        })
    return decls, src


def get_text(path, rev=None):
    if rev:
        p = subprocess.run(["git", "show", f"{rev}:{path}"],
                           capture_output=True, text=True)
        if p.returncode != 0:
            raise SystemExit(f"git show failed for {rev}:{path}: {p.stderr.strip()}")
        return p.stdout
    return open(path).read()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--git", default=None, help="rev to read blobs from (e.g. 2c4a460)")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()

    out = {}
    for path in a.paths:
        text = get_text(path, a.git)
        decls, _ = scan(text)
        counts = {}
        for d in decls:
            counts[d["kind"]] = counts.get(d["kind"], 0) + 1
        thms = [d for d in decls if d["kind"] in ("theorem", "lemma")]
        out[path] = {
            "counts": counts,
            "theorems_and_lemmas": len(thms),
            "theorem_kind": sum(1 for d in thms if d["kind"] == "theorem"),
            "lemma_kind": sum(1 for d in thms if d["kind"] == "lemma"),
            "private_total": sum(1 for d in decls if d["private"]),
            "private_theorems": sum(1 for d in thms if d["private"]),
            "declarations": decls,
        }

    for path, r in out.items():
        print(f"== {path}")
        print(f"   kinds={r['counts']} thm+lem={r['theorems_and_lemmas']} "
              f"(theorem={r['theorem_kind']} lemma={r['lemma_kind']}) "
              f"private_theorems={r['private_theorems']}")
    if a.json:
        open(a.json, "w").write(json.dumps(out, indent=2))
        print(f"JSON -> {a.json}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
