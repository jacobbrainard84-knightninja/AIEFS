#!/usr/bin/env python3
"""
aic02_lean_audit.py -- AIC02's independent, read-only Lean-source auditor.

WHAT THIS PROVES (everything below is computed from bytes, no Lean needed):
  C1 package/toolchain/mathlib pins vs each package's own check script
  C2 SHA256SUMS verification (every listed file matches)
  C3 SUMS coverage: no unlisted .lean / .sh file (orphan angle)
  C4 forbidden markers (sorry/admit/native_decide/axiom/unsafe/extern...) ported from check_lean.sh
     step 6, comment- and string-stripped, so comments are not false positives
  C5 root-import reachability: every `import PKG.X` resolves, orphan modules reported

WHAT THIS DOES **NOT** PROVE:
  * It does not compile Lean. It does not check a single proof term.
  * "no forbidden markers" is NOT "the proof is correct".
  For a real proof check, the required independent evidence is a green GitHub Actions
  `lean (PKG)` job at the exact sha (see aic02_ci_receipt.py).

Usage:
  python3 aic02_lean_audit.py <repo_root> [--sha <sha>] [--json out.json]
  e.g. python3 aic02_lean_audit.py . --sha origin/main
Read-only: extracts the tree with `git archive` to a temp dir; never writes in the repo.
"""
import argparse, json, pathlib, re, subprocess, sys, tempfile, hashlib

PKGS = ["AIEFProofs", "AIEFProofsKn", "AIEFFreezeCore", "AIEFGateCore"]
SUMS = {
    "AIEFProofs": "AIEF_LEAN_SOURCE_SHA256SUMS.txt",
    "AIEFProofsKn": "AIEF_LEAN_KN_SOURCE_SHA256SUMS.txt",
    "AIEFFreezeCore": "AIEF_LEAN_FREEZE_SOURCE_SHA256SUMS.txt",
    "AIEFGateCore": "AIEF_LEAN_GATE_SOURCE_SHA256SUMS.txt",
}
# ported verbatim from check_lean.sh step 6
MARKER = re.compile(
    r"\b(sorry|admit|sorryAx|native_decide|unsafe|implemented_by|extern)\b"
    r"|^\s*(?:private\s+|protected\s+)?axiom\b"
    r"|\bdecide\s*\+\s*native|\bofReduceBool\b|\bLean\.trustCompiler\b", re.M)


def strip_comments(src):
    """Remove nested /- -/, -- comments and string literals (matches check_lean.sh)."""
    out, i, depth, n = [], 0, 0, len(src)
    while i < n:
        if src.startswith("/-", i): depth += 1; i += 2; continue
        if depth and src.startswith("-/", i): depth -= 1; i += 2; continue
        if depth: out.append("\n" if src[i] == "\n" else " "); i += 1; continue
        if src.startswith("--", i):
            j = src.find("\n", i); i = n if j < 0 else j; continue
        if src[i] == '"':
            j = i + 1
            while j < n and src[j] != '"': j += 2 if src[j] == "\\" else 1
            out.append('""'); i = j + 1; continue
        out.append(src[i]); i += 1
    return "".join(out)


