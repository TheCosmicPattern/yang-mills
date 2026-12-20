# Review: results, questions and evidence

## Where to check the results

1. **Lean proofs.** From `lean/`, run `lake build`. The package uses Lean's core library and treats warnings as errors.
   - Inspect [`lean/YangMillsKernel/SweepAndCommutator.lean`](lean/YangMillsKernel/SweepAndCommutator.lean): verifies `sweep_telescope`, `color_free_sweep_margin`, `su2_antisymm`, `su2_jacobi`, `su2_cartan_valley_positive`, `commutator_valley_split`, and `lattice_4d_incidence_degree`.
2. **Exact Rational + Spectral + Lattice Verifier (`explore/verification/verify_yang_mills_commutator_and_sweep.py`):**
   - `YM1`: exact rational 2-projection color-free sweep margin (`1/4`) + parallel failing twin (`1/1999`).
   - `YM2`: numerical comparison to the leading $g^4$ Wilson plaquette BCH commutator defect & Cartan-valley confining slopes (`U(1) = 0`, `SU(2) = 2*sqrt(2)`, `SU(3) regular sample = 4*sqrt(2), wall = 2*sqrt(6)`).
   - `YM3`: Hermite-Galerkin spectrum of $H_{\mathrm{YM},0} = p_x^2 + p_y^2 + x^2 y^2$ (`E_0 = 1.1082 > |a'_1| = 1.0188`, gap `1.2704 > 0`) vs. $U(1)$ free spectrum (`gap -> 0`).
   - `YM4` evaluates the periodic cosine mode at lattice sizes 4, 6, 8 and 12. At size 12 the lower bound is $(4+\sqrt3)/(8-\sqrt3)$, approximately $0.914502$. The limit follows from the paper's formula $B_n=4\sin^2(\pi/n)/6\to0$ and the bound $(1-B_n)/(1+B_n)$.
   - `YM5`: 4D Wilson Dobrushin contraction (`deg = 18`, `beta < 1/18`) + `1/V` volume-dilution failing twin.

## Ward 2 — Three Hard Referee Questions
1. **Does this claim to solve the Clay Yang–Mills Millennium problem?**
   **No.** `open:ym_endpoint` is explicitly typed `open` and enforced by `LTX-0`.
2. **What actually separates $SU(3)$ from $U(1)$ here?**
   Run the worked example with the two SU(3) diagonals. When two entries coincide, four transverse modes lose their frequency. Eight remain and the slope is still positive. In U(1) there are no nonzero roots. YM2 checks this comparison with commutator matrices. The compact-resolvent proof concerns the two-channel Hamiltonian.
3. **Why do Theorems 2 and 3 together not yet close the continuum infinite-volume limit?**
   `Theorem 2` holds at weak coupling in fixed finite volume (small-box zero-mode sector), while `Theorem 3` holds in infinite volume at strong coupling ($\beta < 1/18$). Uniformly controlling the renormalization-group flow from weak coupling at small scales to strong effective coupling at confinement scales while retaining Osterwalder–Schrader reflection positivity is the exact open Clay frontier.

## Errata

None logged on initial release (2026-12-14).

## Outside reports

External counterexamples and audit notes are tracked here and via [the issue templates](https://github.com/TheCosmicPattern/yang-mills/issues/new/choose). None logged yet.
