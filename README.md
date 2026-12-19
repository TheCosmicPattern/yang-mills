# Color-Free Projection Sweeps & the Non-Abelian BCH Commutator Gap in 4D Yang–Mills

Any genuine mass-gap mechanism for 4D Yang–Mills must clear one decisive bar: **it must prove a strictly positive gap for non-Abelian $SU(2)/SU(3)$ at weak coupling ($\beta \to \infty$) while failing identically for 4D $U(1)$ Maxwell theory** (which has a massless Coulomb photon at weak coupling). Strong-coupling cluster expansions ($\beta < 1/18$) pass for $U(1)$ and $SU(3)$ alike.

Here we separate both regimes cleanly using the **Relational Distinction** residual calculus (`Prop. 1(c)–(d)` sequential defect products & transverse excursions, `Law 2` BCH additivity defect $\mathcal{K}_{\mathrm{BCH}}$):

> **Verify everything locally in one command:** `./verify_all.sh` (manifest + exact rational/matrix/Hermite-spectrum verifiers with $U(1)$ failing twins + pure-`Init` Lean 4 kernel + `tectonic` `0pt` overfull build + `LTX-0` claim-typing gate + SVG Theorem DAG).

---

**Workshop connection.** The five-source binary closure model in [AXIOMS](https://github.com/TheCosmicPattern/axioms/blob/main/axioms/residual_closure.md#source-arity-and-retained-return) proves why a compact reading need not reduce native dependency. For lattice holonomy one must instead retain the ordered nonabelian transport and the actual couplings of the scene. The separate [Navier–Stokes trajectory result](https://github.com/TheCosmicPattern/navier-stokes/blob/main/docs/analysis/trajectory_return.md) does not establish a Yang–Mills mass gap. [Shared atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#when-the-missing-relation-becomes-the-next-calculation).

## 1. The Four Unconditional Pillars

1. **Color-count-free sweep coercivity (`Theorem 1`):** For any $r$-color orthogonal projection sweep $S = P_r \cdots P_1$ with $\|S\| \le q < 1$ on $P_0^\perp$,
   $$\sum_{c=1}^r \|(I - P_c) f\|^2 \;\ge\; \frac{1 - q}{1 + q}\,\|f\|^2, \qquad f = \sum_{n \ge 0} S^n (I - S) f$$
   — removing the exponential $3/(4^r - 1)$ penalty completely and leaving the explicit physical-clock margin $\liminf (\omega/a)\frac{1-q}{1+q}$.
2. **Weak-coupling BCH commutator-valley gap vs. $U(1)$ collapse (`Theorem 2`):** The `Law 2` Baker–Campbell–Hausdorff defect $\mathcal{K}_{\mathrm{BCH}}(X,Y) = [X,Y]$ turns every classical flat Cartan valley $A_1 = rH$ into transverse confining oscillators with slope $V_{\mathrm{eff}}(r) \ge \sum_\alpha |\alpha(H)|\,|r|$:
   - **$U(1)$ (failing twin):** $0$ transverse modes, slope $= 0$, continuous spectrum $[0, \infty)$, mass gap $= 0$;
   - **$SU(2)$:** $4$ transverse modes, slope $= 2\sqrt{2}$;
   - **$SU(3)$:** $12$ transverse modes, slope $= 4\sqrt{2}$.
   On the 2-channel slice $H_{\mathrm{YM},0} = p_x^2 + p_y^2 + x^2 y^2$, operator splitting proves $E_0 \ge |a_1'| > 1$ with compact resolvent and strict gap $E_1 - E_0 \approx 1.2704 > 0$.
3. **Strong-coupling 4D interacting Wilson contraction & reflection-positive gap (`Theorem 3`):** For $0 < \beta < 1/18$ (incidence degree $6 \cdot 3 = 18$, at most 19 colors), Dobrushin maximal coupling yields volume-uniform $\|S - P_0\|_2 \le 18\beta$, exponential clustering, and infinite-volume reflection-positive transfer gap $\ge -\log(18\beta)/a > 0$.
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
| `thm:ym_bch_gap` | Weak-coupling BCH commutator-valley gap ($SU(2)/SU(3)$ vs. $U(1)$ collapse) | **unconditional** | Lean 4 (`su2_cartan_valley_positive`, `commutator_valley_split`) + `YM2`–`YM3` |
| `thm:ym_strong` | 4D strong-coupling Wilson contraction ($\beta < 1/18$), clustering & RP gap | **unconditional** | Lean 4 (`lattice_4d_incidence_degree`) + `YM5` |
| `prop:ym_maxwell` | 4D noncompact $U(1)$ Maxwell transverse-mode failing twin ($q_n \to 1$) | **unconditional** | `YM4` |
| `thm:ym_weyl_sachs_rg` | Universal all-$SU(N)$ Cartan-sphere confinement ($\sqrt{N(N-1)}$), $C_4$ Sachs lift, & RG cocycle | **unconditional** | Lean 4 (`weyl_cone_entry_nonneg`, `sachs_c4_curvature_lift`) + `YM6` |
| `thm:ym_ten_interrogative_eversion` | Weyl-Casimir packing $2\mathcal{S}_{\mathrm{Weyl}}(X) = N\|X\|^2$, $3$-cube Bianchi $O_{\mathbf{q}}$ minimal packing (Cysouw/Idiatov/Haspelmath/Reiter), & transfer Schur pencil | **unconditional** | Lean 4 (`suN_weyl_casimir_packing_identity`, `bianchi_6cube_parity_uniqueness`) + `YM7` |
| `thm:ym_rg_dimensional_transmutation` | Conditional block-RG dimensional-transmutation mass-gap closure ($m_{\mathrm{phys}} \ge (\log 2)e^{1/(36c_N)}\Lambda_{\mathrm{YM}}$, vs. $U(1)$ $c_1=0$) | **conditional** | Lean 4 (`rg_dimensional_transmutation_cancel`) + `YM7` |
| `open:ym_endpoint` | Non-perturbative block-RG flow carrying $4$D $SU(N)$ to $\beta_{\mathrm{eff}} \le 1/36$ with OS Schwinger limits & Mosco convergence | **open** | Explicitly isolated (`LTX-0` enforced) |

---

## 3. Navigation

- **Manuscript:** [`arxiv_submission/YangMills_Residual.tex`](arxiv_submission/YangMills_Residual.tex)
- **Reviewer Guide:** [`FOR_REVIEWERS.md`](FOR_REVIEWERS.md) · **Scene Audit:** [`SCENE.md`](SCENE.md) · **Open Frontier:** [`OPEN_STATEMENTS.md`](OPEN_STATEMENTS.md)
- **Pure-`Init` Lean 4 Kernel:** [`lean/YangMillsKernel/SweepAndCommutator.lean`](lean/YangMillsKernel/SweepAndCommutator.lean)
- **Verifier:** [`explore/verification/verify_yang_mills_commutator_and_sweep.py`](explore/verification/verify_yang_mills_commutator_and_sweep.py)