def sh(cmd, cwd=None):
    p = subprocess.run(cmd, shell=True, cwd=cwd, capture_output=True, text=True)
    return p.returncode, p.stdout, p.stderr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", nargs="?", default=".")
    ap.add_argument("--sha", default="HEAD", help="ref/sha to audit (default HEAD)")
    ap.add_argument("--json", default=None)
    a = ap.parse_args()

    repo = str(pathlib.Path(a.repo).resolve())
    tmp = tempfile.mkdtemp(prefix="aic02_lean_")
    rc, _, err = sh(f"git archive {a.sha} lean | tar -x -C {tmp}", cwd=repo)
    if rc != 0:
        print(f"FATAL: cannot extract `lean/` at {a.sha}: {err.strip()[:300]}")
        return 2
    head = sh(f"git rev-parse {a.sha}", cwd=repo)[1].strip()
    report = {"sha": head, "ref": a.sha, "packages": {}, "result": "PASS"}

    for pkg in PKGS:
        d = pathlib.Path(tmp, "lean", pkg)
        r = {"present": d.is_dir()}
        if not d.is_dir():
            r["result"] = "ABSENT"
            report["packages"][pkg] = r
            report["result"] = "FAIL"
            continue

        # C1 pins
        tc = (d / "lean-toolchain").read_text().strip() if (d / "lean-toolchain").exists() else None
        mlib = None
        if (d / "lake-manifest.json").exists():
            man = json.load(open(d / "lake-manifest.json"))
            mlib = next((p["rev"] for p in man["packages"] if p["name"] == "mathlib"), None)
        script_tc = script_mlib = None
        for s in d.glob("*.sh"):
            txt = s.read_text()
            m = re.search(r'EXPECTED_TOOLCHAIN="([^"]*)"', txt)
            n = re.search(r'EXPECTED_MATHLIB_REV="([^"]*)"', txt)
            if m: script_tc = m.group(1)
            if n: script_mlib = n.group(1)
        r.update(toolchain=tc, mathlib_rev=mlib,
                 script_toolchain=script_tc, script_mathlib_rev=script_mlib,
                 pin_ok=(tc == script_tc and mlib == script_mlib and tc is not None))

        # C2 / C3 sums
        sums_name = SUMS[pkg]
        sums_path = d / sums_name
        if sums_path.exists():
            rc, out, _ = sh(f"sha256sum -c --strict {sums_name}", cwd=str(d))
            r["sums_verify_ok"] = (rc == 0)
            r["sums_failed_lines"] = [l for l in out.splitlines() if not l.endswith(": OK")][:20]
            listed = {l.split()[-1].lstrip("*") for l in
                      sums_path.read_text().splitlines() if l.strip()}
            on_disk = set()
            for f in d.rglob("*"):
                if f.is_file() and f.suffix in (".lean", ".sh"):
                    on_disk.add(str(f.relative_to(d)))
            r["sums_entries"] = len(listed)
            r["unlisted_files"] = sorted(on_disk - listed)[:20]
            r["sums_coverage_ok"] = not r["unlisted_files"]
        else:
            r["sums_verify_ok"] = False
            r["sums_coverage_ok"] = False
            r["sums_missing"] = sums_name

        # C4 markers
        hits, lazy = [], []
        lean_files = sorted(d.rglob("*.lean"))
        for f in lean_files:
            raw = f.read_text()
            s = strip_comments(raw)
            for m in MARKER.finditer(s):
                ln = s.count("\n", 0, m.start()) + 1
                hits.append(f"{f.relative_to(d)}:{ln}: {raw.splitlines()[ln-1].strip()[:90]}")
            # informational: bare `decide` is allowed, `native_decide` is not
            lazy.append((str(f.relative_to(d)), len(re.findall(r"\bdecide\b", raw))))
        r["lean_files"] = len(lean_files)
        r["forbidden_marker_hits"] = hits[:20]
        r["markers_ok"] = not hits
        r["decide_tactic_uses"] = sum(c for _, c in lazy)  # informational only

        # C5 root import reachability
        roots = sorted(d.glob("*.lean"))
        reached, missing = set(), []
        stack = [p.stem for p in roots]
        seen = set()
        while stack:
            mod = stack.pop()
            if mod in seen: continue
            seen.add(mod)
            f = d / (mod.replace(".", "/") + ".lean")
            if not f.exists():
                missing.append(mod); continue
            reached.add(mod)
            for imp in re.findall(r"^\s*(?:public\s+)?import\s+(" + pkg + r"(?:\.\w+)+)\s*$",
                                  f.read_text(), re.M):
                stack.append(imp)
        # module name = repo-relative path of the .lean file with / -> . (and no suffix).
        # NB: do NOT re-prefix with pkg -- the package dir is already part of the path.
        all_mods = {".".join(f.relative_to(d).with_suffix("").parts)
                    for f in d.rglob("*.lean")}
        r["root_modules_missing"] = missing
        r["orphan_modules"] = sorted(all_mods - reached)
        r["imports_ok"] = not missing

        r["result"] = "PASS" if all([r.get("pin_ok"), r.get("sums_verify_ok"),
                                     r.get("sums_coverage_ok"), r.get("markers_ok"),
                                     r.get("imports_ok")]) else "FAIL"
        if r["result"] == "FAIL": report["result"] = "FAIL"
        report["packages"][pkg] = r

    report["note"] = ("Source-level only. NOT a proof check: no Lean compiled, no proof term "
                      "inspected. A proof pass needs a green `lean (<pkg>)` CI job at this sha.")
    print(json.dumps(report, indent=2))
    if a.json:
        pathlib.Path(a.json).write_text(json.dumps(report, indent=2))
    return 0 if report["result"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
