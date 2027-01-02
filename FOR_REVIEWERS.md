# When do the observed modes settle the bound?

Two probes give a sharp bound of 1/5. A third couples to them by 2/25 and −4/25. Twice the first coupling plus the second is zero. Change −4/25 to 4/25 and the bound fails, even though every pairing has kept its magnitude. Why is that particular sum decisive?

Try [YM7 · the missing mode](arxiv_submission/anc/verify_ten_interrogative_eversion.py). At effective coupling 1/36 the strong-coupling estimate bounds the contraction by 1/2. Connecting this regime to weak coupling while keeping a positive mass bound in the simultaneous limits requires a separate argument.

Run `python3 -B tools/check_tex_parity.py --run` with Python, NumPy and SciPy. It checks the manuscript companions against the [manifest](docs/governance/MANIFEST.txt) and runs each separately. Use `./verify_all.sh` for the example, Lean proofs, paper and diagram as well.

## Where to check the results

1. **Lean proofs.** Run `lake build` in `lean/`. [Main](lean/Main.lean) imports the [pinned library](lean/lakefile.toml). [The local file](lean/YangMillsKernel/SweepAndCommutator.lean) proves `sweep_telescope` and `color_free_sweep_margin`, the Lie identities `su2_antisymm` and `su2_jacobi`, `su2_cartan_valley_positive`, `commutator_valley_split` and `lattice_4d_incidence_degree`. In `extended_bound_iff` look for the old null direction. Its coupling is forced to vanish before the square can settle the inequality.
2. **[YM1 · projection loss](arxiv_submission/anc/verify_yang_mills_commutator_and_sweep.py) and YM2 through YM6**
   - `YM1` compares two projections onto lines. At cosine `3/5` the theorem guarantees `1/4`, and the least relative loss is `2/5`, attained at `(2,1)`. Bring the lines closer, to cosine `999/1000`, and the bisector loses just `1/1000`. The first guarantee no longer holds for these lines.
   - YM2 compares the leading $g^4$ Wilson term with the matrix exponential at $g=1/20$. It reports the signed numerical remainder and compares squared slopes to the exact [Cartan examples](examples/worked_run.py).
   - [YM3 · the two-channel gap](arxiv_submission/anc/verify_yang_mills_commutator_and_sweep.py) keeps 18 Hermite states per axis. Truncate before squaring and the last diagonal entry loses $18/2=9$. Reverse a two-level hop and the diagonal stays right. Check both. The two Ritz values estimate the levels in this basis. In Theorem 2(b), a Gaussian bounds the ground energy from above by $5/4$ and a comparison operator bounds the excited energy from below by $3/2$. That proves a gap greater than $1/4$ without the truncation.
   - [YM4 · the periodic mode](arxiv_submission/anc/verify_yang_mills_commutator_and_sweep.py) checks all positions, including the seam, at sizes 4, 6, 8 and 12. At 12, $4\sin^2(\pi/12)=2-\sqrt3$ gives $(4+\sqrt3)/(8-\sqrt3)=(35+12\sqrt3)/61$. As $n$ increases, $B_n=4\sin^2(\pi/n)/6$ tends to zero and the sweep norm tends to one.
   - YM5 checks the strong-coupling estimate $18\beta=3/4$ at $\beta=1/24$. In the [fair-sign comparison](SCENE.md#which-update-law-produced-the-same-equilibrium), a uniform choice among $V$ signs gives gap $1/V$. Refresh one of three signs with weights $(1,1,1)$, then $(3,2,1)$. The gap falls from $1/3$ to $1/6$. With $(3,3,0)$ the third sign persists and the gap is zero. Which joint update can the gap alone miss?
   - Transfer positivity is a separate question in YM5. The bounded circle-group weight in the verifier has a negative transfer quadratic form on a gauge-invariant observable. The Wilson weight has its own [reflection-positivity proof, Corollary IX.2](https://arxiv.org/abs/1607.07126).
   - YM6 first bounds the root sum on both sides for $SU(2)$ through $SU(6)$. It computes the sum from each vector, including the coweights the proof uses, and requires equality with the lower constant exactly where all entries but one coincide and with the upper constant exactly where they are evenly spaced. Read the lower constant as an upper bound and the evenly spaced direction refuses it from $SU(3)$ on. For $SU(3)$ the Lean declarations `su3_root_sum_two_sided` and `su3_root_sum_bounds` give both remainders as identities, $4(a-b)(b-c)$ and $12b^2$.
   - YM6 then turns each bound into an equation at every rank it tests. Above, the remainder is a sum of squares over pairs of entries. Below, it is a sum of products of two gaps between neighbouring entries, and the two remainders add up to $N(N-1)(N-2)/3$ times the squared norm. Drop the term $\ell-m$ from the coefficient and the program refuses the identity from $SU(3)$ on. A tempting third form fails in a definite place: written in squared differences of gaps, the upper remainder has weight $(N-1)(N-2)(5-N)/3$ on the first two gaps, which is zero at $SU(5)$ and negative from $SU(6)$ on. See `su3_root_sum_remainders`, `su3_slope_from_gap_contrast`, `su4_root_sum_remainders` and `su5_distance_from_even_spacing`.
   - [YM6 · one phase for three loops](arxiv_submission/anc/verify_yang_mills_commutator_and_sweep.py) tests the [five-vector example](SCENE.md#when-more-contacts-participate-than-a-plaquette). It also constructs the four-link matrix for all 16 link-sign assignments at overlaps $1/3$ and $1/2$. At $1/2$, changing one sign changes the determinant between 0 and $1/4$. Changing two signs preserves it. The paper counts the contributions of the individual permutations for arbitrary loop phase. The Lean declaration `sachs_c4_curvature_lift` proves the sign of the resulting difference once its factors are known.

**YM7 asks which information the next test uses.** Four relative bits leave two complementary cubes. Any one named face then identifies the whole cube. With that face fixed there are 16 possibilities before the message, so fewer than four bits cannot always suffice.

For the transfer calculation use the [paper’s two probes](arxiv_submission/YangMills_Residual.tex) and a third orthogonal unit vector. The third column of measured pairings is $(2,-4,4)/25$. Test $G/5-M$ at $(2,1,1)$. You get $1/25$. Reverse just the $-4$ and the answer becomes $-3/5$, even though both transfers are positive contractions. Try decreasing the last entry instead. At this coupling that would violate positivity. The [program](explore/verification/verify_ten_interrogative_eversion.py#L254) tests changes of $10^{-120}$ farther inside the allowed range, where both directions keep positivity.

For the blocking argument, distinguish the physical duration of a lattice step from the ideal scale in the cancellation formula. YM7 gives $L_*=5/2$, $L=3$ and $L/L_*=6/5$. The paper specifies which continuum transfer elements must converge before the limiting duration can be used for a mass bound.

## Questions about the scope of the results

**Can all six windows fit and the vectors still fail?** Run `python3 -B examples/worked_run.py`. In the [overlap test](SCENE.md#can-one-more-measurement-make-a-contradiction-harder-to-find) fixing the magnitude changes disks to arcs. Rank at most two leaves only the endpoints. Now allow a third dimension. Try [two reversals](SCENE.md#can-a-forced-phase-still-fail) around the four interior positions. Which positions must agree? Move the extra measurement while preserving the phase and the number of reversals.

**Can all elementary squares agree while a longer loop distinguishes the fields?**
In the same run compare three SU(4) fields. Every elementary square closes. The loop winding once through the seam has normalized trace loss 0, 1 or 2 according to its diagonal matrix. A transverse winding gives identity in all three.

1. **Does this claim to solve the Clay Yang–Mills Millennium problem?**
   **No.** `open:ym_endpoint` is explicitly typed `open` and enforced by `LTX-0`.
2. **What actually separates $SU(3)$ from $U(1)$ here?**
   Recompute the quadratic commutator with the third and eighth generators in YM2. A repeated eigenvalue removes four transverse modes. Eight remain and the slope is still positive. In $U(1)$ there are no nonzero roots. The compact-resolvent proof concerns the two-channel Hamiltonian.
3. **Which bound survives the limit?**
   The weak-coupling calculation concerns fixed volume. The strong-coupling estimate applies below $1/18$. Check the blocked action, its physical time and the limiting transfer form on a dense set of centered states. The crossover and continuum construction remain [open](OPEN_STATEMENTS.md).

## Errata

The earlier Lean check at $\lambda=1/6$ used different entries with the same determinant sign. For the measured matrices, $150(\lambda G-M)$ has diagonal entries 14 and 71 and off-diagonal entries $-43$. The unscaled determinant is $-855/150^2=-19/500$. The proof `transfer_form_nonnegative_iff` checks why $1/5$ is sharp on the measured span. Try $(2,1)$ against any smaller bound.

## Questions and verification reports

The project opened [the physical-gap question](https://github.com/TheCosmicPattern/yang-mills/issues/1) and [the joint-realization question](https://github.com/TheCosmicPattern/yang-mills/issues/2). Reports about the finite checks should identify the revision, the input and the expected value. In YM7, supplying the measured entries and the mixed entry allows someone else to reproduce a disagreement even if the individual probe values agree. [Report a verification discrepancy or a proof objection.](https://github.com/TheCosmicPattern/yang-mills/issues/new/choose)
