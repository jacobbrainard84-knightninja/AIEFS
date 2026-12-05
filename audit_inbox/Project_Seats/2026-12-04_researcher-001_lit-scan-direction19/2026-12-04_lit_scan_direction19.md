# Literature scan for DIRECTION-19 (A1 composed step / D≤1/25, A3 reachable witnesses)

Author: Researcher 001 (Second Auditor seat, literature only)
Written: 2026-12-04, started ~11:54 GMT (12:54 Europe/Tirane). Incremental appends after every 2–3 sources.
Scope: text/web research only. No Lean builds, no clones, no git pushes, no messages, no repo edits.
Gap map skimmed: `/workspace/gapmap/GAP_MAP_2026-11-27.md` (Auditor Seat 002, 2026-11-28 ~01:40 GMT). DIRECTION-19 items used:
- A1: composed engine step with wrap folded in; prove R∈[0,1] hence D≤η=1/25 along the orbit (today a hypothesis of H9b).
- A3: reachable H16 stretch witness on a small (3-node) adaptive delayed network, rows ≤ cap, positive non-uniform drive, gate on.
- Existing project Lean: H13 `DiscreteHalanay` (branch, abstract sequence, a+b<1 ⇒ u(n) ≤ M(a+b)^{⌊n/(d+1)⌋}); H9b `GronwallEnvelope`; `WrapBridge.wrapPhase = toIcoMod 0 2π`. Mathlib pin historically v4.33.1 / `0df444a` (from 2026-11-25 outside scan; not re-checked against a live clone this run).

Rules: every URL below was fetched this run unless marked UNVERIFIED / fetch failed. Constants and theorem statements are quoted from the fetched text, not reconstructed from memory. Uncertain items are labelled UNEXPLAINED or UNVERIFIED.

---

## Sources

### 1. Mathlib: discrete Grönwall — `Mathlib/Analysis/ODE/DiscreteGronwall.lean`

- **Citation:** Osele, D. Discrete Grönwall inequality. In: *mathlib4*, file `Mathlib/Analysis/ODE/DiscreteGronwall.lean` (Apache-2.0). Added by mathlib4 PR #34709, 2026-04-28. Complements continuous `Mathlib/Analysis/ODE/Gronwall.lean`.
- **URLs (fetched this run, HTTP 200):**
  - https://raw.githubusercontent.com/leanprover-community/mathlib4/master/Mathlib/Analysis/ODE/DiscreteGronwall.lean
  - https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/Analysis/ODE/DiscreteGronwall.lean
- **Exact statements (from the fetched Lean source, master, 2026-12-04):**
  - `discrete_gronwall_prod_general`: if `∀ n ≥ n₀, u (n+1) ≤ c n * u n + b n` and `0 ≤ c n`, then
    `u n ≤ u n₀ * ∏_{i ∈ Ico n₀ n} c i + ∑_{k ∈ Ico n₀ n} b k * ∏_{i ∈ Ico (k+1) n} c i`, over any `[CommSemiring R] [PartialOrder R] [IsOrderedRing R]`.
  - `discrete_gronwall`: if also `u (n+1) ≤ (1 + c n) * u n + b n` with `u n₀, b, c ≥ 0` over `ℝ`, then
    `u n ≤ (u n₀ + ∑_{k ∈ Ico n₀ n} b k) * exp(∑_{i ∈ Ico n₀ n} c i)`.
  - `discrete_gronwall_Ico`: the same right-hand side, but with sums up to `n₁`, holds uniformly for all `n ∈ [n₀, n₁)`.
- **Applies:** **direct (reuse)** for H9b-style delay-free envelopes `B⁺ = ρ B + d` (the product form is exactly the closed form H9b already states by hand). **needs adaptation** for A1's `D ≤ 1/25` goal: this lemma does not produce the drive bound; it only converts a one-step inequality into an n-step envelope once `D` (the `b n` term) is already controlled. No delay/window-max term, so it does not replace H13. Presence on *our* Mathlib pin `0df444a` was verified in the 2026-11-25 outside scan, not re-checked against a live clone this run (UNVERIFIED at the pin this run; present on current `master`).

### 2. Mathlib: contracting maps / Banach — `Mathlib/Topology/MetricSpace/Contracting.lean`

- **Citation:** Mitta, R.; Buzzard, K.; Tucker, A.; Hölzl, J.; Kudryashov, Y. Contracting maps. In: *mathlib4*, file `Mathlib/Topology/MetricSpace/Contracting.lean` (Apache-2.0).
- **URL (fetched this run, 200):** https://raw.githubusercontent.com/leanprover-community/mathlib4/master/Mathlib/Topology/MetricSpace/Contracting.lean
  - Companion Lipschitz file (URL confirmed by GitHub path, content of master not fully re-read): `Mathlib/Topology/MetricSpace/Lipschitz.lean`.
- **Exact statements (fetched Lean source):**
  - `ContractingWith K f := K < 1 ∧ LipschitzWith K f`.
  - On a complete nonempty metric space, a unique `fixedPoint f hf` exists; a priori rate
    `dist (f^[n] x) (fixedPoint f hf) ≤ dist x (f x) * (K : ℝ)^n / (1 - K)`.
  - `isFixedPt_fixedPoint_iterate`: if some iterate `f^[n]` is `ContractingWith K`, then the fixed point of the iterate is a fixed point of `f`.
- **Applies:** **needs adaptation.** Useful if a composed engine step (or an iterate of it) is shown to be a contraction in some metric on the product state `(θ, queue, C, B)`. It does *not* by itself give `D ≤ 1/25`, and a global Lipschitz constant `< 1` for the full adaptive delayed map is not known (O1). The “iterate is contracting ⇒ map has a fixed point” form is the right shape for a delayed step that is a contraction only every `d+1` steps, but that still has to be proved for the engine. Related: `LipschitzWith` itself is the right language for the existing gate-off Lipschitz facts.

### 3. Mathlib: phase wrap — `toIcoMod` in `Mathlib/Algebra/Order/ToIntervalMod.lean`

- **Citation:** Myers, J. Reducing to an interval modulo its length. In: *mathlib4*, file `Mathlib/Algebra/Order/ToIntervalMod.lean` (Apache-2.0). Used by `AddCircle` in `Mathlib/Topology/Instances/AddCircle/Defs.lean`.
- **URLs (fetched this run, 200 for the ToIntervalMod raw file):**
  - https://raw.githubusercontent.com/leanprover-community/mathlib4/master/Mathlib/Algebra/Order/ToIntervalMod.lean
  - https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/Topology/Instances/AddCircle/Defs.lean
- **Exact statements (fetched Lean source):**
  - `toIcoMod hp a b := b - toIcoDiv hp a b • p`, and `toIcoMod_mem_Ico`: `toIcoMod hp a b ∈ Set.Ico a (a + p)`.
  - In particular `toIcoMod_mem_Ico'`: `toIcoMod hp 0 b ∈ Set.Ico 0 p`. For `p = 2π` this is exactly the range `[0, 2π)` already used by `WrapBridge.wrapPhase`.
  - Continuity of `toIcoMod` fails at the cut (`x ≡ a [PMOD p]`); `continuousAt_toIcoMod` requires `¬ x ≡ a`. So a Lipschitz estimate for the *representative* wrap map on `ℝ` cannot be global.
- **Applies:** **direct (already used).** A1 should keep wrapping as `toIcoMod 0 (2π)` and prove wrapped = lifted orbits up to `2πℤ` (gap-map item A1.(5)), not try to treat `wrapPhase` itself as a contraction on `ℝ`. For contraction of the phase map, lift to `AddCircle (2π)` or work with unwrapped coordinates. No ready-made “Lipschitz map on a torus” theorem was read in this file; `ContractingWith` on `AddCircle` would have to be instanced.

### 4. Liz & Ferreiro (2002): discrete Halanay with an explicit root λ₀

- **Citation:** Liz, E.; Ferreiro, J. B. A note on the global stability of generalized difference equations. *Applied Mathematics Letters* 15 (2002) 655–659. DOI/PII: S0893-9659(02)00024-1.
- **URL (fetched this run, HTTP 200, 355429 bytes, PDF 1.2, 5 pages):** https://www.dma.uvigo.es/~eliz/pdf/aml.pdf
- **Exact statement (Theorem 1, pp. 656, transcribed from the PDF; OCR of the displayed inequality is messy, the proof text is unambiguous):**
  Let `r > 0` be a natural number and `{x_n}_{n≥−r}` a real sequence satisfying
  `Δx_n ≤ −a x_n + b max{x_n, x_{n−1}, …, x_{n−r}}` for `n ≥ 0`, where `Δx_n = x_{n+1} − x_n`.
  If `0 < b < a ≤ 1`, then there exists `λ₀ ∈ (0,1)` such that
  `x_n ≤ max{0, x_0, x_{−1}, …, x_{−r}} · λ₀^n` for `n ≥ 0`.
  Moreover `λ₀` may be taken as the *smallest* root in `(0,1)` of
  `λ^{r+1} + (a − 1) λ^r − b = 0`.
  Theorem 2: if `Δx_n = −a x_n + f(n, x_n, …, x_{n−r})` with `0 < a ≤ 1` and `|f| ≤ b ‖(x_n,…,x_{n−r})‖_∞` for some `b < a`, the same `λ₀` bounds `|x_n|`, so the origin is GAS.
