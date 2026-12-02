# Engine-shaped initialization — intended signatures, no results

Drafted 2026-12-02 02:06 GMT, before writing the proof modules for this wave. Base `c210c69d1fce6cde5f7791120ced4f78cc5d5215`; Lean 4.33.1. This local file is not an owner-uploaded commit and does not establish public predeclaration timing.

Intend to define `engineInit theta0 B0` with constant history, zero coherence, and the supplied theta and weights; define `engineShaped` with those properties plus in-range theta and `Good pE` weights; prove `engineInit_shaped`; prove that the general `queue_is_history_trace` and `queue_index` conclusions apply to `evolve` from `engineInit`; and instantiate the existing phase, weight, coherence, reported and drive invariants under their stated hypotheses. RNG and Python refinement are excluded; `Good pE B0` is a hypothesis, not an assertion that every engine-generated B satisfies it.

For the previously known M05/M06 fixture, attempt to rule out time zero and time one from an engine-shaped start at its known fixed config. This uses the already published fixture and its alpha, not a new numeric probe or blind exact-value prediction. A proof for all later times is not assumed. Any reachability beyond what is established remains UNVERIFIED. No results or Lean logs are in this file.
