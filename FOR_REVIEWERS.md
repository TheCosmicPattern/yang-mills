# Guide for Reviewers (10-Minute Audit)

## Ward 1 — Unconditional Results
1. **Pure-`Init` Lean 4 Kernel (`12` build jobs, `< 3s`, zero Mathlib, zero `sorry`, `warningAsError = true`):**
   - Inspect [`lean/YangMillsKernel/SweepAndCommutator.lean`](lean/YangMillsKernel/SweepAndCommutator.lean): verifies `sweep_telescope`, `color_free_sweep_margin`, `su2_antisymm`, `su2_jacobi`, `su2_cartan_valley_positive`, `commutator_valley_split`, and `lattice_4d_incidence_degree`.
2. **Exact Rational + Spectral + Lattice Verifier (`explore/verification/verify_yang_mills_commutator_and_sweep.py`):**
   - `YM1`: exact rational 2-projection color-free sweep margin (`1/4`) + parallel failing twin (`1/1999`).
   - `YM2`: exact $g^4$ Wilson plaquette BCH commutator defect & Cartan-valley confining slopes (`U(1) = 0`, `SU(2) = 2*sqrt(2)`, `SU(3) = 4*sqrt(2)`).
   - `YM3`: Hermite-Galerkin spectrum of $H_{\mathrm{YM},0} = p_x^2 + p_y^2 + x^2 y^2$ (`E_0 = 1.1082 > |a'_1| = 1.0188`, gap `1.2704 > 0`) vs. $U(1)$ free spectrum (`gap -> 0`).
   - `YM4`: 4D periodic Maxwell transverse mode (`q_12 >= 0.914 -> 1`).
   - `YM5`: 4D Wilson Dobrushin contraction (`deg = 18`, `beta < 1/18`) + `1/V` volume-dilution failing twin.

## Ward 2 — Three Hard Referee Questions
1. **Does this claim to solve the Clay Yang–Mills Millennium problem?**
   **No.** `open:ym_endpoint` is explicitly typed `open` and enforced by `LTX-0`.
2. **What actually separates $SU(3)$ from $U(1)$ here?**
   `Theorem 2` (`thm:ym_bch_gap`): the non-Abelian BCH commutator defect $\mathcal{K}_{\mathrm{BCH}}(X,Y) = [X,Y]$ creates 12 transverse confining oscillator modes along every Cartan valley of $SU(3)$ (slope $4\sqrt{2}$) and 4 in $SU(2)$ (slope $2\sqrt{2}$), producing compact resolvent and strictly positive mass gap, whereas $\mathcal{K}_{\mathrm{BCH}} \equiv 0$ in $U(1)$ leaves flat valleys and massless photons (`YM2`–`YM4`).
3. **Why do Theorems 2 and 3 together not yet close the continuum infinite-volume limit?**
   `Theorem 2` holds at weak coupling in fixed finite volume (small-box zero-mode sector), while `Theorem 3` holds in infinite volume at strong coupling ($\beta < 1/18$). Uniformly controlling the renormalization-group flow from weak coupling at small scales to strong effective coupling at confinement scales while retaining Osterwalder–Schrader reflection positivity is the exact open Clay frontier.
