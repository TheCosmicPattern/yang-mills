# Yang–Mills — Color-Free Sweep Coercivity, Commutator Confinement & Lattice Gap

> **Navigation:** [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) › [Scene Atlas: Crossing scales](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-does-the-argument-still-have-to-cross-scales) › **`yang-mills`** · [`SCENE.md`](SCENE.md) · [Worked Example](examples/worked_run.py) · [Open Statements](OPEN_STATEMENTS.md) · Peers: [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction) · [`dossiers`](https://github.com/TheCosmicPattern/dossiers) · [`notes`](https://github.com/TheCosmicPattern/notes) · [`navier-stokes`](https://github.com/TheCosmicPattern/navier-stokes)

**A classically flat direction can have a confining transverse quantum interaction when field directions fail to commute — the difference lives in the relation among directions, not the count of fields.** Commutation and its failure distinguish the admitted interactions; a finite-chart gap does not determine the continuum gap without the corresponding scale relations. This investigation studies color-count-free projection-sweep coercivity, reduced $SU(N)$ commutator models contrasted directly against 4D $U(1)$ Maxwell collapse, and volume-uniform strong-coupling lattice estimates — pairing a pure-`Init` Lean 4 kernel, exact matrix/spectral checks, and an `amsart` manuscript while keeping the physical continuum mass gap explicitly isolated in [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md).

---

## Outstanding Findings

Every theorem below is verified by Lean 4 and exact matrix/spectral checks (`./verify_all.sh`); the non-perturbative continuum block-RG mass gap remains explicitly open:

| Finding | Bottom-Line Verified Result | Verification | Source |
|---|---|---|---|
| **Color-Count-Free Sweep Coercivity (`Thm 1`)** | Any $r$-color orthogonal projection sweep $S = P_r \cdots P_1$ with $\lVert S\rVert \le q < 1$ on $P_0^\perp$ satisfies $\sum_{c=1}^r \lVert(I - P_c)f\rVert^2 \ge \frac{1-q}{1+q}\lVert f\rVert^2$ — **removing the exponential `3/(4^r − 1)` penalty completely**. | Lean 4 (`color_free_sweep_margin`) + `YM1` | [`arxiv_submission/YangMills_Residual.tex`](arxiv_submission/YangMills_Residual.tex) · [`lean/YangMillsKernel/SweepAndCommutator.lean`](lean/YangMillsKernel/SweepAndCommutator.lean) |
| **Non-Abelian Confinement vs. $U(1)$ Collapse (`Thm 2, 5, Prop 4`)** | BCH commutator valleys confine every $SU(N)$ uniformly (slope $\sqrt{N(N-1)}$: **`4` modes / `2√2`** in $SU(2)$; **`12` modes / `4√2`** and `8` / `2√6` in $SU(3)$; two-channel gap $E_0 \ge \lvert a_1'\rvert > 1$, Hermite spacing `1.270439`), while 4D $U(1)$ Maxwell collapses to **`0` modes, slope `0`, $q_n \to 1$**. | Lean 4 (`su2_cartan_valley_positive`, `weyl_cone_entry_nonneg`) + `YM2–YM4, YM6` | [`examples/worked_run.py`](examples/worked_run.py) |
| **4D Strong-Coupling Wilson Gap & YM5 Sweep-Gap Trichotomy (`Thm 3`)** | For $0 < \beta < 1/18$, plaquette action bounds give sweep contraction $\lVert S - P_0\rVert_2 \le 18\beta$ and reflection-positive transfer gap $\ge -\log(18\beta)/a$; on the 3-link parity sweep (`YM5`), uniform, unequal, and missing-link updates yield exact gaps **`1/3`**, **`1/6`**, and **`0`** while keeping total refresh rate fixed at `1`. | Lean 4 (`lattice_4d_incidence_degree`, `ym_three_link_sweep_gap_trichotomy`) + `YM5` | [`explore/verification/verify_yang_mills_commutator_and_sweep.py`](explore/verification/verify_yang_mills_commutator_and_sweep.py) |
| **Weyl–Casimir Packing & Holonomy Disks (`Thm 6–7`)** | Proves exact Weyl–Casimir packing $2\mathcal{S}_{\mathrm{Weyl}}(X) = N\lVert X\rVert^2$, polarized 6-cube Bianchi zero-hallucination closure (`polarized_bianchi_6cube_zero_hallucination`), an exact disk-intersection criterion for unread 4-contact loops, and conditional RG transmutation $m_{\mathrm{phys}} \ge (\log 2)e^{1/(36c_N)}\Lambda_{\mathrm{YM}}$. | Lean 4 (`suN_weyl_casimir_packing_identity`, `polarized_bianchi_6cube_zero_hallucination`, `rg_scaled_contraction_bound`) + `YM7` | [`SCENE.md`](SCENE.md#exact-completion-and-least-rank-of-a-four-contact-loop) · [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) |

**Finite Gram & Wilson-word bridge:** In [`SCENE.md`](SCENE.md), [the nonuniform plaquette phase region](SCENE.md#the-nonuniform-plaquette-exact-admissible-holonomy-region) governs zero opposite contacts, [unread opposite contacts](SCENE.md#exact-completion-and-least-rank-of-a-four-contact-loop) obey an exact disk-intersection criterion with least realization dimension, and [closed Wilson words](SCENE.md#what-do-local-wilson-actions-discern-about-closed-words) admit a joint plaquette-action bound for certified fillings even where periodic flat connections carry nontrivial winding holonomy. The continuum problem still requires the [uniform mass-form bound and reconstruction limits](OPEN_STATEMENTS.md).

```bash
python3 -B examples/worked_run.py    # < 0.1s concrete tour + U(1) failing twin
./verify_all.sh                      # Lean 4, exact matrix/spectral checks, manifest, PDF & theorem ledger
```

[Work a small example](examples/worked_run.py) · [Paper](arxiv_submission/YangMills_Residual.tex) · [Review, corrections and reports](FOR_REVIEWERS.md) · [Open statements](OPEN_STATEMENTS.md)

---

<a id="1-the-four-unconditional-pillars"></a>

## 1. Formal Equations & Failing Twins

1. **Color-count-free sweep coercivity (`Theorem 1`):**
   $$\sum_{c=1}^r \|(I - P_c) f\|^2 \;\ge\; \frac{1 - q}{1 + q}\,\|f\|^2, \qquad f = \sum_{n \ge 0} S^n (I - S) f,$$
   leaving the explicit physical-clock margin $\liminf (\omega/a)\frac{1-q}{1+q}$.
2. **Cartan commutator valleys & two-channel gap (`Theorem 2`):** The Law-2 Baker–Campbell–Hausdorff defect $\mathcal{K}_{\mathrm{BCH}}(X,Y) = [X,Y]+O(3)$ turns every flat Cartan valley $A_1 = rH$ into transverse oscillators with slope $V_{\mathrm{eff}}(r) \ge \sum_\alpha |\alpha(H)|\,|r|$ — twice the positive-root sum of Theorem 5 on $SU(3)$ rays $(1,0,-1)$ and $(1,1,-2)$ — while on $H = p_x^2 + p_y^2 + x^2 y^2$, operator splitting gives $E_0 \ge |a_1'| > 1$ with compact resolvent and 18-state Hermite spacing `1.270439` (`YM3`).
3. **Strong-coupling reflection positivity (`Theorem 3`):** Time-reflection positivity converts $\|S - P_0\|_2 \le 18\beta$ into the $-\log(18\beta)/a$ transfer gap; failing twin `YM5` constructs a bounded action with a negative transfer quadratic form to pin exactly where the Wilson hypothesis enters.
4. **4D noncompact $U(1)$ Maxwell failing twin (`Proposition 4`):** Transverse mode $\ell_b = \cos(2\pi x_1/n)$ forces $q_n \ge (1 - B_n)/(1 + B_n) \to 1$ with $B_n = \frac{4}{6}\sin^2(\pi/n)$, confirming gap `0` in the abelian twin.

---

## 2. Theorem Ledger & Standing

| Label | Result | Standing | Machine Check |
| :--- | :--- | :--- | :--- |
| `thm:ym_sweep` | Color-free projection sweep coercivity $\frac{1-q}{1+q}$ & Neumann decoder | **unconditional** | Lean 4 (`color_free_sweep_margin`) + `YM1` |
| `thm:ym_bch_gap` | Cartan transverse bound and two-channel gap ($SU(2)/SU(3)$ vs. $U(1)$ collapse) | **unconditional** | Lean 4 (`su2_cartan_valley_positive`, `commutator_valley_split`) + `YM2`–`YM3` |
| `thm:ym_strong` | 4D strong-coupling Wilson contraction ($\beta < 1/18$), clustering & RP gap | **unconditional** | Lean 4 (`lattice_4d_incidence_degree`) + `YM5` |
| `prop:ym_maxwell` | 4D noncompact $U(1)$ Maxwell transverse-mode failing twin ($q_n \to 1$) | **unconditional** | `YM4` |
| `thm:ym_weyl_sachs_rg` | Universal all-$SU(N)$ Cartan-sphere confinement ($\sqrt{N(N-1)}$), $C_4$ Sachs lift, & RG cocycle | **unconditional** | Lean 4 (`weyl_cone_entry_nonneg`, `sachs_c4_curvature_lift`) + `YM6` |
| `thm:ym_ten_interrogative_eversion` | Weyl-Casimir packing $2\mathcal{S}_{\mathrm{Weyl}}(X) = N\|X\|^2$, $3$-cube Bianchi $O_{\mathbf{q}}$ minimal packing & polarized zero-hallucination closure, & transfer Schur pencil | **unconditional** | Lean 4 (`suN_weyl_casimir_packing_identity`, `bianchi_6cube_parity_uniqueness`, `polarized_bianchi_6cube_zero_hallucination`) + `YM7` |
| `thm:ym_rg_dimensional_transmutation` | Blocked-time gap assuming the Wilson estimate and dense centered transfer convergence ($m_{\mathrm{phys}} \ge (\log 2)e^{1/(36c_N)}\Lambda_{\mathrm{YM}}$, with the stated spacing law) | **conditional** | Lean proves the scaled contraction bound (`rg_scaled_contraction_bound`). YM7 checks cancellation at the chosen scale. The flow estimate remains a hypothesis. |
| `open:ym_endpoint` | Non-perturbative block-RG flow carrying $4$D $SU(N)$ to $\beta_{\mathrm{eff}} \le 1/36$ with OS Schwinger limits & Mosco convergence | **open** | Explicitly isolated (`LTX-0` enforced) |

---

## 3. Navigation & Peer Repositories

- **Manuscript & Review:** [`arxiv_submission/YangMills_Residual.tex`](arxiv_submission/YangMills_Residual.tex) · [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md) · [`SCENE.md`](SCENE.md) · [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md)
- **Lean 4 & Verifier:** [`lean/YangMillsKernel/SweepAndCommutator.lean`](lean/YangMillsKernel/SweepAndCommutator.lean) · [`verify_yang_mills_commutator_and_sweep.py`](explore/verification/verify_yang_mills_commutator_and_sweep.py)
- **Peers across [`TheCosmicPattern`](https://github.com/TheCosmicPattern):** Shares the Law-2 commutator cocycle, unread Gram-contact geometry, and the `190`-theorem bare-`Init` Lean 4 core (pinned via [`lean/lakefile.toml`](lean/lakefile.toml) and verified in [`lean/Main.lean`](lean/Main.lean), including `stereoscopic_sum_diff_coboundary_and_local_shift_separation` and `binary_power_radices_trapped_on_plane_A_vs_decimal_exchange` — the shared evaluation-order principle where collapsing non-commuting directions into abelian or same-plane readouts hides transverse confinement and plane-exchanging motion — mapped in [`CROSS_KERNEL_MAP.md`](https://github.com/TheCosmicPattern/relational-distinction/blob/main/lean/CROSS_KERNEL_MAP.md)) with [`relational-distinction`](https://github.com/TheCosmicPattern/relational-distinction), and connects non-abelian holonomy to [`dossiers`](https://github.com/TheCosmicPattern/dossiers) & [`notes`](https://github.com/TheCosmicPattern/notes) (`E3` $\mathrm{SO}(3,\mathbb{Q})$ loops).

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-does-the-argument-still-have-to-cross-scales) · [Workshop Root (`TheCosmicPattern`)](https://github.com/TheCosmicPattern/TheCosmicPattern)
