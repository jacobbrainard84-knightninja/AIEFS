#!/usr/bin/env python3
"""Generate a disposable definitions-only producer from deposited A1ComposedStep.
Each mutant is exactly one text replacement. Never writes to the locked engine.
"""
from pathlib import Path
import argparse, difflib
P=argparse.ArgumentParser();P.add_argument('kind',choices=['BASE','M05','M06','M07','M08','M09','M10','M12','S01','S02']);P.add_argument('source');P.add_argument('target');P.add_argument('diff');args=P.parse_args()
s=Path(args.source).read_text(); pos=s.index('\ntheorem weights_step'); base=s[:pos]+'\nend\nend AIEFGate.A1ComposedStep\n'
mut={
 'S01':('weightsNext c s i j *','(if i = j then weightsNext c s i j + 1 else weightsNext c s i j) *'),
 'S02':('weightsNext c s i j *','weightsNext c s j i *'),
 'M05':('weightsNext c s i j *','s.weights i j *'),
 'M06':('sourceDrive (1 / 25) (3 / 100) (coherenceNext c s)','sourceDrive (1 / 25) (3 / 100) s.coherence'),
 'M07':('wrapPhase (phaseLift c s i)','phaseLift c s i'),
 'M08':('s.history ⟨0, Nat.zero_lt_succ d⟩','s.history ⟨d, Nat.lt_succ_self d⟩'),
 'M09':('c.omega c.tau 1','(fun _ => 0) c.tau 1'),
 # A concrete row-constant family of arbitrary feedbacks F(i,j)=omega(i).
 # This reuses an arbitrary input function, avoiding changes to Config's type.
 'M10':('sourceDrive (1 / 25) (3 / 100) (coherenceNext c s)','(fun i _ => (1 / 25 + 3 / 100) * c.omega i - 3 / 100)'),
 'M12':('sourceDrive (1 / 25) (3 / 100) (coherenceNext c s)','(fun i j => (1 / 25) * reported (coherenceNext c s) i j - 3 / 100)'),
}
if args.kind == 'BASE': new=base
else:
 old,newtext=mut[args.kind]; assert base.count(old)==1,(args.kind,base.count(old)); new=base.replace(old,newtext)
Path(args.target).write_text(new)
Path(args.diff).write_text(''.join(difflib.unified_diff(base.splitlines(True),new.splitlines(True),fromfile='A1ComposedStep_defs_baseline',tofile=args.kind)))
