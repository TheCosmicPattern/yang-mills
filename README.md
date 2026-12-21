# Yang–Mills — Color-Free Sweep Coercivity, Commutator Confinement & Lattice Gap

**Color-count-free projection-sweep coercivity `(1 − q)/(1 + q)` eliminates the exponential `3/(4^r − 1)` color penalty completely, while Baker–Campbell–Hausdorff commutators turn classically flat Cartan directions into confining transverse oscillators across every $SU(N)$ — collapsing to `0` transverse modes and gap `0` in 4D $U(1)$ Maxwell.** This repository pairs a pure-`Init` Lean 4 kernel, exact matrix/spectral checks, and an `amsart` manuscript covering sweep coercivity, commutator confinement, and 4D strong-coupling Wilson gaps — while keeping the continuum block-RG mass gap explicitly isolated in [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md).

## Headline Findings

Every theorem below is verified by Lean 4 and exact matrix/spectral checks (`./verify_all.sh`); the non-perturbative continuum mass gap remains explicitly open.

| Finding | Bottom-Line Result | Verification | Source |
|---|---|---|---|
| **Color-Count-Free Sweep Coercivity (`Thm 1`)** | Any $r$-color orthogonal projection sweep $S = P_r \cdots P_1$ with $\lVert S\rVert \le q < 1$ on $P_0^\perp$ satisfies $\sum_{c=1}^r \lVert(I - P_c)f\rVert^2 \ge \frac{1-q}{1+q}\lVert f\rVert^2$ — **removing the exponential `3/(4^r − 1)` penalty entirely**. | Lean 4 (`color_free_sweep_margin`) + `YM1` | [`arxiv_submission/YangMills_Residual.tex`](arxiv_submission/YangMills_Residual.tex) · [`lean/YangMillsKernel/SweepAndCommutator.lean`](lean/YangMillsKernel/SweepAndCommutator.lean) |
| **Non-Abelian Confinement vs. $U(1)$ Collapse (`Thm 2, 5, Prop 4`)** | BCH commutator valleys confine every $SU(N)$ uniformly (slope $\sqrt{N(N-1)}$: **`4` modes / `2√2`** in $SU(2)$; **`12` modes / `4√2`** and `8` / `2√6` in $SU(3)$; two-channel gap $E_0 \ge \lvert a_1'\rvert > 1$, Hermite spacing `1.270439`), while 4D $U(1)$ Maxwell gives **`0` modes, slope `0`, $q_n \to 1$**. | Lean 4 (`su2_cartan_valley_positive`, `weyl_cone_entry_nonneg`) + `YM2–YM4, YM6` | [`examples/worked_run.py`](examples/worked_run.py) |
| **4D Strong-Coupling Wilson Gap (`Thm 3`)** | For $0 < \beta < 1/18$, plaquette action bounds give sweep contraction $\lVert S - P_0\rVert_2 \le 18\beta$ and reflection-positive transfer gap $\ge -\log(18\beta)/a$ (with explicit failing twin `YM5` isolating where Wilson reflection positivity enters). | Lean 4 (`lattice_4d_incidence_degree`) + `YM5` | [`explore/verification/verify_yang_mills_commutator_and_sweep.py`](explore/verification/verify_yang_mills_commutator_and_sweep.py) |
| **Weyl–Casimir Packing & Holonomy Disks (`Thm 6–7`)** | Proves exact Weyl–Casimir packing $2\mathcal{S}_{\mathrm{Weyl}}(X) = N\lVert X\rVert^2$, 3-cube Bianchi minimal packing, an exact disk-intersection criterion for unread 4-contact loops, and conditional RG transmutation $m_{\mathrm{phys}} \ge (\log 2)e^{1/(36c_N)}\Lambda_{\mathrm{YM}}$. | Lean 4 (`suN_weyl_casimir_packing_identity`, `rg_scaled_contraction_bound`) + `YM7` | [`SCENE.md`](SCENE.md#exact-completion-and-least-rank-of-a-four-contact-loop) · [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md) |

**A classically flat direction can have a confining transverse quantum interaction.** In a reduced nonabelian model, commutators create transverse oscillators; the corresponding abelian model has no such confinement. The difference is a relation among field directions, not a count of the fields.

This investigation studies projection-sweep coercivity, reduced commutator models, and volume-uniform strong-coupling lattice estimates. Their assumptions and the abelian comparison are explicit. In the finite Gram scene, [the exact nonuniform phase region](SCENE.md#the-nonuniform-plaquette-exact-admissible-holonomy-region) applies to zero opposite contacts, while [unread opposite contacts](SCENE.md#exact-completion-and-least-rank-of-a-four-contact-loop) admit an exact disk-intersection criterion and least realization dimension. [The actual Wilson words](SCENE.md#what-do-local-wilson-actions-discern-about-closed-words) have a joint plaquette-action cost bound for certified fillings, while a periodic flat configuration can have nontrivial winding holonomy. The physical continuum question requires a [uniform mass-form bound and the specified reconstruction limits](OPEN_STATEMENTS.md).

[Work a small example](examples/worked_run.py) · [Paper](arxiv_submission/YangMills_Residual.tex) · [Review, corrections and reports](FOR_REVIEWERS.md) · [Open statements](OPEN_STATEMENTS.md)

Verify: `./verify_all.sh` (Lean 4, exact matrix and spectral checks, manifest, PDF and theorem ledger).

<a id="1-the-four-unconditional-pillars"></a>

## 1. Results and examples

1. **Color-count-free sweep coercivity (`Theorem 1`):** For any $r$-color orthogonal projection sweep $S = P_r \cdots P_1$ with $\|S\| \le q < 1$ on $P_0^\perp$,
   $$\sum_{c=1}^r \|(I - P_c) f\|^2 \;\ge\; \frac{1 - q}{1 + q}\,\|f\|^2, \qquad f = \sum_{n \ge 0} S^n (I - S) f$$
   — removing the exponential $3/(4^r - 1)$ penalty completely and leaving the explicit physical-clock margin $\liminf (\omega/a)\frac{1-q}{1+q}$.
2. **Cartan transverse bound and two-channel gap vs. $U(1)$ collapse (`Theorem 2`):** The `Law 2` Baker–Campbell–Hausdorff defect $\mathcal{K}_{\mathrm{BCH}}(X,Y) = [X,Y]+O(3)$ turns every classical flat Cartan valley $A_1 = rH$ into transverse confining oscillators with slope $V_{\mathrm{eff}}(r) \ge \sum_\alpha |\alpha(H)|\,|r|$:
   - **$U(1)$ (failing twin):** $0$ transverse modes, slope $= 0$, continuous spectrum $[0, \infty)$, mass gap $= 0$;
   - **$SU(2)$:** $4$ transverse modes, slope $= 2\sqrt{2}$;
   - **$SU(3)$:** on the normalized diagonal $(1,0,-1)$ there are $12$ modes with slope $4\sqrt2$. On $(1,1,-2)$ there are $8$ with slope $2\sqrt6$. Each ray gives twice the positive-root sum of Theorem 5.
   On the two-channel slice $H=p_x^2+p_y^2+x^2y^2$, operator splitting gives $E_0\ge |a_1'|>1$. Compact resolvent and ground-state uniqueness give a positive gap. With 18 Hermite states on each axis, YM3 estimates the spacing at 1.270439.
3. **Strong coupling on the lattice (Theorem 3).** For $0<\beta<1/18$, the bound on the plaquette action gives sweep contraction $\|S-P_0\|_2\le18\beta$ and exponential correlation decay. For the Wilson action, time-reflection positivity turns this decay into a transfer gap of at least $-\log(18\beta)/a$. The YM5 example has a bounded action and a negative transfer quadratic form, showing where the Wilson hypothesis enters.
4. **Exact 4D noncompact $U(1)$ Maxwell failing twin (`Proposition 4`):** Transverse mode $\ell_b = \cos(2\pi x_1/n)$ forces $q_n \ge (1 - B_n)/(1 + B_n) \to 1$ ($B_n = \frac{4}{6}\sin^2(\pi/n)$).

```bash
python3 -B examples/worked_run.py    # < 0.1s concrete tour + U(1) failing twin
./verify_all.sh                      # full 5-stage verification gate
```

---

## 2. Theorem Ledger & Standing

| Label | Result | Standing | Machine Check |
| :--- | :--- | :--- | :--- |
| `thm:ym_sweep` | Color-free projection sweep coercivity $\frac{1-q}{1+q}$ & Neumann decoder | **unconditional** | Lean 4 (`color_free_sweep_margin`) + `YM1` |
| `thm:ym_bch_gap` | Cartan transverse bound and two-channel gap ($SU(2)/SU(3)$ vs. $U(1)$ collapse) | **unconditional** | Lean 4 (`su2_cartan_valley_positive`, `commutator_valley_split`) + `YM2`–`YM3` |
| `thm:ym_strong` | 4D strong-coupling Wilson contraction ($\beta < 1/18$), clustering & RP gap | **unconditional** | Lean 4 (`lattice_4d_incidence_degree`) + `YM5` |
| `prop:ym_maxwell` | 4D noncompact $U(1)$ Maxwell transverse-mode failing twin ($q_n \to 1$) | **unconditional** | `YM4` |
| `thm:ym_weyl_sachs_rg` | Universal all-$SU(N)$ Cartan-sphere confinement ($\sqrt{N(N-1)}$), $C_4$ Sachs lift, & RG cocycle | **unconditional** | Lean 4 (`weyl_cone_entry_nonneg`, `sachs_c4_curvature_lift`) + `YM6` |
| `thm:ym_ten_interrogative_eversion` | Weyl-Casimir packing $2\mathcal{S}_{\mathrm{Weyl}}(X) = N\|X\|^2$, $3$-cube Bianchi $O_{\mathbf{q}}$ minimal packing (Cysouw/Idiatov/Haspelmath/Reiter), & transfer Schur pencil | **unconditional** | Lean 4 (`suN_weyl_casimir_packing_identity`, `bianchi_6cube_parity_uniqueness`) + `YM7` |
| `thm:ym_rg_dimensional_transmutation` | Blocked-time gap assuming the Wilson estimate and dense centered transfer convergence ($m_{\mathrm{phys}} \ge (\log 2)e^{1/(36c_N)}\Lambda_{\mathrm{YM}}$, with the stated spacing law) | **conditional** | Lean proves the scaled contraction bound (`rg_scaled_contraction_bound`). YM7 checks cancellation at the chosen scale. The flow estimate remains a hypothesis. |
| `open:ym_endpoint` | Non-perturbative block-RG flow carrying $4$D $SU(N)$ to $\beta_{\mathrm{eff}} \le 1/36$ with OS Schwinger limits & Mosco convergence | **open** | Explicitly isolated (`LTX-0` enforced) |

---

## 3. Navigation

- **Manuscript:** [`arxiv_submission/YangMills_Residual.tex`](arxiv_submission/YangMills_Residual.tex)
- **Reviewer Guide:** [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md) · **Scene Audit:** [`SCENE.md`](SCENE.md) · **Open Frontier:** [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md)
- **Pure-`Init` Lean 4 Kernel:** [`lean/YangMillsKernel/SweepAndCommutator.lean`](lean/YangMillsKernel/SweepAndCommutator.lean)
- **Verifier:** [`explore/verification/verify_yang_mills_commutator_and_sweep.py`](explore/verification/verify_yang_mills_commutator_and_sweep.py)

[Explore connected scenes](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-does-the-argument-still-have-to-cross-scales) · [Workshop map](https://github.com/TheCosmicPattern/TheCosmicPattern).
