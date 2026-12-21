# Review: results, questions and evidence

## Where to check the results

1. **Lean proofs.** From `lean/`, run `lake build`. The package uses Lean's core library and treats warnings as errors.
   - Inspect [`lean/YangMillsKernel/SweepAndCommutator.lean`](lean/YangMillsKernel/SweepAndCommutator.lean): verifies `sweep_telescope`, `color_free_sweep_margin`, `su2_antisymm`, `su2_jacobi`, `su2_cartan_valley_positive`, `commutator_valley_split`, and `lattice_4d_incidence_degree`.
2. **Exact Rational + Spectral + Lattice Verifier (`explore/verification/verify_yang_mills_commutator_and_sweep.py`):**
   - `YM1` compares two projections onto lines. At cosine `3/5` the theorem guarantees `1/4`, and the least relative loss is `2/5`, attained at `(2,1)`. Bring the lines closer, to cosine `999/1000`, and the bisector loses just `1/1000`. The first guarantee no longer holds for these lines.
   - `YM2`: numerical comparison to the leading $g^4$ Wilson plaquette BCH commutator defect & Cartan-valley confining slopes (`U(1) = 0`, `SU(2) = 2*sqrt(2)`, `SU(3) regular sample = 4*sqrt(2), wall = 2*sqrt(6)`).
   - YM3 keeps 18 Hermite states on each axis. It checks the top retained matrix element of both squared operators, then prints the ground Ritz value (1.108224), the spacing to the next level (1.270439), and the free ground Ritz value (0.133404). Theorem 2(b) derives the continuum lower bound and strict gap separately.
   - `YM4` evaluates the periodic cosine mode at lattice sizes 4, 6, 8 and 12. At size 12 the lower bound is $(4+\sqrt3)/(8-\sqrt3)$, approximately $0.914502$. The limit follows from the paper's formula $B_n=4\sin^2(\pi/n)/6\to0$ and the bound $(1-B_n)/(1+B_n)$.
   - YM5 checks the strong-coupling estimate $18\beta=3/4$ at $\beta=1/24$. To see why the choice of update matters, take $V$ independent fair signs. At each step refresh sign $i$ with probability $p_i$. A product of signs in a nonempty subset $S$ has conditional mean zero when a sign in $S$ is refreshed and keeps its value otherwise. These products form an orthogonal basis of the centered observables, so the gap is $\min_i p_i$. A uniform choice gives $1/V$. On the same three signs, changing the selection weights from $(1,1,1)$ to $(3,2,1)$ changes the gap from $1/3$ to $1/6$. With $(3,3,0)$ the last sign persists and the gap is zero.
   - Transfer positivity is a separate question in YM5. The bounded circle-group weight in the verifier has a negative transfer quadratic form on a gauge-invariant observable. The Wilson weight has its own [reflection-positivity proof, Corollary IX.2](https://arxiv.org/abs/1607.07126).
   - YM6 constructs the four-link matrix for all 16 link-sign assignments at overlaps $1/3$ and $1/2$. At $1/2$, changing one sign changes the determinant between 0 and $1/4$. Changing two signs preserves it. The paper counts the contributions of the individual permutations for arbitrary loop phase. The Lean declaration `sachs_c4_curvature_lift` proves the sign of the resulting difference once its factors are known.

**YM7 checks two different implications.** Four relative face bits leave two complementary cube assignments. The value of any one identified face selects the full assignment. With that face fixed, 16 assignments are still possible before the four bits arrive, so a shorter fixed binary message cannot always suffice. In the transfer calculation, the measured span admits the bound $1/5$. A mixed entry of $1/100$ can violate it on the enlarged span even when all three individual probe values stay fixed.

For the blocking argument, distinguish the physical duration of a lattice step from the ideal scale in the cancellation formula. YM7 gives $L_*=5/2$, $L=3$ and $L/L_*=6/5$. The paper specifies which continuum transfer elements must converge before the limiting duration can be used for a mass bound.

## Questions about the scope of the results

**Can all elementary squares agree while a longer loop distinguishes the fields?**
Run `python3 examples/worked_run.py`. On the same periodic grid, every elementary square has identity product in each of three SU(4) fields. A loop that winds once through the seam has normalized trace loss 0, 1 or 2 according to which diagonal matrix occupies that seam. Winding along a transverse axis gives identity in all three. These are exact products in finite configurations.

1. **Does this claim to solve the Clay Yang–Mills Millennium problem?**
   **No.** `open:ym_endpoint` is explicitly typed `open` and enforced by `LTX-0`.
2. **What actually separates $SU(3)$ from $U(1)$ here?**
   Run the worked example with the two SU(3) diagonals. When two entries coincide, four transverse modes lose their frequency. Eight remain and the slope is still positive. In U(1) there are no nonzero roots. YM2 checks this comparison with commutator matrices. The compact-resolvent proof concerns the two-channel Hamiltonian.
3. **What would carry the lattice bound into the continuum?**
   The weak-coupling calculation concerns a fixed-volume sector. The strong-coupling estimate applies below $1/18$. A physical argument must connect those regimes and recover the continuum norm and one-step transfer form on a dense set of centered states. Agreement on two probes alone leaves the mixed-entry example above possible.

## Errata

The earlier Lean check at $\lambda=1/6$ used different matrix entries that also had a negative determinant. YM7's rational calculation already used the measured matrices. To check the correction, multiply $\lambda G-M$ by 150. Its diagonal entries are 14 and 71, and both off-diagonal entries are $-43$. The determinant before scaling is $-855/150^2=-19/500$. The theorem `transfer_form_nonnegative_iff` also checks why $1/5$ is the least upper bound on the measured span. The vector $(2,1)$ violates every smaller bound.

## Questions and verification reports

The project opened [the physical-gap question](https://github.com/TheCosmicPattern/yang-mills/issues/1) and [the joint-realization question](https://github.com/TheCosmicPattern/yang-mills/issues/2). Reports about the finite checks should identify the revision, the input and the expected value. In YM7, supplying the measured entries and the mixed entry allows someone else to reproduce a disagreement even if the individual probe values agree. [Report a verification discrepancy or a proof objection.](https://github.com/TheCosmicPattern/yang-mills/issues/new/choose)
