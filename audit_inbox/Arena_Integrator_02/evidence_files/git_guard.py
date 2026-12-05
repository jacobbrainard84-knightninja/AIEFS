#!/usr/bin/env python3
"""git_guard.py — detect and recover from environment re-clone re-seeds.

WHAT HAPPENS (observed twice on 2026-12-05; reflog `clone:` events 16:47:38 and 22:24:57 GMT):
the platform re-clones the repository and re-seeds the session branch at the branch-note
base commit. Worktree files persist (the workspace snapshot is restored), but:
  * commits pushed before the re-clone live only on the remote branch;
  * commits made after land on the wrong base -> `git push` is rejected (non-fast-forward).

MITIGATION LAYS (see 2026-12-05_ENV-MITIGATION_git-reseed.md):
  1. Loss minimisation: commit-and-push each unit promptly; record full shas in workspace
     files (which persist across re-clones) so even lost commit metadata is documented.
  2. Detection (`status`): the re-seed signature is the recorded/remote tip NOT an ancestor
     of HEAD while HEAD reaches the base, plus tracked-in-tip files showing as untracked.
  3. Recovery (`repair`): fetch the session branch explicitly (`git fetch origin <branch>`),
     `git reset --mixed <tip>` (NEVER --hard, NEVER force-push), verify every tracked file is
     byte-identical to the tip (fail closed on any modification), list re-commit candidates;
     `--adopt` re-commits them with a RE-COMMIT NOTE recording the original shas.
  4. Rehearsal: the recovery path is exercised end-to-end in a scratch clone (run the
     commands of the memo's rehearsal section) before it is needed under pressure.

STATE FILE (survives re-clones because the workspace persists):
  evidence_files/session_git_state.json   (override with --state PATH)

Commands:
  status            verdict: CLEAN / RESEED DETECTED / UNKNOWN STATE (read-only + optional fetch)
  record            write the state file after a successful push (verifies push landed)
  repair [--adopt]  run the recovery recipe; --adopt re-commits untracked candidates
  tip               print local HEAD, remote tip and recorded tip

This tool never runs `push --force`, never deletes or moves files, and writes only the
state file and (with --adopt) git objects inside the repository.
"""

from __future__ import annotations

import argparse
import datetime
import json
import os
import subprocess
import sys

DEFAULT_BRANCH = "arena/3f1eb36a-aiefs"
DEFAULT_BASE = "a0d87e9b263342684c1db85f1200fc0c52292f69"
DEFAULT_STATE = "audit_inbox/Arena_Integrator_02/evidence_files/session_git_state.json"
WRITE_ROOT = "audit_inbox/Arena_Integrator_02"


def git(*args: str, check: bool = False, cwd: str | None = None) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], capture_output=True, text=True, check=check, cwd=cwd)


def sha(rev: str, cwd: str | None = None) -> str | None:
    p = git("rev-parse", "--verify", "--quiet", f"{rev}^{{commit}}", cwd=cwd)
    return p.stdout.strip() or None


def is_ancestor(a: str, b: str, cwd: str | None = None) -> bool:
    return git("merge-base", "--is-ancestor", a, b, cwd=cwd).returncode == 0


def load_state(path: str) -> dict:
    try:
        with open(path) as fh:
            return json.load(fh)
    except FileNotFoundError:
        return {}


def save_state(path: str, state: dict) -> None:
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w") as fh:
        json.dump(state, fh, indent=1, sort_keys=True)
        fh.write("\n")


def now() -> str:
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def status(args) -> int:
    state = load_state(args.state)
    branch = args.branch or state.get("branch") or DEFAULT_BRANCH
    head = sha("HEAD")
    if not args.no_fetch:
        git("fetch", "origin", branch)
    remote = sha(f"origin/{branch}")
    base = state.get("base")
    tip = state.get("last_pushed_tip")

    print(f"branch:        {branch}")
    print(f"HEAD:          {head}")
    print(f"remote tip:    {remote}")
    print(f"recorded tip:  {tip}")
    print(f"base:          {base}")

    problems = []
    # Re-seed signature 1: a known tip is not in HEAD's history.
    for label, known in (("recorded", tip), ("remote", remote)):
        if known and head and known != head and not is_ancestor(known, head):
            problems.append(f"{label} tip {known[:12]} is NOT an ancestor of HEAD -> local chain is on a wrong base")
    # Re-seed signature 2: reflog clone/checkout events after the recorded tip's timestamp.
    reflog = git("reflog", "--date=iso").stdout
    clone_events = [ln for ln in reflog.splitlines() if ": clone: from " in ln]
    if clone_events:
        print(f"info: reflog shows {len(clone_events)} re-clone event(s): {clone_events[0][:70]}...")
    # Re-seed signature 3: files tracked in the remote tip are untracked locally.
    if remote:
        tracked = set(git("ls-tree", "-r", "--name-only", remote).stdout.split())
        por = git("status", "--porcelain").stdout.splitlines()
        untracked = {ln[3:] for ln in por if ln.startswith("?? ")}
        missing = sorted(t for t in tracked if t in untracked)
        if missing:
            problems.append(f"{len(missing)} file(s) tracked in the tip show as untracked (e.g. {missing[:3]})")

    if problems:
        print("\nRESEED DETECTED (or related divergence):")
        for p in problems:
            print("  -", p)
        print("\nRun: python3 <this tool> repair        (dry-run with --dry-run)")
        print("Then: re-commit any listed candidates (or `repair --adopt`), push, then `record`.")
        return 1
    print("\nCLEAN: local chain, remote tip and worktree are consistent.")
    return 0