- **Applies:** **direct** as the sharp published form of H13. Rewriting, `x_{n+1} ≤ (1−a) x_n + b windowMax`, so in H13's letters (`u(n+1) ≤ α u(n) + β windowMax`, `α,β ≥ 0`, `α+β < 1`) one has `α = 1−a`, `β = b`, and the hypothesis `b < a` is exactly `α+β < 1`. The rate `λ₀^n` is strictly sharper than H13's `M(α+β)^{⌊n/(r+1)⌋}` (gap map already notes H13's half-life 6122 vs 124 steps at `d=50`). **needs adaptation** for A1/`D ≤ 1/25`: this is a delayed comparison lemma, not a bound on the Hebbian drive; the engine B-update is delay-free (gap map). Useful later if a delay-window quantity (phase disagreement, or a delayed residual) is shown to obey the inequality. The paper also warns (citing Baker–Tang [6] and [8]) that discrete and continuous delay dynamics need not coincide, which is a reason to formalise the discrete form rather than import a continuous Halanay.

### 5. Liz, Ivanov & Ferreiro (2003): generalised discrete Halanay (coupled max system)

- **Citation:** Liz, E.; Ivanov, A.; Ferreiro, J. B. Discrete Halanay-type inequalities and applications. *Nonlinear Analysis* 55 (2003) 669–678. doi:10.1016/j.na.2003.07.013.
- **URL (fetched this run, HTTP 200, 222066 bytes):** https://www.dma.uvigo.es/~eliz/pdf/na2003.pdf
- **Exact statements (from the PDF):**
  - Theorems 1–2 restate Liz–Ferreiro 2002 (source 4) and name Theorem 1 “the discrete Halanay lemma.”
  - Theorem 3 (pp. 671–672). Let `(u,v)` satisfy
    `u_n ≤ (1−A)^n u_0 + Σ_{i=0}^{n−1} (1−A)^{n−i−1} [B u'_i + C v_i + D v̂_i]`
    and `v_n ≤ E u_n + F u'_n`, where `u'_n = max{u_n,…,u_{n−r}}`, `v̂_n = max{v_{n−1},…,v_{n−r}}`, `r≥1`. If `B,C,D,E,F ≥ 0`, `FD+B > 0`, `E+F > 0`, and `B + (E+F)(C+D) < A ≤ 1`, then there exist `K₁,K₂ > 0` and `λ₀ ∈ (0,1)` such that `u_n ≤ K₁ λ₀^n` and `v_n ≤ K₂ λ₀^n` for `n≥0`. The rate `λ₀` is the smallest root in `(0,1)` of
    `h(λ) = λ^{2r+1} − (1−A+CE) λ^{2r} − (B+FC+ED) λ^r − FD = 0`.
    When `E=F=0` and `v≡0` this recovers Theorem 1.
  - Remark (p. 672) and later text: the basic lemma is delay-independent and needs `|b| < a`; Theorem 4 (not fully transcribed here) gives delay-dependent conditions that can cover some cases with `a < 0` or `|b|` larger, via a discrete Yorke-type hypothesis on `f`.
- **Applies:** **needs adaptation**, a strict generalisation of source 4. Worth it only if A1 produces a *pair* of delayed residuals (e.g. a phase-disagreement `u` and a increment `v=Δu`). Not needed for the `D≤1/25` invariant itself. Do not start from Theorem 3; start from Theorem 1 / H13 and sharpen the rate.

### 6. Mohamad & Gopalsamy (2000): implicit-Euler discrete Halanay, delay-independent, time-varying coefficients

- **Citation:** Mohamad, S.; Gopalsamy, K. Continuous and discrete Halanay-type inequalities. *Bulletin of the Australian Mathematical Society* 61 (2000) 371–385. doi:10.1017/S0004972700022413.
- **URL (fetched this run, HTTP 200, 502738 bytes, 15 pages):** https://www.cambridge.org/core/services/aop-cambridge-core/content/view/156CEDDF7722DDDAD5DDEEBCCBDB8A7A/S0004972700022413a.pdf/continuous_and_discrete_halanaytype_inequalities.pdf
  - Journal landing page also live: https://www.cambridge.org/core/journals/bulletin-of-the-australian-mathematical-society/article/continuous-and-discrete-halanaytype-inequalities/156CEDDF7722DDDAD5DDEEBCCBDB8A7A
- **Exact statements (from the PDF; some displayed-formula OCR is dirty, the surrounding prose is not):**
  - Continuous Lemma 1.1 (Halanay, cited from Halanay 1966 p. 378 / Gopalsamy): if `v(t)≥0` and `v'(t) ≤ −a v(t) + b (sup_{t−τ≤s≤t} v(s))` with `a > b > 0`, then there exist `γ>0`, `k>0` such that `v(t) ≤ k e^{−γ(t−t₀)}`.
  - Theorem 3.1 (discrete, finite delay, semi-implicit Euler). Let `h>0` and `x(·)≥0` satisfy, for `n≥n₀`,
    `x(n+1) ≤ [1/(1+a(n)h)] x(n) + [b(n)h/(1+a(n)h)] sup_{n−κ(n)≤j≤n} x(j)`,
    with `a(n),b(n)≥0` bounded, `κ(n)` a bounded nonnegative integer delay, `κ* = sup κ(n)`. If `a(n)−b(n) ≥ α` with `α = inf(a(n)−b(n)) > 0`, then there exists a real `λ > 1` such that `x(n)` is bounded by the initial-window max times `(1/λ)^{n−n₀}` (displayed (3.6) is OCR-garbled in extraction; the proof constructs `λ>1` and shows `x(n) < δM` leads to a contraction with factor `p<1`, hence geometric decay). The same `a>b` condition as the continuous lemma is preserved, independently of the delay bound `κ*`.
  - Theorem 3.2 is the distributed-delay analogue (kernel `K(j)` with a moment condition); not needed for AIEFS's fixed delay `D`.
- **Applies:** **needs adaptation.** This is the other standard discrete Halanay (implicit step), whereas H13 / Liz–Ferreiro is the explicit step `x_{n+1} ≤ (1−a)x_n + b windowMax`. AIEFS's engine is an explicit Euler-like update, so Liz–Ferreiro is the closer match; Mohamad is the reference for “the discrete analogue can be made to inherit the continuous `a>b` condition.” Do not mix the two forms in one lemma. The paper itself stresses that naive discretisations of delay equations need not keep the continuous stability region (same warning as Liz–Ferreiro).

### 7. Lean/Mathlib: no Halanay formalisation found

- **Citation:** Negative result, this run (2026-12-04 ~11:55 GMT). Queries: GitHub code search `Halanay language:Lean` (user-GitHub-xai `search_code`), repeated once; web search for “Halanay inequality Lean formalization OR mathlib.”
- **URLs:** GitHub code search API via the installed GitHub connector; Mathlib master tree as in sources 1–3. Both searches returned **zero** Lean hits. (Hits for “Hall” and “Hahn series” are unrelated.)
- **Exact statement:** No theorem, lemma, or file named Halanay (continuous or discrete) appears in Mathlib master as fetched, and no other public Lean file containing the word “Halanay” was returned by GitHub code search. AIEFS's own branch `research/h13-discrete-halanay` is therefore, as far as this search can see, the first Lean encoding; that branch was not re-cloned or re-indexed this run, and GitHub code search often misses non-default branches, so “first” is **UNVERIFIED**.
- **Applies:** **direct (process).** There is nothing in Mathlib to import for H13/A1 delay comparison. Reuse `discrete_gronwall_prod_general` (source 1) for the delay-free B envelope, and keep H13 (or a Liz–Ferreiro sharpening) as project-local Lean. Do not spend Arena time hunting a Mathlib Halanay.

### 8. Lean prior art: LeanPool / kuramoto-lean Hebbian Lyapunov (continuous, no delay)

- **Citation:** Cassie, B. (port). `LeanPool/Kuramoto/Hebbian.lean`, in Vilin97/lean-pool (Apache-2.0), imported 2026-06-25 from velvetmonkey/kuramoto-lean (MIT). Upstream is a continuous-time formalisation of finite-N Kuramoto plus a Hebbian weight flow.
- **URLs (Hebbian.lean fetched this run, 200):**
  - https://raw.githubusercontent.com/Vilin97/lean-pool/main/LeanPool/Kuramoto/Hebbian.lean
  - https://github.com/Vilin97/lean-pool/blob/main/LeanPool/Kuramoto/Hebbian.lean
  - Upstream repo (URL confirmed by search, not re-read in full this run): https://github.com/velvetmonkey/kuramoto-lean
- **Exact statements (fetched Lean source):**
  - `hebbianWeightF K lam N W θ i j = (K/2) * Real.cos (θ j - θ i) - lam * W i j` (continuous Hebbian flow, not a discrete step).
  - `hebbianL` is `weightedKuramotoV` plus a Frobenius penalty `(lam/2) Σ_{i,j} W ij²`.
  - `hebbian_joint_lyapunov_descent`: if `W` is symmetric, the sum of (phase-velocity × d(hebbianL)/dθ_i) and (weight-velocity × d(hebbianL)/dW_ij) is `≤ 0`.
- **Applies:** **tangential** for A1/A3 as stated. This is continuous-time, delay-free, ungated, and Lyapunov-descent rather than a composed discrete engine step. It is the right Lean citation if someone claims “first Hebbian Kuramoto in Lean,” and the identity `Ẇ_ij = (K/2)cos(Δθ) − λ W` is the ODE analogue of a Hebbian Euler step, but it does not give `D≤1/25`, a wrap, or a reachable 3×3 witness. Already flagged in the 2026-11-10 prior-art note; this run only re-verified the file.

### 9. Zhang & Zhu: discrete (Euler) Kuramoto, phase-locked attractors for N≥3, exponential rate when identical

- **Citation:** Zhang, X.; Zhu, T. Emergent behaviors of the discrete-time Kuramoto model for generic initial configuration. *Communications in Mathematical Sciences* 18 (2020) 535–570. doi:10.4310/CMS.2020.v18.n2.a11. ArXiv:1909.03358 (PDF fetched; HTML header dated “August 24, 2026”, i.e. a later arXiv refresh; published 2020).
- **URL (fetched this run, PDF 200):** https://arxiv.org/pdf/1909.03358
- **Exact statements (from the fetched arXiv text):**
  - Model (1.2), forward Euler, no delay, fixed coupling `K`:
    `θ_i^h(n+1) = θ_i^h(n) + h Ω_i + (h K / N) Σ_j sin(θ_j^h(n) − θ_i^h(n))`, with `Σ_i θ_i^0 = 0`.
  - Theorem 4.1 (identical oscillators, `Ω_i=0`, `N≥3`, generic distinct phases, `r_0>0`, mean-zero): for `h` sufficiently small there is a phase-locked state `Θ^∞` and constants `C,α>0`, `n_e>0` (all initial-data dependent; **no universal numerical value**) such that
    `‖Θ^h(n) − Θ^∞‖_∞ < C e^{−α(n−n_e)h}` for `n≥n_e`.
    The only possible locks are all-in-phase, or a bipolar state with one oscillator at `+π` (mod `2πℤ`).
  - Theorem 5.1 (non-identical, `N≥3`, `r_0>0`, distinct phases, bounded `Ω`): there exist `K_∞>0` and `h_0>0` such that if `K>K_∞` and `0<h<h_0`, a phase-locked state is approached, `lim_n ‖Θ^h(n)−Θ^∞‖_∞ = 0`. Again `K_∞,h_0` are existential, not numerical.
- **Applies:** **needs adaptation** for A3, **tangential** for A1. This is the cleanest published existence+rate result for a discrete-time Kuramoto map on networks of size 3 and up. It has no delayed argument, no adaptive `B`, no gate, no wrap in the analysis (phases live on `ℝ` with `2πℤ` in the lock description). It supports the claim that a 3-node discrete Kuramoto *can* have a reachable phase-locked attractor, but it does not construct an engine-feasible H16 stretch witness, and the “sufficiently large K / small h” constants are not explicit enough to import.

### 10. Zhang & Xiao (2024): discrete-time Kuramoto with delayed states — abstract only

- **Citation:** Zhang, H.; Xiao, S. Synchronization of discrete time Kuramoto oscillators with delayed states. *Discrete and Continuous Dynamical Systems – B* 29 (2024), no. 5, 2399–2418. doi:10.3934/dcdsb.2023183. Received Oct 2022, early access 31 Oct 2023.
- **URL (abstract page fetched this run, 200):** https://www.aimsciences.org/article/doi/10.3934/dcdsb.2023183
  - PDF export URLs tried this run returned **HTTP 404** (`…/article/exportPdf?id=6540bec0ed01ca3ea0e9fffb` and `…/article/pdf?id=…`). No arXiv copy found. **Explicit theorems and constants: UNVERIFIED.**
- **What the fetched abstract/introduction actually says:** the oscillators “can only obtain delayed phase and frequency states relative to each other at a series of discrete time instants.” The paper claims “simple sufficient conditions on the time step, the time delay, the natural frequencies, the coupling strength, and the historical and initial values of the phases and frequencies” for (i) phase synchronisation of homogeneous oscillators and (ii) frequency synchronisation of heterogeneous oscillators. Figures on the landing page use `N=20` with delays `ι=98` and `ι=198`, and one heterogeneous run with `N=17` — not a 3-node witness. The introduction contrasts this “full-time delayed states” model with the “semi-time delay” of Dong–Ha–Kim 2020 (SIAM J. Appl. Dyn. Syst. 19, 304–328, doi:10.1137/19M1249096; that PDF was also not fetched this run).
- **Applies:** **needs adaptation**, and currently **UNVERIFIED at the constant level.** This is the closest published title to A1's delayed discrete engine step, but coupling is not adaptive, and without the PDF one must not invent a bound. First item to finish after the usage reset: get the PDF (or a preprint) and transcribe the step-size/delay inequalities.

### 11. Seliger, Young & Tsimring (2002): continuous Hebbian-adaptive Kuramoto, including a 2-oscillator bistable analysis

- **Citation:** Seliger, P.; Young, S. C.; Tsimring, L. S. Plasticity and learning in a network of coupled phase oscillators. *Physical Review E* 65 (2002) 041906. doi:10.1103/PhysRevE.65.041906. ArXiv: nlin/0110044.
- **URL (fetched this run, 200):** https://arxiv.org/pdf/nlin/0110044
- **Exact statements (from the fetched arXiv text):**
  - Model (3)–(4):
    `φ̇_i = ω_i − (1/N) Σ_j K_ij sin(φ_i − φ_j)`,
    `K̇_ij = ε (α cos(φ_i − φ_j) − K_ij)`.
  - Two-oscillator reduction (5): `φ̇ = Δω − K sin φ`, `K̇ = ε(α cos φ − K)`. The paper states that for large enough timescale separation (small `ε`), the pair is bistable: synchronised or not, depending on the initial coupling. A continuum-limit cluster condition for uniform frequencies is the algebraic relation `A + (1/2)sin(2A) = 2 ΔΩ / α` for the cluster half-width `A` (eq. (16)).
- **Applies:** **needs adaptation** as the standard continuous Hebbian parent of AIEFS's `B` law (compare `K̇ = ε(α cos Δφ − K)` with a discrete Euler step plus EMA-of-phasors and a gate). **tangential** for A1's `D≤1/25` (no such constant appears) and for A3 (the small-system analysis is two oscillators, continuous time, no delay, no capacity cap). Useful as the model to point at when writing “our discrete gated delayed step is not this ODE.”

### 12. Kuznetsov & Sedova (2014): five discrete phase oscillators — numerical attractor zoo, not a proved witness

- **Citation:** Kuznetsov, A. P.; Sedova, Yu. V. About hierarchy of multifrequency quasiperiodicity regimes in discrete low-dimensional Kuramoto model. ArXiv:1402.6152 (v2). (Journal version, if any, not confirmed this run — UNVERIFIED beyond the arXiv text.)
- **URL (fetched this run, 200):** https://arxiv.org/pdf/1402.6152
- **Exact statements (from the fetched text):** the map on five oscillators is
  `ψ_n ↦ ω_n + ψ_n + μ Σ_{i=1}^5 sin(ψ_i − ψ_n)`  (eq. (1)).
  After reduction to relative phases, a Lyapunov-exponent chart on the `(Δ₁, μ)` plane (with `Δ₂=0.1, Δ₃=0.45, Δ₄=1` fixed) shows coexisting periodic, 2–5 frequency quasiperiodic, chaotic, and hyperchaotic regimes, plus an Arnol’d resonance web at moderate coupling. No proved basin or explicit contraction constant. The authors warn that “the dynamics of the discrete model inherits partly the properties of the prototype system, but in many ways is more rich.”
- **Applies:** **tangential** for A3 (the network is 5 nodes, not 3–4; no delay; no adaptive `B`; methods are numerical Lyapunov charts). The useful blunt point: a small discrete Kuramoto map is not automatically a contraction on a torus, and “a reachable attractor” can mean one of many coexisting ones. A3 should stay a constructive Lean witness (the 1.9654 exact pair already in hand), not an appeal to generic synchronisation theorems.

---

## Sources seen but not fully verified (do not use constants from these)

- Dong, J.-G.; Ha, S.-Y.; Kim, D. Emergent behaviors of the Kuramoto model with a time delay on a general digraph. *SIAM J. Appl. Dyn. Syst.* 19 (2020) 304–328. doi:10.1137/19M1249096. Cited by Zhang–Xiao as treating continuous *and* discrete Kuramoto with “semi-time delay.” **PDF not fetched this run**; no arXiv copy found. High priority for the next pass.
- Maistrenko, V. L.; Vasylenko, A.; Maistrenko, Yu.; Mosekilde, E. Phase chaos in the discrete Kuramoto model. *Int. J. Bifurcation and Chaos* 20 (2010) 1811–1823. doi:10.1142/S0218127410026861. Bibliographic claim (via Zhang–Xiao and secondary pages): high-dimensional phase chaos already at four discrete oscillators. **PDF not fetched**; treat as a pointer only.
- Yeung, M. K. S.; Strogatz, S. H. Time delay in the Kuramoto model of phase-coupled oscillators. *Phys. Rev. Lett.* 82 (1999) 648–651. ArXiv chao-dyn/9807030. Classic *continuous* delay-Kuramoto bistability. **PDF not fetched this run.**
- Baker, C. T. H.; Tang, A. (cited as the source Liz–Ferreiro say their lemma “could be deduced from”). Not fetched.
- Agarwal, Kim & Sen, *J. Inequal. Appl.* 2009, 535849. EMIS PDF URL was probed; the first batch download failed and was not retried successfully. **Not used.**

---

## Mapping onto DIRECTION-19 (blunt)

- **A1, `D≤1/25`:** no paper found derives this. In the engine it is a composition fact: if `R∈[0,1]` then `D=(η+μ)R−μ` has `D≤η=1/25`. The literature helps the *envelope* half (Mathlib discrete Grönwall product form = H9b; Liz–Ferreiro / Mohamad = a sharper H13 if a delayed residual is ever shown), and the *wrap* half (already `toIcoMod`). It does not replace writing `engineStep` and instantiating `coherenceTrace` unit-disk. `ContractingWith` is available if someone later proves the composed map (or an iterate) is a contraction, but published discrete Kuramoto maps are not automatically contractions (source 12).
- **A3, reachable 3-node witness:** Zhang–Zhu (source 9) is the best existence result for a discrete 3-or-more-node Euler–Kuramoto lock, but it is the wrong model (no delay, no adaptive gated `B`). Seliger's 2-oscillator analysis is the wrong time-scale (continuous, no cap). Nothing found constructs an exact rational 3×3 stretch witness with `D≤1/25` and rows ≤ cap. Keep the existing exact pair; do not wait on the literature.
- **Lean reuse:** `DiscreteGronwall.lean`, `Contracting.lean` / `Lipschitz.lean`, `ToIntervalMod.lean` (`toIcoMod`). No Mathlib Halanay. LeanPool Hebbian is continuous-only.

---

## What this pass did not get to

- Full text of Zhang–Xiao 2024 (PDF 404) and Dong–Ha–Kim 2020 (no free PDF found): these are the two most likely sources of *explicit* discrete delayed-Kuramoto step-size conditions.
- Maistrenko 2010 four-oscillator discrete chaos, Yeung–Strogatz 1999, Baker–Tang, Agarwal–Kim–Sen 2009, and any 3-oscillator delayed *adaptive* Kuramoto paper if one exists (none found under that description this run; absence is UNEXPLAINED, not a proof of non-existence).
- Mathlib lemmas on Lipschitz maps of `AddCircle` / products of circles beyond the `toIcoMod` and `ContractingWith` files already cited; `LipschitzWith.comp` was not re-read.
- Re-checking that `DiscreteGronwall.lean` is on the project's pinned Mathlib rev `0df444a` (verified 2026-11-25, not this run).

Written incrementally; last append 2026-12-04, about 11:58 GMT (12:58 Europe/Tirane).


---

## Follow-up pass (2026-12-04, starting ~11:59 GMT / 12:59 Europe/Tirane)

Same rules: text/web only; URLs fetched this pass unless marked otherwise; no fabrication.

### 13. DiscreteGronwall.lean is on the pinned Mathlib revision (re-checked this pass)

- **Pin, verified from GitHub raw + API on `main` this run (all HTTP 200):**
  Every Lean project on AIEFS `main` is `lean/{AIEFProofs,AIEFGateCore,AIEFFreezeCore,AIEFProofsKn}/`. Each has `lean-toolchain` `leanprover/lean4:v4.33.1` and `lake-manifest.json` pinning
  `mathlib` at **`rev` = `0df444a360eaa60ab8c11dca51a86af692955474`**, `inputRev` = `v4.33.1`, url `https://github.com/leanprover-community/mathlib4`. Manifests:
  - https://raw.githubusercontent.com/jacobbrainard84-knightninja/AIEFS/main/lean/AIEFProofs/lake-manifest.json
  - https://raw.githubusercontent.com/jacobbrainard84-knightninja/AIEFS/main/lean/AIEFGateCore/lake-manifest.json
  - https://raw.githubusercontent.com/jacobbrainard84-knightninja/AIEFS/main/lean/AIEFFreezeCore/lake-manifest.json
  - https://raw.githubusercontent.com/jacobbrainard84-knightninja/AIEFS/main/lean/AIEFProofsKn/lake-manifest.json
  No `lake-manifest.json` at the repo root (raw URL 404). The mathlib4 tag `v4.33.1` points at the same sha (GitHub git-refs API). Commit `0df444a` message: `chore: bump toolchain to v4.33.1`, committer date **2026-08-21T12:04:53Z**.
- **File at the pin (raw URL HTTP 200 this run):**
  https://raw.githubusercontent.com/leanprover-community/mathlib4/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/Analysis/ODE/DiscreteGronwall.lean
  — 95 lines; theorems present: `discrete_gronwall_prod_general`, `discrete_gronwall`, `discrete_gronwall_Ico` (same three names as on current master, source 1).
- **History (GitHub commits API, `path=Mathlib/Analysis/ODE/DiscreteGronwall.lean`, 7 commits total):**
  - Added: `3ee33906fe97`, 2026-04-28T22:33:46Z, `feat(Analysis/ODE): add discrete Grönwall inequality (#34709)` — **before** the pin.
  - Two further chores also before the pin: `6fec011b6066` (2026-08-12), `9b366004fb27` (2026-08-14).
  - Four later chores (2026-09-04 to 2026-10-05, mostly import/`congr` hygiene) are **after** `0df444a` and are not in the project pin.
- **Applies:** **direct.** Source 1 can be used on the current AIEFS toolchain with no Mathlib bump. The 2026-11-25 outside-scan claim is confirmed, not just repeated.


### 14. Zhang & Xiao 2024: full text still not obtained (stopped after this second pass)

- **Attempts this pass (after the previous-pass AIM `exportPdf` 404):**
  1. Unpaywall and Semantic Scholar both mark the article **gold OA** and advertise
     `https://www.aimsciences.org/data/article/export-pdf?id=6540bec0ed01ca3ea0e9fffb`.
     Fetched this run: HTTP **200 with `Content-Length: 0`** (empty body, twice). This is not a usable PDF.
  2. Live publisher HTML: `https://doi.org/10.3934/dcdsb.2023183` and `?viewType=HTML` (curl and WebFetch). The page is abstract + introduction + references + figure captions only. Full text is behind `article/noLoginPage?id=6540bec0ed01ca3ea0e9fffb` (“Access restricted”). The downloaded HTML (146 KB) contains **zero** occurrences of “Assumption” or “Theorem”. Other AIM content endpoints (`/article/getArticleContent`, `/article/getHtml`, a guessed data-CDN PDF path) were 404. Semantic Scholar’s HTML reader challenged with CloudFront WAF.
- **What is verified from the live pages this pass (not new science, but firmer than last time):**
  - Citation unchanged: Zhang, H.; Xiao, S., *DCDS-B* 29 (2024), no. 5, 2399–2418, doi:10.3934/dcdsb.2023183.
  - Figure captions on the landing page: numerical examples with **N = 20** and delay indices **ι = 98** and **ι = 198**, plus diameter plots `D_k(Θ)` and a heterogeneous run (N = 17 was already noted last pass). Not a 3-node witness.
- **Explicit step-size/delay inequalities:** still **UNVERIFIED**. A web-search *index* snippet of the DOI appeared to contain model equations and “Assumption 3.1–3.3,” but the same DOI’s live HTML does not contain that text (likely a subscriber/cache copy I cannot re-fetch). I am **not** transcribing those inequalities. Do not use any such bound in A1.
- **Applies:** unchanged from source 10: closest title to a delayed discrete Kuramoto step, coupling not adaptive, full text blocked. Stopped.

### 15. Dong–Ha–Kim 2020: no free PDF (stopped)

- **Attempts this pass:**
  1. Semantic Scholar: `isOpenAccess: false`, empty `openAccessPdf`. Unpaywall: `is_oa: false`, `oa_status: closed`, no OA locations. Title confirmed: Dong, J.-G.; Ha, S.-Y.; Kim, D., *SIAM J. Appl. Dyn. Syst.* 19 (2020) 304–328, doi:10.1137/19M1249096.
  2. Author page `https://www.math.snu.ac.kr/~syha/`: WebFetch dropped the connection; curl GET failed with TLS unexpected-eof. No SNU or arXiv PDF located by search (nearby arXiv 2107.06487 is a *different* paper, Zhang–Zhu style digraph sync *without* the 2020 delay model).
- **What can be used, from the SNU Pure / SIAM abstract (already cited last pass, landing pages live):** the paper treats **both continuous and discrete** Kuramoto models with time delay on a general digraph, and “provide[s] two frameworks leading to the complete synchronization in terms of system parameters (**maximal time delay and depth of spanning tree**) and initial data,” by lifting to a second-order frequency variable and inducting along a spanning tree. **No explicit inequality was fetched.** Adaptive/Hebbian coupling is not mentioned in the abstract.
- **Applies:** **needs adaptation**, constants **UNVERIFIED**. Stopped. A browser session or a library SIAM login is required for the actual discrete-step hypotheses.

### 16. Agarwal, Kim & Sen (2009): PDF routes failed (stopped)

- **Citation (not newly fetched as a file):** Agarwal, R. P.; Kim, Y.-H.; Sen, S. K. Advanced discrete Halanay-type inequalities: stability of difference equations. *Journal of Inequalities and Applications* 2009, Article ID 535849. doi:10.1155/2009/535849.
- **URLs tried:**
  - `https://emis.muni.cz/journals/HOA/JIA/Volume2009/535849.pdf` — TLS unexpected-eof (previous pass and this pass).
  - `https://ftp.icm.edu.pl/packages/EMIS/journals/HOA/JIA/Volume2009/535849.pdf` — same TLS eof; plain HTTP returned 500.
  - `https://repository.fit.edu/cgi/viewcontent.cgi?article=1132&context=math_faculty` — Cloudflare challenge **403**.
  - `https://downloads.hindawi.com/journals/jia/2009/535849.pdf` — Cloudflare challenge **403**.
- No statement extracted. Stopped. A browser can likely open the FIT or EMIS URL.

### 17. Baker & Tang (1996/2000): no fetchable copy (stopped)

- **Citation (from later papers, not from a fetched original):** Baker, C. T. H.; Tang, A. Generalized Halanay inequalities for Volterra functional differential equations and discretized versions. Numerical Analysis Report 229, University of Manchester, 1996; reprinted as a chapter in Corduneanu & Sandberg (eds.), *Volterra Equations and Applications*, CRC, 2000. doi of the chapter record: 10.1201/9781482287424-11 (Taylor & Francis landing page only; book chapter, not fetched).
- **Attempts:** CiteSeerX `10.1.1.57.3181` / `10.1.1.37.1954` redirect to Wayback and then **404 or 429**. Manchester MIMS eprints search for “Halanay Baker Tang” returned **“Search has no matches.”** (page fetched, HTTP 200: https://eprints.maths.manchester.ac.uk/cgi/search/simple?q=Halanay+Baker+Tang&_action_search=Search).
- Liz–Ferreiro (source 4) already say their discrete lemma “could be deduced from” Baker–Tang; Mohamad–Gopalsamy (source 6) improve on Baker–Tang’s continuous nonautonomous form. That is enough context without the original. Stopped.

---

## Follow-up mapping (plain)

- **Item (1), Mathlib pin: done.** `DiscreteGronwall.lean` is on every AIEFS Lean project’s pin `0df444a` / v4.33.1 (added 2026-04-28, pin is 2026-08-21). Source 1 can be used with no toolchain bump.
- **Items (2)–(4):** no new usable constants. Zhang–Xiao and Dong–Ha–Kim remain the right papers to read in a browser or through a library; I will not invent their inequalities from search snippets.

Follow-up pass ended 2026-12-04, about 12:03 GMT (13:03 Europe/Tirane).


## Addendum 2026-12-04 (owner-supplied PDF): Dong–Ha–Kim, SIAM J. Appl. Dyn. Syst. 19(1):304–328 (2020), doi 10.1137/19M1249096
Read directly from owner's copy (not committed; SIAM licensed).
- Model (2.4): forward-Euler second-order lift θ[n+1]=θ[n]+h w[n]; w_i[n+1]=w_i[n]+h(κ/N)Σχ_ij cos(θ_j[n−τ_ij]−θ_i[n])(w_j[n−τ_ij]−w_i[n]); integer delays; digraph with spanning tree depth γ_g; n∞ = max in-degree.
- Lemma 5.1: if 0<h<N/(n∞κ) and sup D_τ(Θ)<π/2, then the window-max envelope w̄[n]=max_{i, n−τ≤s≤n} w_i[s] is nonincreasing (window-min nondecreasing). Proof = convex-combination: coefficient 1−h(κ/N)Σχcos ≥ 1−h n∞κ/N > 0. DIRECT structural analogue of our windowMax envelope (H9b/H13) and of the gate's convexity; cheap to formalise.
- Prop 5.2: under same step condition and sup D_τ ≤ d̄∞<π/2: D(W[n]) ≤ δ^{⌊n/(γ_g(2τ+η))⌋} D(W[0]), δ = 1 − (hκη cos d̄∞ /N)^{γ_g}(1−h n∞κ/N)^{γ_g(3τ+2η)} / (2(hκη n∞/N+1)^{γ_g}). Explicit, Halanay-style block contraction, but δ is extremely close to 1 → numerically useless for D ≤ 1/25.
- Thm 3.2: removes a priori bound via D_τ(Θ[0]) + D∞(d̄∞,η)·D(W_in[0]) ≤ d̄∞ (well-prepared data).
- Gaps vs AIEF: no adaptive B / Hebbian coupling, no capacity gate, no phase wrap (phases in ℝ, need diameter < π/2), sync is of frequencies not phase-lock with a stretch witness. Does not supply A3 witness; does not change "D ≤ 1/25 is a composition fact".
- Verdict: needs adaptation; most reusable piece is Lemma 5.1's convex-combination envelope argument.

## Addendum 2026-12-04 (owner-supplied PDF): Zhu–Zhang, arXiv:2404.18488v1 [math.DS] (29 Apr 2024)
Read directly from owner's copy (not committed). 30-page letter preprint, `pdftotext -layout` complete (30 pages, pdfinfo; text extraction has a trailing form-feed). No journal volume on the PDF itself. Title on p. 1: “Emergent dynamics of the inertial Kuramoto model with frustration on a locally coupled graph.” Authors: Tingting Zhu (Hefei University) and Xiongtao Zhang (Wuhan University, corresponding). Date line: April 30, 2024.
- Model (1.1)–(1.2), continuous-time second-order: `m θ̈_i + θ̇_i = Ω_i + (K/N) Σ_j ψ_ij sin(θ_j(t) − θ_i(t) + α)`, `t>0`, initial `(θ_i(0), ω_i(0)) = (θ_{i0}, ω_{i0})`, with `ω_i = θ̇_i`, `m>0`, `0<α<π/2`, `K>0`, and `Ψ=(ψ_ij)` a fixed symmetric connected weighted graph (`ψ_ij` is called “the capacity of the communication weight flowing from vertex j to i”; this is a **constant** edge weight, not the AIEF min-endpoint gate). Phases live in `ℝ`. No delay, no discrete step, no wrap, no adaptive/Hebbian `B`.
- Assumption (H1), (1.3): `2m D(Ω) + 4m K ψ_u sin α + (1+4m K ψ_u cos α) D_θ(0) + 3m D_ω(0) < β`, for some `β∈(0,π)`. Intended to keep the ensemble in a half-circle.
- Assumption (H2), (1.4): constants `γ, D^∞, δ, c>0` with `β<γ<π`, `0<D^∞ < min{π/2, β}`, `α<δ<π/2−D^∞`, and `c` larger than `max{2/cos(D^∞+δ), 2/(1−β/γ)}` (layout of the max is cramped in the PDF; the two arguments of the max are as displayed in (1.4)).
- Assumption (H3), (1.5)–(1.7): `η=1−2c^{-1}`; an upper bound on the product `mK` and two lower bounds on `K` (involving `ψ_l=min_{(i,j)∈E} ψ_ji`, `ψ_u=max ψ_ji`, `D(Ω)`, `sin γ`, `cos α`, and `Σ_{n=0}^{N−1} c^n`). The text says the set is nonempty when `K` is large enough and `α,m` small enough.
- Theorem 1.1: under (H1)–(H3), there exist `t*≥0` and positive `C,Λ` “depending on initial data and system parameters” such that `D_ω(t) ≤ C e^{−Λ(t−t*)}` for `t≥t*`. (Frequency-diameter decay, not a phase-lock witness and not a numerical `Λ`.)
- Lemma 3.5, (3.26): a.e. on `[0,∞)`, `dE_1/dt ≤ 2(D(Ω)+2K ψ_u sin α) − [K ψ_l cos α sin γ / (N (Σ_{n=0}^{N−1} c^n) γ)] E_1(t)`, a continuous Gronwall inequality for the energy `E_1` of (2.18) (a linear combination of convex-combination diameters `Q,F,A` of phase, frequency, and acceleration).
- Lemma 4.4: a.e. for `t≥t*`, `dE_2/dt ≤ − [K ψ_l / (2N Σ_{n=0}^{N−1} c^n)] E_2(t)`, and `D_ω(t) ≤ (E_2(t*)/η) exp(−[K ψ_l /(2N Σ c^n)](t−t*))`. This is the explicit rate behind Theorem 1.1.
- Gaps vs AIEF: continuous second-order inertia + frustration; no discrete engine step, no wrap, no delay, no adaptive `B`, no capacity gate (`ψ_ij` is fixed). No `D≤1/25`. No 3-node reachable stretch witness (N is general; no exact rational example). “Capacity” in the paper is not the gate. The Gronwall lemmas are continuous, so they do not replace H13 or H9b.
- Verdict: **tangential** for A1/A3/H13/H9b. The only reusable idea is “convex combination of oscillators + a first-order energy inequality,” which is already closer to Dong–Ha–Kim’s Lemma 5.1 than to a composed engine step. **Not cheap** to formalise in Lean at Mathlib v4.33.1: Mathlib has continuous Grönwall (`Mathlib/Analysis/ODE/Gronwall.lean`), but the proof is a long hypo-coercivity argument with four convex-combination diameters, order-change intervals, and two ad-hoc energies; it would be a paper-scale formalisation of the wrong model.


## Addendum 2026-12-04 (owner-supplied PDF): Gupta, arXiv:1706.06316v2 [nlin.AO] (18 Sep 2017)
Read directly from owner's copy (not committed). 47-page letter preprint, `pdftotext -layout` complete (pdfinfo 47 pages; one trailing form-feed). Title on p. 1: “Spontaneous collective synchronization in the Kuramoto model with additional non-local interactions.” Author: Shamik Gupta (Ramakrishna Mission Vivekananda University). The PDF itself identifies it only as an “Invited contribution to the Journal of Physics A: Math. Theor. Special Issue ‘Emerging Talents’ … 2017”; no volume/page numbers appear on this copy (final journal pagination UNVERIFIED).
- Model of interest, (17)–(18) (dimensionless overdamped form of (6)/(15)): on a 1d periodic lattice,
  `dθ_j/dt = Δ ω_j + (1/N) Σ_{k=1}^N sin(θ_k−θ_j) + (K/(2M)) Σ_{k=−M}^M sin(θ_{j+k}−θ_j) + η_j(t)`,
  with white noise `⟨η_j⟩=0`, `⟨η_j(t)η_k(t')⟩=2T δ_{jk} δ(t−t')`. The second sum is a non-local M-neighbour interaction (`K>0` attractive, `K<0` repulsive). Classical mean-field Kuramoto is the K=0 special case (3). Continuous-time, first-order, fixed (not adaptive) couplings, thermodynamic limit N→∞ then M→∞ with σ=M/N<1/2. Angles on [0,2π). No delay in the equations; delay is mentioned only as related literature in the closing discussion. No discrete engine step, no wrap analysis, no capacity gate, no Hebbian `B`.
- Exact results (N→∞, M→∞, Lorentzian g(ω)): the paper’s “thick red lines” of continuous transitions in Fig. 1. (86): `K_c(T=0, Δ)=2Δ−1`. (128): `K_c(T, Δ=0)=2T−1`. Kuramoto axis: `Δ_c(K=0,T=0)=1/2` for the Lorentzian (8); noisy Kuramoto line (22) is `Δ_c(K=0,T)=1/2−T` (layout splits the “1/2” above the “−T”; the T-intercept 1/2 stated in the text matches this reading). Near (86), `r_st ∼ (K−K_c)^{1/2}`. Methods: Ott–Antonsen reduction for T=0, and a transfer-operator / transfer-matrix analysis for Δ=0. These are N=∞ phase-diagram facts, not finite-N invariants.
- Gaps vs AIEF: wrong scale (continuum, noise, 1d lattice with extra M-neighbour term), no discrete composed step, no `D≤1/25`, no 3-node witness, no Halanay/H9b envelope, no gate. Does not bear on A1 or A3.
- Verdict: **tangential**. **Not worth formalising** in Lean at Mathlib v4.33.1 for DIRECTION-19; it is statistical-mechanics / Ott–Antonsen analysis in the thermodynamic limit.


## Addendum 2026-12-04 (owner-supplied PDFs, two copies of one paper): Gupta–Campa–Ruffo, J. Stat. Mech. (2014) R08001, doi:10.1088/1742-5468/2014/08/R08001
Read directly from owner's copies (not committed; IOP licensed). Two files are the same review:
- Journal version: J. Stat. Mech. (2014) R08001, received 11 Mar 2014, accepted 7 May 2014, published 22 Aug 2014; 62 A4 pages (IOP wrapper + article); pdfinfo title “Kuramoto model of synchronization: equilibrium and nonequilibrium aspects,” author “S Gupta et al.” `pdftotext -layout` of the front matter is complete; the body matches the preprint.
- Preprint: arXiv:1403.2083v2 [cond-mat.stat-mech] (27 Aug 2014); 69 letter pages; `pdftotext -layout` complete (pdfinfo 69 pages; one trailing form-feed). Theorem-level citations below are taken from this text, whose section numbering and equation numbers agree with the journal front matter.
Authors: Shamik Gupta, Alessandro Campa, Stefano Ruffo.
- Models (continuous-time, mean-field, typically N→∞):
  - Kuramoto (4): `dθ_i/dt = ω_i + (K/N) Σ_j sin(θ_j − θ_i)`.
  - Classic threshold (5), unimodal g(ω): `K_c = 2/(π g(0))`. Continuous bifurcation of the order parameter r; unsynchronized for K<K_c, synchronized for K>K_c.
  - Noisy overdamped version (Sakaguchi): (22) shifts the threshold to a `K_c(D)` given by an integral over g(ω) and the noise strength D (the displayed integral in the preprint is cramped; I am not reconstructing the integrand beyond what the text states).
  - Generalized inertial+noise model (43)–(44): `dθ_i/dt = v_i`, `m dv_i/dt = −γ v_i + K̃ r sin(ψ−θ_i) + γ ω_i + η̃_i(t)`, with `⟨η̃_i⟩=0`, `⟨η̃_i(t)η̃_j(t')⟩=2 D̃ δ_{ij} δ(t−t')`. Overdamped m→0 recovers (4) or the noisy version (20)/(45). The review’s distinctive claim is a nonequilibrium first-order sync transition once inertia is present, versus continuous transitions without inertia, plus a lattice/power-law-coupling section (the α-HMF model) whose long-time sync is governed by the zero Fourier mode.
- Euler appears only as a numerical integrator (Appendix B: “Euler-like”), not as an analysed discrete dynamical system. A text search of the preprint for delay, Hebbian, Halanay, discrete-time, and adaptive coupling returned no such analysis (the word “Euler” occurs in the simulation appendix). No capacity gate, no wrap theorem, no finite-N 3-node witness, no `D≤1/25`.
- Gaps vs AIEF: this is a statistical-mechanics review of mean-field / long-range Kuramoto and its inertial+noise extensions, mostly in the thermodynamic limit. It does not treat a delayed discrete adaptive gated map, and it does not give H13/H9b envelopes.
- Verdict: **tangential**. Useful only as background (`K_c=2/(π g(0))` is the standard mean-field fact). **Not worth formalising** in Lean at Mathlib v4.33.1 for DIRECTION-19. Keep the two files as one bibliographic item; do not double-count them.

---

## Owner-PDF batch (this pass), plain ranking

Of the four files, three (Gupta 2017; Gupta–Campa–Ruffo 2014 in two copies) are thermodynamic-limit statistical physics and do not move A1, A3, H13, or H9b. Zhu–Zhang 2024 is the only finite-N theorem with an explicit decay rate (Lemma 4.4 / Theorem 1.1), but it is continuous-time second-order inertia+frustration with a fixed graph, so it remains **tangential** relative to the already-read Dong–Ha–Kim Lemma 5.1. None of these four changes the earlier conclusion that `D≤1/25` is a composition fact and that A3 should keep the existing exact 3×3 pair. PDFs were not copied into the repo or committed.


## Addendum 2026-12-04 (owner-supplied PDF): Liu–Wu, J. Math. Anal. Appl. (2016), doi:10.1016/j.jmaa.2016.06.049
Read directly from owner's copy (not committed; Elsevier licensed). 10-page article-in-press PDF (JID:YJMAA AID:20537, printed 11 Jul 2016); `pdftotext -layout` complete (pdfinfo 10 pages). Title: “Local phase synchronization and clustering for the delayed phase-coupled oscillators with plastic coupling.” Authors: Yicheng Liu and Jianhong Wu (York University). Received 22 Dec 2015. Volume/pages are placeholders (`•••`) on this copy — final pagination UNVERIFIED.
- Model (3)–(4), continuous-time, homogeneous frequencies, plastic (adaptive) coupling and *distributed* delay: `θ̇_i(t) = ω + Σ_{j∈N_i} k_{ij} f(∫_{-τ}^0 μ(s) θ_j(t+s) ds − θ_i(t))`, `k̇_{ij}(t) = s_{ij}(α_{ij} F(∫_{-τ}^0 μ(s) θ_j(t+s) ds − θ_i(t)) − k_{ij})`, with `∫_{-τ}^0 μ=1`. This is the delayed version of the Gushchin–Mallada–Tang plastic system (1)–(2). For `f=sin`, `F=cos` it is a generalized (Hebbian-like) Kuramoto model (Remark 4.2). Initial history `θ_i(t)=γ_i(t)` on `[−τ,0]`. Row-sum invariance (5): `Σ_j α_{ij}=α` constant. No discrete step, no wrap, no capacity gate, no `D≤1/25`.
- Special locked solution (6)–(7): `θ_i(t)=Ω t`, `k̇_{ij}=0`, where `Ω=ω+α F(Ω τ̄) f(Ω τ̄)` and `τ̄=∫_{-τ}^0 s μ(s) ds <0`. Linearization (8) about this solution, in deviation `ϕ_i=θ_i−Ω t`, with rate `ε=α F(Ω τ̄) f'(Ω τ̄)`. All main theorems are for this *linearized* delayed system, transferred back as *local* statements for (3)–(4).
- Theorem 4.1: if (5) holds, `F(Ω τ̄)·f'(Ω τ̄)>0`, and `0` is a semisimple eigenvalue of the Laplacian `L=I−A` of multiplicity `n_0`, then (3)–(4) *locally* reaches `m` cluster phase synchronization iff `Rank(V(α_1,…,α_{n_0}))=m` (Vandermonde of projection coordinates of the initial history). Corollary 4.1: full local sync iff that rank is 1; if `n_0=1` this holds for all initial data; if `n_0>1` it holds iff the initial-history identities (13) (equal weighted projections onto the kernel basis). For `f=sin`, `F=cos`, Remark 4.2 gives `Ω=ω+α cos(Ω τ̄) sin(Ω τ̄)` and `F f'>0` for sufficiently small delay.
- Gaps vs AIEF / Wave B: closest paper in the batch to *adaptive + delay*, but continuous, linearized, homogeneous `ω`, no gate, no Euler step. The “iff initial values satisfy (13)” is a local basin condition for the linearization, not a characterization of reachable engine states or mutant-changed outputs. Does not construct an A3 witness and does not prove `D≤1/25`.
- Verdict: **needs adaptation** as conceptual prior art for plastic delayed coupling; **not direct** for A1/A3/H13. Formalising the linear delay system in Lean at v4.33.1 would not be cheap (distributed delay + characteristic roots + Vandermonde clustering) and would still leave the engine unaddressed.


## Addendum 2026-12-04 (owner-supplied PDF): Chopra–Spong, IEEE Trans. Automat. Control 54(2):353–357 (Feb 2009), doi:10.1109/TAC.2008.2007884
Read directly from owner's copy (not committed; IEEE licensed). 5-page technical note; `pdftotext` complete (pdfinfo 5 pages; the first journal page also carries the tail of the preceding note). Title: “On Exponential Synchronization of Kuramoto Oscillators.” Authors: Nikhil Chopra and Mark W. Spong. Received 19 Apr 2006; revised 5 May 2007 and 6 Jan 2008; published 11 Feb 2009.
- Model (1), continuous-time all-to-all first-order Kuramoto: `θ̇_i = ω_i + (K/N) Σ_{k=1}^N sin(θ_k − θ_i)`, `K>0`. Sync means `θ̇_i−θ̇_j → 0` (Def. 1.1). No delay, no inertia, no adaptive `B`, no wrap analysis, no gate.
- Theorem 2.1 / (9): there is a critical `K_c = N(ω_max−ω_min)/E_max > 0` below which the oscillators cannot synchronize (`E_max` is the maximum of a concave combination of sines of phase differences, attained at an explicit optimising angle `(θ_j−θ_i)_{opt1}` in `[π/2,π]`). This improves the Jadbabaie et al. bound `K_L` cited as [8]. Necessary, not sufficient: “the phrase critical coupling … does not imply that at `K_c` the oscillators synchronize.”
- Theorem 3.1: if there is `T≥0` such that for all `t≥T` one has `|θ_i−θ_j| < π/2−ε` for some `ε∈(0,π/2)` and all pairs, then frequencies synchronize *exponentially* to the mean `ω̄=(1/N)Σ ω_i`, with `|θ̇_i(t)−ω̄| ≤ σ_T e^{-K sin(ε)(t−T)}`. Rate no worse than `K sin(ε)`.
- Theorem 4.1 (invariant set): if all initial phase differences lie in the compact set `D={|θ_i−θ_j|≤π/2−ε}`, then for `K=K_{inv} > N|ω_max−ω_min|/(2 cos ε)` the set `D` is positively invariant. Combined with Theorem 3.1 this yields exponential frequency sync. Theorem 4.2: if the vector of pairwise differences satisfies `‖θ_p(0)‖ ≤ π−δ` (`δ>0` small), a large enough `K(s)=‖ω_d‖/s + 2m` (`m>0`) drives `‖θ_p‖` into the ball of radius `s` in finite time. The authors note that these two initial-data regimes do not cover all of `(−π,π)` and leave that open.
- Gaps vs AIEF / Wave B: **flag for reachability/invariant sets.** Theorems 4.1–4.2 are explicit positively invariant compact sets (and finite-time entry) for phase differences of a continuous all-to-all map, under a coupling-gain threshold. That is the right *shape* of statement for “which states stay in a region where a mutant can or cannot change a frequency-sync output,” but the model has no delay, no adaptive gated `B`, and no discrete engine step, so it does not settle M05/M06 or Wave B for the engine. No `D≤1/25`, no A3 stretch witness.
- Verdict: **needs adaptation** for Wave B / invariant-set language; **tangential** for A1’s composed delayed adaptive step and for H13. The invariant-set argument (Lyapunov `V=(1/(2K))(θ_i−θ_j)^2` and a boundary sign on `V̇`) is cheap in *idea* and uses only elementary calculus already in Mathlib v4.33.1, but porting it to the engine would be a new proof, not a transcription.


## Addendum 2026-12-04 (owner-supplied PDF): Schmidt–Papachristodoulou–Münz–Allgöwer, Automatica 48 (2012) 3008–3017, doi:10.1016/j.automatica.2012.08.013
Read directly from owner's copy (not committed; Elsevier licensed). 10-page article; `pdftotext -layout` with column crop, complete (pdfinfo 10 pages). Title: “Frequency synchronization and phase agreement in Kuramoto oscillator networks with delays.” Authors: Gerd S. Schmidt, Antonis Papachristodoulou, Ulrich Münz, Frank Allgöwer. Received 8 Oct 2010; revised 27 Apr 2012; accepted 29 Jun 2012; available 14 Sep 2012.
- Model (2), continuous-time *semi-delayed* Kuramoto (current own phase, delayed neighbor phases) on a directed graph: `θ̇_i(t) = ω_i + (K/d_i) Σ_k a_ki sin(θ_k(t−τ_ki) − θ_i(t))`, constant heterogeneous delays, `T=max τ_ki`. All-to-all special case is (11) with `d_i=N`. No inertia, no adaptive/plastic `k_ij`, no discrete step, no wrap, no capacity gate.
- Lemma 3.5 (the structural invariant-set lemma, for a more general RFDE (3)): if `g_ki>0`, if `y f_ki(y)>0` on `X\{0}` for an interval `X=[−γ,γ]`, and the graph has a spanning tree, then the history set `Ξ := C([−T,0], [−γ/2,γ/2]^N)` is *positively invariant* for (3) and the phase-agreement set `Θ_p` is attractive from all initial data in `Ξ`. Proof is an application of Haddock–Terjeki 1983, Theorem A.2 (invariant-set theorem for RFDEs, Appendix). This is the paper’s main tool.
- Theorem 5.1 (all-to-all (11)): let `Q={|x|≤π/2−δ}` for `δ∈(0,π/4)`, and assume (i) initial differences `θ_i(0)−θ_j(0)∈Q` and the rate bound `|θ̇_i(s)|≤K+ω_M` on the history, and (ii) `T < min{ arcsin(cos δ − (ω_max−ω_min)/K) / (2(ω_M+K)) , δ/(2(ω_M+K)) }`. Then frequencies synchronize: `θ̇_i−θ̇_j→0`. Implicit coupling requirement: `K>(ω_max−ω_min)/cos δ` so the arcsin argument is in range. Remark 5.3: in the undelayed case this reduces to the N-independent sufficient bound `K>(ω_max−ω_min)/cos δ` for positive invariance of `|θ_i−θ_j|≤π/2−δ`, which they claim is less conservative than Chopra–Spong Theorem 4.1 (that bound scales with N).
- Theorem 6.1 (general spanning-tree graph): if the self-consistency condition (9) `Ω=ω_i − (K/d_i) Σ_k a_ki sin(Ω τ_ki)` has a solution with `cos(Ω τ_ik)>0` for all edges, and initial histories satisfy `|ϕ_i(s)|≤γ/2` with `γ` from (31), then *phase agreement* `θ_i−θ_j→0` (possible for non-identical oscillators *only because delays are present*). Corollary 6.4 is the frequency-sync analogue with offsets `δ_i` and a tighter, harder-to-check region of attraction. Remark 6.2: existence of a solution of (9) is assumed, not generally settled.
- Gaps vs AIEF / Wave B: **flag for reachability/invariant sets, and for semi-delay.** Closest published semi-delay *frequency-sync / phase-agreement* result in this batch: an explicit positively invariant history set and a delay-dependent coupling/delay inequality (13). This is about attraction of locked sets from a *given* compact of histories, not about which engine states are reachable, and not about mutants changing outputs. No adaptive `B`, no `D≤1/25`, no discrete Halanay, no A3 stretch. Condition (13) is a *small-delay / large-K* restriction, not a contraction-rate formula.
- Verdict: **needs adaptation** as the best delayed-Kuramoto invariant-set statement in the batch; **not direct** for A1/A3/H13. Formalising Haddock–Terjeki + (13) in Lean at v4.33.1 is not cheap (RFDE theory is not in Mathlib). The *undelayed* bound (28) is elementary and closer to Chopra–Spong.


## Addendum 2026-12-04 (owner-supplied PDF): Lunze, J. Phys. A: Math. Theor. 44 (2011) 425102 (14pp), doi:10.1088/1751-8113/44/42/425102
Read directly from owner's copy (not committed; IOP licensed). 15-page IOP reprint including cover sheet; `pdftotext` complete (pdfinfo 15 pages). Title: “Complete synchronization of Kuramoto oscillators.” Author: Jan Lunze (Ruhr-University Bochum). Received 28 Jun 2011; final 22 Aug 2011; published 4 Oct 2011.
- **File mismatch vs the owner’s expected “Physica D 2011 complete sync with finite inertia via Gronwall.”** This PDF is *not* that paper (which would be a Choi–Ha–Yun or similar inertia/Gronwall work). It is a different 2011 paper, on a different notion of “complete synchronization,” with no inertia and no Gronwall estimate.
- Model (4): first-order phase oscillators `θ̇_i=ω_i+u_i`, coupling output `z_i=θ_i`, measured output `y_i=sin θ_i`. Static couplings are (5)–(6). “Complete synchronization” means (1) a common trajectory `y_i(t)=y_s(t)` for special initial data and (2) asymptotic `y_i→y_s` otherwise — *identical phases and frequencies*, not mere phase locking.
- Theorem 1: if N≥2 oscillators (4) can be completely synchronized by some *static* network (5)–(6), then they necessarily have a common natural frequency `ω̄`. Hence non-uniform oscillators need a more powerful (dynamic) coupling. Theorem 2 is a non-sync example for uniform oscillators from particular initial phases (constant phase differences (18)).
- The paper then inserts local integrator units `C_i` (dynamic couplings) to get “extended oscillators” (25). Lemma 3 / inequalities (28): `k_e>0`, `b_r>0`. Theorem 3: those extended oscillators are completely synchronized by the static network (6) for *almost all* initial states, and this holds *for every coupling strength* `k>0`. Lyapunov argument; no delay, no discrete step, no adaptive Kuramoto `B`, no `D≤1/25`.
- Gaps vs AIEF / Wave B: different object. The result is about redesigning the coupling law (adding integrators) so a common trajectory exists. It does not address inertia, delayed adaptive coupling, invariant sets of the *engine* map, or mutant reachability. No bearing on A1/A3 or Wave B beyond the vocabulary of “almost all initial states.”
- Verdict: **tangential.** Formalising it would not help A1/A3. The Physica D 2011 inertia-Gronwall paper is still missing from this file set.


## Addendum 2026-12-04 (owner-supplied PDF): Dörfler–Bullo, SIAM J. Appl. Dyn. Syst. 10(3) (2011) 1070–1099, doi:10.1137/10081530X
Read directly from owner's copy (not committed; SIAM licensed). 30-page article; `pdftotext -layout` complete (pdfinfo 30 pages). Title: “On the Critical Coupling for Kuramoto Oscillators.” Authors: Florian Dörfler and Francesco Bullo. Received 17 Nov 2010; accepted 29 Jun 2011; published electronically 20 Sep 2011.
- Model (1.1), continuous-time all-to-all first-order Kuramoto on the torus: `θ̇_i = ω_i − (K/n) Σ_j sin(θ_i−θ_j)`, `K>0`. (Equivalent mean-field form (1.2).) Section 5 also treats the *multirate* (inertia + first-order) model (1.3): `M_i θ̈_i + D_i θ̇_i = ω_i − (K/n)Σ sin(θ_i−θ_j)` for `i=1..m` and first-order `D_i θ̇_i=…` for the rest. No delay, no adaptive `B`, no discrete step, no gate.
- Phase cohesiveness (Section 2) is the paper’s analysis primitive: a solution is phase cohesive if there is `γ∈[0,π)` such that `θ(t)∈Δ̄(γ)` for all `t≥0` (all phases lie in some arc of length `γ`). Exponential *synchronization* means cohesiveness plus exponential frequency sync. Lemma 2.1 relates cohesiveness to the order-parameter magnitude: `θ∈Δ̄(γ)` ⇒ `r∈[cos(γ/2),1]`, and conversely a lower bound on the containing arc.
- Theorem 4.1 (the main result; first *explicit necessary and sufficient* condition for arbitrary compactly supported frequency distributions): the following are equivalent: (i) `K > K_critical := ω_max−ω_min`; (ii) there is `γ_max∈(π/2,π]` such that (1.1) synchronizes exponentially for *all* frequency distributions on `[ω_min,ω_max]` and all initial phases in `Δ(γ_max)`; (iii) there is `γ_min∈[0,π/2)` with a locally exponentially stable synchronized trajectory in `Δ̄(γ_min)` for all such distributions. When these hold, `sin(γ_min)=sin(γ_max)=K_critical/K`, and: (1) `Δ̄(γ)` is *positively invariant* for every `γ∈[γ_min,γ_max]`, and every trajectory starting in `Δ(γ_max)` approaches `Δ̄(γ_min)` asymptotically; (2) the asymptotic order-parameter magnitude satisfies `1≥ r_∞ ≥ cos(γ_min/2)`; (3) the sync frequency is `ω_avg` and, given cohesiveness in `Δ̄(γ)` with `γ<π/2`, the exponential frequency rate is no worse than `λ_fs=K cos(γ)`; (4) if all `ω_i` are equal, phases sync exponentially to the average phase at rate no worse than `λ_ps=K sinc(γ)`. The proof of invariance uses the nonsmooth Lyapunov function `V(ψ)=max_{i,j}|ψ_i−ψ_j|`. The authors note that (4.1) can equivalently be written `K>(ω_max−ω_min)/sin(γ)` and improves several sufficient bounds (including the N-dependent Chopra–Spong-type estimates reviewed in Section 3). For a *fixed* frequency list the bound is tight only in the worst case (bipolar); it may be conservative for a particular `ω`.
- Theorem 5.5 (multirate / inertia): with scaled frequencies `ω̃_i=ω_i−D_i ω_sync`, `ω_sync=(Σω_k)/(Σ D_k)`, exponential sync plus cohesiveness in some `Δ̄(γ_min)` is equivalent to `K>ω̃_max−ω̃_min`, and this *does not depend on the inertiae* `M_i`. Almost-global phase sync holds iff `ω_i=D_i s̄` for a common `s̄`. The authors are explicit that inertiae can still change transients, basins, and qualitative short-time behaviour, even though they do not move the locked equilibria or their local stability.
- Gaps vs AIEF / Wave B: **strongest invariant-set / cohesiveness flag in the batch.** Theorem 4.1(1) is an exact description of a nested family of compact positively invariant sets of phases, with a precise entrance set `Δ(γ_max)` and an ultimate set `Δ̄(γ_min)` controlled by the gap `K_c/K`. That is the right language for “which states stay in a region where an output (frequency lock / phase diameter) is forced,” and Example 2.2 even exhibits a separatrix on T² (the saddle at κ=1 is attractor *and* separatrix). It does *not* treat delayed or adaptive coupling, discrete engine steps, capacity gates, or mutants, and so does not settle M05/M06 reachability for `k≥2` or Wave B on engineInit orbits. No `D≤1/25`, no H13.
- Verdict: **needs adaptation** as the best published phase-cohesiveness / invariant-set theorem for first-order (and inertial) all-to-all Kuramoto; **tangential** for A1’s composed delayed adaptive discrete step. Formalising Theorem 4.1’s nonsmooth max-diameter Lyapunov function at Mathlib v4.33.1 is not trivial (torus geodesic, Filippov/nonsmooth invariance) but is closer to existing Mathlib (`LipschitzWith`, `toIcoMod`) than an RFDE argument.


## Addendum 2026-12-04 (owner-supplied PDF): Ha–Kim–Kim–Zhang, J. Math. Phys. 60, 051508 (2019), doi:10.1063/1.5051788
Read directly from owner's copy (not committed; AIP licensed). 22-page article; `pdftotext -layout` complete (pdfinfo 22 pages). Title: “Uniform-in-time transition from discrete to continuous dynamics in the Kuramoto synchronization.” Authors: Seung-Yeal Ha, Dohyun Kim, Jeongho Kim, and Xiongtao Zhang. Submitted 13 Aug 2018; accepted 17 Apr 2019; published 9 May 2019.
- Discrete model (1.3)/(2.2), first-order *forward Euler* all-to-all Kuramoto: `θ_i(n+1) = θ_i(n) + h ν_i + (hκ/N) Σ_j sin(θ_j(n)−θ_i(n))`, zero-mean phases, step `h=Δt>0`. Augmented second-order discrete model (1.4)/(2.3): `θ_i(n+1)=θ_i(n)+h ω_i(n)`, `ω_i(n+1)=ω_i(n)+(hκ/N) Σ cos(θ_j−θ_i)(ω_j−ω_i)`. The paper’s point is that (1.3) and (1.4) are *not* equivalent (the mismatch is O(h)), unlike the continuous pair (1.1)–(1.2). No delay, no adaptive/plastic coupling, no capacity gate, no modular wrap in the statement (they work throughout with a diameter `D_θ(0)` strictly less than `π` or `π/2`).
- Proposition 2.1 / Theorem 2.1 (citing Ref. 4): for identical oscillators, `0<hκ<1`, zero-mean phases and `D_θ(0)<π`, the diameter is nonincreasing and complete sync holds: `max_{i,j}|θ_i(n)−θ_j(n)|→0`.
- Theorem 3.1 (identical, main discrete+limit result): if `κ>0`, `D_ν=0`, zero-mean phases and `D_θ(0)<D_∞<π`, then there exists `h_0>0` such that for `0<h<h_0` one has the explicit envelope `‖Θ(n)‖ ≤ ‖Θ_0‖ exp(− n h κ sin(D_∞)/(2 D_∞))`, *and* the discrete trajectory converges to the continuous one uniformly in time: `lim_{h→0} sup_{n≥0} ‖Θ^h(n)−Θ(n)‖=0`. The constant `h_0` is existential in the theorem statement (not a single closed number).
- Theorem 3.2 (nonidentical): if `D_ν>0`, zero means, `D_θ(0)<D_∞<π/2`, and the step-size/coupling inequality in (3.6) involving `Λ(h,κ,D_∞) := κ sin(2D_∞)/D_∞ − 2h κ²` holds, then there exist `h_0,κ_0>0` such that for `0<h<h_0` and `κ>κ_0` one has `sup_n D_θ(n) ≤ D_∞` (an *invariant diameter set*) and `Θ(n)→Θ_∞` a phase-locked equilibrium in the sense of Definition 3.1, plus the same uniform-in-time discrete-to-continuous limit. Remark 3.2: for `h=O(1/κ²)` the inequality can be arranged for large `κ` and small `D_θ(0)`. Theorem 3.3 is the analogous statement for the augmented model (1.4), with frequency envelope `‖Ω(n)‖ ≤ ‖Ω_0‖ exp(− n h κ cos(D_∞)/2)` and invariant `D_θ(n)≤D_∞`.
- Gaps vs AIEF / Wave B: **best discrete-time paper in this seven-file batch**, and a diameter invariant-set flag (`D_θ(n)≤D_∞`). The envelopes are explicit geometric rates in the step index `n`, which is the right *shape* for a discrete contraction, but the model is delay-free all-to-all Euler Kuramoto with well-prepared data inside a half-circle, not the composed engine step with wrap, delay, gated adaptive `B`, or `D≤1/25`. The constants `h_0,κ_0` are not a universal `η=1/25`. Uniform-in-time consistency as `h→0` does not by itself give a Lean proof of the engine’s composed map.
- Verdict: **needs adaptation** for A1-style discrete envelopes and for a diameter invariant set; **not direct** for H13/H9b or A3. Formalising the identical-oscillator case (Theorem 3.1) at Mathlib v4.33.1 is closer to cheap than the delayed papers (finite-dimensional recurrence + a sine lower bound on a compact arc), but still a new proof, and the nonidentical (3.6) inequality is messy to transcribe faithfully.


## Addendum 2026-12-04 (owner-supplied PDF): Hsia–Jung–Kwon, J. Differential Equations 267 (2019) 742–775, doi:10.1016/j.jde.2019.01.024
Read directly from owner's copy (not committed; Elsevier licensed). 34-page article; `pdftotext -layout` complete (pdfinfo 34 pages). Title: “On the synchronization theory of Kuramoto oscillators under the effect of inertia.” Authors: Chun-Hsiung Hsia, Chang-Yeol Jung, and Bongsuk Kwon. Received 3 Feb 2018; revised 22 Oct 2018; available online 31 Jan 2019. (The PDF metadata lists only the first author; the title page lists all three.)
- Model (1.2)/(2.1), continuous-time second-order all-to-all Kuramoto with *uniform* inertia: `m θ̈_i + θ̇_i = ω_i + (K/N) Σ_j sin(θ_j−θ_i)`, `m>0`. Frequency sync (Def. 1) is `θ̇_i(t)→ω` for all i; phase sync (Def. 2) is `θ_i−θ_j → 2k_{ij}π`. Diameter (Def. 3): `D(Θ(t)) := max_{i,j}(θ_i(t)−θ_j(t))`. No delay, no adaptive coupling, no discrete step, no gate. The authors note that `D` need not be C¹ because of collisions, and they work with one-sided derivative estimates at collision times (Remark 3) rather than a single second-order diameter ODE.
- Theorem 1.1 (frequency sync, general N): fix an integer `M>N/2` and angles `0<β<α` with `2β+α<π` such that the trigonometric combination `κ` in (1.6) is positive. Choose `0<μ≤κ` and `λ>μ+2`. If the inertia-coupling product is small enough, `mK ≤ β / √[4(λ+μ+2) ln((λ+2μ+2)/μ)]` (layout of (1.8) as printed), and the frequency spread satisfies `D(ω)<μ K`, then *every* solution of (1.2) whose *majority* block of `M` oscillators starts with `D(Θ_M(0)) ≤ π−α−β` and `D(Θ̇_M(0))<λ K` achieves complete frequency synchronization. No constraint is imposed on the remaining `N−M` initial phases: “the initial concentration of the majority can drive the synchronization.” A necessary obstruction is recalled: if `D(ω)>2K` then (1.2) cannot synchronize.
- Theorem 1.2 (identical oscillators, phase sync): `D(ω)=0`, a similar small-`mK` bound (1.14), and the *full* initial diameter `D(Θ(0))≤π−α−β` with `D(Θ̇(0))<λ K`, imply complete phase synchronization. Lemma 7 (invoked in the discussion of (1.18)): uniform boundedness `sup_t D(Θ(t))<∞` already implies complete frequency synchronization.
- Theorem 1.3 (the three-oscillator global result): for `N=3`, set `λ_3 := max_{η∈(0,2π/5]} (9/10) sin(η/16) cos(11η/16)`, attained at `η_3=2π/5`, with `λ_3≈0.0458596`. If `mK` is at most the explicit (messy) combination (1.27) `≈0.0319` and `D(ω)<λ_3 K ≈ 0.0458596 K`, then *for any* initial phase and velocity the unique smooth solution of (1.2) achieves complete frequency synchronization. The authors call this the first global frequency-sync theorem for *non-identical* three-oscillator second-order Kuramoto; they also say the threshold (1.28) is not optimal (a numerical counter-example to sharpness is given later). They explicitly leave open global frequency sync for general N, “even for the first-order model `m=0`.”
- Gaps vs AIEF / Wave B: **flag for invariant-set / basin language, and for the 3-oscillator global result.** Theorem 1.3 says that under a small-inertia / small-detuning gate the *entire* continuous state space is the basin of frequency lock — there are no exceptional initial data. That is the cleanest “all states are good” statement in the batch, and A3 is also a 3-node question, but the models do not match (inertia vs delayed adaptive discrete engine, no mutants, no reachability of a particular stretch). Theorem 1.1’s “majority on an arc, the rest free” is a partial-data basin, not an engine-orbit characterization. No `D≤1/25`, no H13, no discrete step.
- Verdict: **needs adaptation** only as conceptual prior art for 3-node global basins and diameter arguments under inertia; **tangential** for A1’s composed delayed discrete step. Formalising Theorem 1.3 at Mathlib v4.33.1 is not cheap (second-order collisions, a max over a trigonometric family, many lemmas).

## Batch ranking (seven PDFs, 2026-12-04)

Seven distinct complete papers; no duplicates; none truncated. One mismatch: the file expected to be the Physica D 2011 inertia-Gronwall paper is instead Lunze, J. Phys. A 44 (2011) 425102 (dynamic integrator couplings). That Physica D paper is still missing.

Top items in this batch:
1. **Dörfler–Bullo, SIADS 2011, Theorem 4.1** — first explicit necessary-and-sufficient critical coupling `K>ω_max−ω_min` for arbitrary compactly supported frequencies, with a nested family of positively invariant phase-cohesiveness sets `Δ̄(γ)` (`γ∈[γ_min,γ_max]`, `sin γ = K_c/K`) and an entrance set `Δ(γ_max)`. Best invariant-set / Wave B language in the batch; also strictly improves the N-dependent Chopra–Spong invariant-set bound.
2. **Schmidt et al., Automatica 2012, Lemma 3.5 and Theorem 5.1** — semi-delayed Kuramoto (current own phase, delayed neighbors: the same delay placement as the engine), an explicit positively invariant history set `Ξ=C([−T,0],[−γ/2,γ/2]^N)` via Haddock–Terjeki, and a delay-dependent coupling inequality (13). Best delayed paper in the batch.

Close behind, for different reasons: **Ha–Kim–Kim–Zhang, JMP 2019** is the only discrete Euler–Kuramoto result here (step-size restrictions, explicit geometric envelopes, invariant diameter `D_θ(n)≤D_∞`, uniform-in-time discrete-to-continuous limit) and is the most A1-shaped item in *this* file set; **Liu–Wu, JMAA 2016** is the only plastic/Hebbian+delay paper, but only local linearization and a conditional initial-history criterion (13); **Hsia–Jung–Kwon, JDE 2019, Theorem 1.3** is a genuine 3-oscillator *global* frequency-sync theorem under a small `mK` and `D(ω)/K` gate.

Chopra–Spong 2009 is subsumed by Dörfler–Bullo (and by Schmidt’s undelayed bound (28)) except as the source of the exponential rate `K sin ε`. Lunze 2011 is tangential.

**A1 / A3 conclusions are unchanged.** `D≤1/25` remains a composition fact (`R∈[0,1]` into `D=(η+μ)R−μ`), not a literature bound. No paper here supplies a discrete delayed adaptive Halanay estimate, a wrap-folded engine step, a capacity-gate argument, or an A3-style reachable H16 stretch on a 3-node delayed adaptive network. The earlier pair (Liz–Ferreiro 2002 for H13; Dong–Ha–Kim 2020 Lemma 5.1 / Prop. 5.2 for windowMax-style envelopes) still stands.

**Wave B is not settled, but the toolkit is sharper.** Nothing in this batch characterizes reachable engine states, engineInit orbits, or states at which a mutant changes outputs (M09 / M05–M06 for `k≥2` remain open). What *does* transfer as language: Dörfler–Bullo’s nested cohesiveness sets and the T² separatrix in their Example 2.2; Schmidt’s invariant delayed history set and self-consistency (9); Liu’s linearized initial-history identities (13) (use cautiously — not engine reachability); Hsia 1.3’s “entire state space is the basin” for a different 3-node model; Ha 3.2’s discrete diameter invariant set. None of those replace a reachability argument for the engine map.


---

## Correction notes 2026-12-04 22:20 GMT (add-only; applies Lead Auditor review marks; earlier text above is not rewritten)

**C1. DiscreteGronwall at the pin: VERIFIED (supersedes "UNVERIFIED at the pin this run" at L29).** Checked locally, this run: `/workspace/AIEFS_c016/lean/AIEFGateCore/.lake/packages/mathlib`, `git rev-parse HEAD` = `0df444a360eaa60ab8c11dca51a86af692955474`. File `Mathlib/Analysis/ODE/DiscreteGronwall.lean` present, 95 lines, sha256 prefix `d0e82c6901f418bc`. `theorem discrete_gronwall_prod_general` at L44, `theorem discrete_gronwall` at L73, `theorem discrete_gronwall_Ico` at L90. This matches the Lead's citation and the raw-URL check already recorded in section 13 (L203–205).

**C2. Dong–Ha–Kim 2020 provenance.** Section "Dong–Ha–Kim 2020" (L161) and section 15 (L226) say the paper was not fetched. That was true at the time. Later the same day the owner supplied a working PDF, and the addendum at L260 was written from it. The extracted text of that copy is at `/tmp/dhk.txt` on the box (pdftotext; first line "SIAM J. APPLIED DYNAMICAL SYSTEMS … Vol. 19, No. 1, pp. 304--328"). It is **not** in `/workspace/shared_lit_scan/`, and the PDF itself is no longer on disk. In that text:
- Lemma 5.1 is at extract line 1070, between the page headers for journal pp. 319 and 321, so **journal p. 319–320**. It opens: "Lemma 5.1. Suppose that coupling strength κ and time step h satisfy … 0 < h < N/(n∞κ)". VERIFIED.
- Proposition 5.2 is at extract line 1397, between the headers for pp. 323 and 325, so **journal p. 323–324**. It opens: "Proposition 5.2. Suppose that time step h and coupling strength κ satisfy 0 < hκ < N/n∞ … sup D_τ(Θ[n]) ≤ d̄∞ < π/2". The block-contraction bound D(W[n]) ≤ δ^{⌊n/(γ_g(2τ+η))⌋} D(W[0]) is VERIFIED. The δ formula in the L260 addendum is my transcription of a garbled layout and is **UNVERIFIED character by character**.
- **"δ≈1" is my own assessment, not a quote from the paper.** It follows from δ = 1 − (small)^{γ_g}·(…)/2. Treat it as an inference. The paper gives no numerical value.
- Scope: Dong–Ha–Kim is supporting reasoning only, for A1's `D ≤ 1/25` being a composition fact (R∈[0,1] ⇒ D=(η+μ)R−μ ≤ η = 1/25). **It must never be cited as the source of that bound.**

**C3. Hsia–Jung–Kwon JDE 2019 Thm 1.3 is a reading pointer only (no plan item). Verdict: MISMATCH.** A3 (DIRECTION-19, audit-inbox `Arena_Researcher_06020041/Lead Direction/2026-11-28_DIRECTION-19.md` L17–25) asks for an exact-rational Fin 3 pair of **coupling-weight states B** (edges (01,02,12) = (137/220, 1/330, 7/660), R = (17/50, 3/20, 73/100), rows ≤ cap = 19/30, dt = 1/100, γ = 3/200, D=(η+μ)R−μ) on which the one-step **discrete adaptive gated map** `B ↦ stepM p D B` is not an ℓ1 contraction. Hsia Thm 1.3 (from the extract `batch3/hsia_t13.txt` and the addendum at L372) covers continuous-time, second-order (inertia m>0), first-harmonic sin coupling with fixed scalar K. It uses **non-identical** frequencies with D(ω) < λ₃K, has no delay, no adaptive coupling and no gate, and its conclusion is global frequency sync of phases. The only shared feature is N=3. Its object (phases), time (continuous), coupling (fixed) and conclusion (convergence vs. our non-contraction) all differ. Do not link it as support for A3. A3 stays a constructive Lean witness.

**C4. Halanay in Lean: wording changed.** Replace "no Halanay formalisation exists anywhere / H13 is novel" (section 7, L96–103, and the summary) with: **none found in our searches as of 2026-12-04 GMT; UNVERIFIED.** Make no novelty claim in any repo text or ledger. Searches actually run:
- Earlier this run (~11:55 GMT, section 7): GitHub code search `Halanay language:Lean` via the GitHub connector, run twice, 0 Lean hits. One web search, "Halanay inequality Lean formalization OR mathlib", found no Lean hit. Mathlib master tree as browsed for sources 1–3.
- Re-run 22:15–22:20 GMT: `gh search code Halanay --language Lean` returned no results. `gh search code Halanay --repo leanprover-community/mathlib4` returned no results. `gh api search/code?q=halanay+language:Lean` returned total_count 0. A local `rg -il halanay` over `Mathlib/` at pin 0df444a found no files. A web search for "Halanay inequality Lean zulip leanprover" turned up no Zulip-archive thread on Halanay (only unrelated threads). Reservoir: fetching `reservoir.lean-lang.org/packages?q=halanay` returned the generic package list, so the query was apparently not applied. **Reservoir is therefore NOT effectively searched (INCONCLUSIVE).**
- Not searched: Zulip directly (only the web index of the public archive), GitLab, and other forges. GitHub code search indexes only default branches of some repos.

**C5. Plan status of background papers.** Liu–Wu 2016, Liz–Ferreiro 2002, Chopra–Spong 2009, Ha–Kim–Kim–Zhang 2019, Zhu–Zhang 2024, Gupta 2017 and Gupta–Campa–Ruffo 2014 are **background only, not plan items**. They stay in this scan. Liz–Ferreiro 2002 and Mohamad–Gopalsamy 2000 are noted as "sharper H13 if ever needed". Plan candidates are limited to Schmidt 2012 and Dörfler–Bullo 2011, which are the model for the draft H18 in `2026-12-04_H18_draft.md`, pending Lead review and the owner's decision.

**C6. Next-pass reading list (low priority, within the usage rule):**
1. Zhang–Xiao 2024 (PDF present: `shared_lit_scan/zhang_xiao_2024.pdf`; not yet read).
2. Agarwal–Kim–Sen, J. Inequal. Appl. 2009, 535849 (fetch failed earlier).
3. Baker–Tang (Halanay discretisations; no fetchable copy found).
4. Lunze, Physica D 2011 (the inertia/Grönwall paper; **missing**, since the file supplied was Lunze J. Phys. A 44 (2011) 425102 instead).
