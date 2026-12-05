#!/usr/bin/env python3
"""
aic02_ci_receipt.py -- AIC02's proof-run receipt reader.

WHY THIS EXISTS
  AIC02's sandbox CANNOT compile Lean (no toolchain, and the release-asset hosts are
  blocked -- see CAPABILITY_AND_LIMITS). The project's own chosen mechanism for a real
  proof check is GitHub Actions: `.github/workflows/lean.yml` builds four Lake projects
  (AIEFProofs, AIEFProofsKn, AIEFFreezeCore, AIEFGateCore) on ubuntu-latest, runs each
  check_*.sh, and runs an axiom audit allow-listing only propext, Classical.choice,
  Quot.sound. That runs on GitHub's runners, not in this sandbox.
  So the honest proof verdict available to AIC02 is: "green `lean (<pkg>)` job at sha X".

WHAT THIS GIVES (job- and step-level, from the GitHub API)
  * the "Lean proof check" run(s) at a given sha, conclusion
  * per-project job conclusion and per-step conclusions
    (so we can see the BUILD step and the AXIOM step individually, and the GateCore mutation step)
  * `head_sha` of the run, to prove the run matches the sha being audited

WHAT THIS DOES **NOT** GIVE
  * the log text. Downloading the `lean-check-logs-*` artifact blobs is blocked from this
    sandbox (blob host EOF). A green job is a strong signal, not the same as AIC02 having
    read the axiom output itself. When a log is needed, ask the owner to attach it, or read
    the artifact in the GitHub UI / via a GitHub connector.

Exit: 0 green at sha, 1 not green / no run, 2 error.
"""
import json, subprocess, sys, argparse

REPO_DEFAULT = "jacobbrainard84-knightninja/AIEFS"


def api(path):
    p = subprocess.run(["gh", "api", path], capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"gh api {path} failed: {p.stderr.strip()[:300]}")
    return json.loads(p.stdout)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sha", required=True, help="full or short commit sha to check")
    ap.add_argument("--repo", default=REPO_DEFAULT)
    ap.add_argument("--json", default=None)
    a = ap.parse_args()

    full = subprocess.run(["git", "rev-parse", a.sha], capture_output=True, text=True).stdout.strip()
    if not full:
        full = a.sha
    out = {"sha": full, "repo": a.repo, "runs": [], "verdict": "NO_RUN"}

    wfs = api(f"/repos/{a.repo}/actions/workflows")["workflows"]
    lean_wf = next((w for w in wfs if w["path"].endswith("lean.yml")), None)
    if not lean_wf:
        print("ERROR: no lean.yml workflow found"); return 2

    runs = api(f"/repos/{a.repo}/actions/workflows/{lean_wf['id']}/runs?per_page=50")["workflow_runs"]
    runs = [r for r in runs if r["head_sha"] == full]
    if not runs:
        print(f"NO Lean CI run found for sha {full} (short {full[:8]})")
        out["note"] = ("No run at this sha. GitHub only runs lean.yml on pushes touching "
                       "lean/** or on PRs. Absence of a run is NOT evidence of a bad proof; "
                       "it means no proof-check receipt exists yet.")
        print(json.dumps(out, indent=2))
        return 1

    all_green = True
    for run in runs:
        rd = {"run_id": run["id"], "event": run["event"], "conclusion": run["conclusion"],
              "head_branch": run["head_branch"], "created": run["created_at"], "jobs": {}}
        jobs = api(f"/repos/{a.repo}/actions/runs/{run['id']}/jobs?per_page=50")["jobs"]
        for j in jobs:
            if not j["name"].startswith("lean ("):
                continue
            pkg = j["name"][6:-1]
            rd["jobs"][pkg] = {
                "conclusion": j["conclusion"],
                "build_step": next((s["conclusion"] for s in j["steps"]
                                    if "lean-action" in s["name"]), None),
                "check_step": next((s["conclusion"] for s in j["steps"]
                                    if ".sh (toolchain pin" in s["name"]), None),
                "mutation_step": next((s["conclusion"] for s in j["steps"]
                                       if "mutation check" in s["name"]), None),
                "steps": [(s["name"], s["conclusion"]) for s in j["steps"]],
            }
            if j["conclusion"] != "success":
                all_green = False
        if any(v["conclusion"] != "success" for v in rd["jobs"].values()):
            all_green = False
        out["runs"].append(rd)

    n_pkgs = {k for r in out["runs"] for k in r["jobs"]}
    expected = {"AIEFProofs", "AIEFProofsKn", "AIEFFreezeCore", "AIEFGateCore"}
    out["packages_seen"] = sorted(n_pkgs)
    out["packages_missing"] = sorted(expected - n_pkgs)
    out["verdict"] = "GREEN" if (all_green and not out["packages_missing"]) else "NOT_GREEN"
    out["note"] = ("Job/step-level receipt only. Log text not downloaded (blob host blocked "
                   "in AIC02's sandbox). GREEN = GitHub's own Lean build + check_*.sh + axiom "
                   "audit passed at this exact sha.")

    print(json.dumps(out, indent=2))
    if a.json:
        open(a.json, "w").write(json.dumps(out, indent=2))
    return 0 if out["verdict"] == "GREEN" else 1


if __name__ == "__main__":
    sys.exit(main())