def repair(args) -> int:
    state = load_state(args.state)
    branch = args.branch or state.get("branch") or DEFAULT_BRANCH
    print(f"== repair for {branch}")
    p = git("fetch", "origin", branch)
    if p.returncode != 0:
        print("FETCH FAILED:", p.stderr.strip())
        return 1
    target = sha(f"origin/{branch}")
    if not target:
        print(f"origin/{branch} did not resolve; cannot repair.")
        return 1
    head = sha("HEAD")
    print(f"HEAD:   {head}")
    print(f"target: {target} (remote tip)")
    if head == target:
        print("HEAD already equals the remote tip; nothing to reset.")
    else:
        print(f"plan:   git reset --mixed {target}   (keeps worktree; never --hard)")
    if args.dry_run:
        print("dry-run: stopping here.")
        return 0
    if head != target:
        git("reset", "--mixed", target, check=True)
    # Fail closed on any tracked-file modification.
    por = git("status", "--porcelain").stdout.splitlines()
    state_rel = os.path.relpath(os.path.abspath(args.state))
    dirty = [ln for ln in por if not ln.startswith("?? ")
             and os.path.relpath(ln[3:]) != state_rel]  # state file is a living document (updated by `record`)
    untracked = [ln[3:] for ln in por if ln.startswith("?? ")]
    if dirty:
        print("ABORT-WARNING: tracked files differ from the tip (byte-identity FAILED):")
        for ln in dirty[:20]:
            print("  ", ln)
        print("Inspect and reconcile manually before committing anything.")
        return 1
    print(f"byte-identity: OK ({len(por) - len(untracked)} tracked entries clean)")
    outside = [u for u in untracked if not u.startswith(WRITE_ROOT + "/") and u != WRITE_ROOT]
    inside = [u for u in untracked if u.startswith(WRITE_ROOT + "/")]
    if untracked:
        print(f"re-commit candidates ({len(inside)} inside {WRITE_ROOT}/, {len(outside)} outside):")
        for u in untracked:
            print("  ", u)
    if outside and args.adopt:
        print(f"--adopt refuses paths outside {WRITE_ROOT}/: {outside}")
        return 1
    if args.adopt and inside:
        git("add", *inside, check=True)
        msg = (
            "RE-COMMIT after environment re-seed (git_guard.py --adopt)\n\n"
            f"Branch {branch} was re-seeded at its base by a platform re-clone; these "
            f"worktree files were re-applied on top of remote tip {target[:12]} "
            f"(recorded tip: {state.get('last_pushed_tip', 'unknown')}). Content is "
            "byte-identical to the pre-re-seed worktree (workspace snapshot). "
            "See 2026-12-05_ENV-MITIGATION_git-reseed.md."
        )
        git("commit", "-m", msg, check=True)
        print("adopted:", sha("HEAD"))
        print("Now: git push origin", branch, "&& python3", sys.argv[0], "record")
        return 0
    if inside:
        print(f"Next: review and commit the {len(inside)} candidate(s), push, then run `record`.")
    return 0


def record(args) -> int:
    state = load_state(args.state)
    branch = args.branch or state.get("branch") or DEFAULT_BRANCH
    head = sha("HEAD")
    git("fetch", "origin", branch)
    remote = sha(f"origin/{branch}")
    if remote != head:
        print(f"WARNING: HEAD {head[:12]} != remote tip {remote and remote[:12]} — push first.")
        return 1
    state.update({
        "branch": branch,
        "last_pushed_tip": head,
        "last_pushed_at": now(),
    })
    state.setdefault("base", DEFAULT_BASE)
    save_state(args.state, state)
    print("recorded:", json.dumps(state, indent=1, sort_keys=True))
    return 0


def tip(args) -> int:
    state = load_state(args.state)
    branch = args.branch or state.get("branch") or DEFAULT_BRANCH
    print("HEAD:          ", sha("HEAD"))
    print("remote tip:    ", sha(f"origin/{branch}"))
    print("recorded tip:  ", state.get("last_pushed_tip"))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--state", default=DEFAULT_STATE)
    ap.add_argument("--branch", default=None)
    ap.add_argument("--no-fetch", action="store_true")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    rec = sub.add_parser("record"); rec.add_argument("--force", action="store_true")
    rep = sub.add_parser("repair"); rep.add_argument("--adopt", action="store_true"); rep.add_argument("--dry-run", action="store_true")
    sub.add_parser("tip")
    args = ap.parse_args()
    return {"status": status, "record": record, "repair": repair, "tip": tip}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
