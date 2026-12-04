# Draft A1/A3 acceptance matrix — UNVERIFIED

Base is `c210c69d1fce6cde5f7791120ced4f78cc5d5215` unless otherwise stated. Lead disposition is intentionally blank for the Lead. References below are relative to `audit_inbox/Arena_Researcher_06020041/` unless marked "this wave". Abbreviations: `232825` = `2026-11-29_232825_AIEFS_A1Mutation`; `D23+` = `2026-12-01_132507_AIEFS_Direction23Plus`; `M05` = `2026-11-30_001110_AIEFS_M05Semantic`; `M06` = `2026-11-30_005011_AIEFS_M06Semantic`. Prior Lead status is reported from DIRECTION-24; the blank last column is not an independent disposition for this wave. M01–M04/M11 refer to known A3 cases; edit predeclaration `4653d4a` covered later A1 tests, not blind probes.

| ID | Kind | Authoritative file / theorem | Base | Expected | Selection timing | Arena status | Lead disposition |
|---|---|---|---|---|---|---|---|
| M01 | A3 interface pin | D23+/A3/pin_mutants/M01_row_only.lean; A3StatementPins.pin_edge | c210c69 | kill | known earlier | author-run; Lead confirmed | |
| M02 | A3 fixture change | D23+/A3/mutants/M02_overcap.lean | c210c69 | negation needed to count | known earlier | failed positive only; not counted | |
| M03 | A3 fixture change | D23+/A3/mutants/M03_zero_drive.lean | c210c69 | gate-on negation needed to count | known earlier | failed positive only; not counted | |
| M04 | A3 changed target | D23+/A3/mutants/M04_stretch_two.lean | c210c69 | diagnostic | cutoff 2 post-hoc | never counted | |
| M05 | A1 value witness | M05/supporting/A1M05ActualWitness.lean | c210c69 | kill | known fixture/value; not blind | Lead-confirmed; **fixture-level kill, reachability UNVERIFIED** | |
| M06 | A1 value witness | M06/supporting/A1M06ActualWitness.lean | c210c69 | kill | known fixture/value; not blind | Lead-confirmed; **fixture-level kill, reachability UNVERIFIED** | |
| M07 | A1 range statement pin | 232825/supporting/A1RangeStatementPin.lean | c210c69 | kill | edit predeclared | Lead-confirmed pin; **fixture-level kill, reachability UNVERIFIED** for concrete crossing case | |
| M07-cross | A1 value, same ID not extra kill | D23+/M07/supporting/A1M07ActualWitness.lean | c210c69 | crossing witness | known local value | author-run, not Lead-rebuilt; **fixture-level kill, reachability UNVERIFIED** | |
| M08 | A1 complex-coherence value | D23+/M08/supporting/A1M08ActualWitness.lean | c210c69 | kill | known local value | Lead-confirmed; **fixture-level kill, reachability UNVERIFIED** | |
| M09 | restricted R survivor | 232825/supporting/A1M09ReportedSurvivor.lean | c210c69 | survivor, zero-C R probe | known earlier | Lead-confirmed only for that probe | |
| M10 | A1 affine feedback subfamily | 232825/supporting/A1M10FeedbackWitness.lean | c210c69 | kill, row-constant family | family specified, not general | Lead-confirmed affine; **fixture-level kill, reachability UNVERIFIED** | |
| M10-targeted | historical mismatch | 232825/diffs/targeted_M10.diff.txt | n/a | not evidence | n/a | UNEXPLAINED; not used | |
| M11 | A3 interface pin, one ID | D23+/A3/pin_mutants/M11_product.lean and M11_headline.lean | c210c69 | kill once | known earlier | Lead-confirmed two variants | |
| M12 | A1 value witness | D23+/M12/supporting/A1M12ActualWitness.lean | c210c69 | kill | known fixture/value; not blind | Lead-confirmed; **fixture-level kill, reachability UNVERIFIED** | |
| S01 | restricted survivor | 232825/supporting/A1SurvivorPins.lean | c210c69 | survive with oldest=current | restriction known | Lead-confirmed | |
| S02 | symmetry survivor | 232825/supporting/A1TransposePin.lean | c210c69 | survive, symmetric post-update weights | restriction known | Lead-confirmed | |
| engineInit | initialization | this wave/supporting/A1EngineInit.lean | c210c69 | shape theorem | signatures drafted before proofs, no new numeric probe | author-built; Lead review pending | |
| init queue | all-time queue from init | this wave/supporting/A1EngineInit.lean | c210c69 | queue trace and index | structural, no new probe | author-built; Lead review pending | |
| M05/M06 reach | partial reachability attempt | this wave/supporting/A1Reachability_M05_M06.lean | c210c69 | reach or honest gap | old fixture/config | impossible at k=0,1; k≥2 UNVERIFIED; Lead review pending | |
| phase wrap | one-step wrap equivalence | A1WrapInvariance per DIRECTION-24 | c210c69 | one-step proof | existing | authoritative deposit path not established in this wave; UNVERIFIED here | |
| all-time wrap | evolve equivalence | none | c210c69 | optional | n/a | UNVERIFIED | |
| phase pin | range | 232825/supporting/A1RangeStatementPin.lean | c210c69 | range | predeclared edit | Lead-confirmed | |
| history pin | shift and queue | this wave/supporting/A1EngineInit.lean | c210c69 | general shift and init-orbit queue | structural | author-built; mutant testing pending | |
| coherence pin | actual coherence input | 232825/supporting/A1InputQueue.lean | c210c69 | general identity | existing | separate general mutation consumer review pending | |
| reported R pin | one-step reported bound/form | A1ComposedStep.all_reported_bounds | c210c69 | general consumer pin | n/a | UNVERIFIED; separate pin not yet written | |
| drive pin | drive formula | A1ComposedStep.driveNext | c210c69 | general consumer pin | n/a | UNVERIFIED; separate pin not yet written | |
| gate pin | general gate identity | A1ComposedStep.weightsNext, main MatrixForm.stepM | c210c69 | general consumer pin | n/a | UNVERIFIED; separate pin not yet written | |
| weights pin | weights_step | 232825/supporting/A1ComposedStep.lean | c210c69 | general identity | existing | public independent consumer / mutant test pending | |
| M09 nonzero-C | new probe | none | c210c69 | predeclare first | not yet selected | UNRUN; prediction-only owner commit required before results | |
