# Yang–Mills across scales

[Paper and claim map](https://thecosmicpattern.github.io/yang-mills/) · [Worked examples](examples/worked_run.py) · [Review guide](FOR_REVIEWERS.md) · [What remains open](OPEN_STATEMENTS.md) · [Workshop atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-does-the-argument-still-have-to-cross-scales)

**Can a particle escape along an axis where the potential vanishes?** In the two-channel model $H=p_x^2+p_y^2+x^2y^2$, moving out along the $x$ axis confines the transverse motion more tightly. Even the lowest transverse energy grows as $|x|$. The same happens along the other axis.

[Theorem 2](arxiv_submission/YangMills_Residual.tex) uses both directions at once. The first excited energy exceeds $3/2$ and a Gaussian gives ground energy at most $5/4$. This proves a gap greater than $1/4$ in the model. Removing the interaction gives a free particle with continuous spectrum. The [four-dimensional continuum problem](OPEN_STATEMENTS.md) still requires a construction with uniform control as volume grows and lattice spacing shrinks.

<a id="outstanding-findings"></a>
<a id="1-the-four-unconditional-pillars"></a>
<a id="1-formal-equations--failing-twins"></a>

## What can each calculation rule out?

**A common contraction estimate can miss a difference between groups.** For a sweep $S=P_r\cdots P_1$ of orthogonal projections fixing the vacuum with norm at most $q<1$ on its orthogonal complement, every $f$ in that complement satisfies

$$\sum_c\lVert(I-P_c)f\rVert^2\ge\frac{1-q}{1+q}\lVert f\rVert^2,\qquad f=\sum_{n\ge0}S^n(I-S)f.$$

The coefficient is independent of the number of colors. On a periodic Wilson lattice at $0<\beta<1/18$, the sweep bound $q\le18\beta$ works for both $U(1)$ and $SU(3)$. Time-reflection positivity gives a transfer gap of at least $-\log(18\beta)/a$ at spacing $a$. In the separate noncompact Maxwell calculation a periodic cosine mode forces the sweep norm towards one.

**The commutator sees a distinction.** For constant links the leading term of the logarithm of the plaquette product is the Lie bracket. The [finite examples](examples/worked_run.py) give the following values on unit directions. The same rank can give different counts.

| Group | Diagonal before normalization | Transverse modes | Squared slope |
|---|---|---:|---:|
| $U(1)$ | $(1)$ | 0 | 0 |
| $SU(2)$ | $(1,-1)$ | 4 | 8 |
| $SU(3)$ | $(1,0,-1)$ | 12 | 32 |
| $SU(3)$ | $(1,1,-2)$ | 8 | 24 |

The last two rows have the same sum of squared root differences. Their sums of absolute differences distinguish them. Can another unit direction of $SU(3)$ give a slope outside these two? On unit traceless directions of $SU(N)$, $N\ge2$, the positive-root sum lies between $\sqrt{N(N-1)}$ and $\sqrt{N(N^2-1)/3}$, and [both are attained](arxiv_submission/YangMills_Residual.tex). The squared slope is four times its square, so the two $SU(3)$ rows are the least and the greatest values possible: 24 where two entries coincide, 32 where the entries are evenly spaced. For $SU(2)$ the two bounds are the same number.

Neither bound throws anything away. Sort the entries and call the differences between neighbours the gaps. For $SU(3)$ with gaps $u$ and $v$ the squared slope on a unit direction is exactly

$$\frac{96}{3+c^2},\qquad c=\frac{u-v}{u+v}.$$

Close one gap and $c=\pm1$ gives 24. Make the gaps equal and $c=0$ gives 32. For every $N$ the paper writes both inequalities as equations. What the upper bound leaves out is the squared distance from the evenly spaced direction. What the lower bound leaves out is a sum of products of two gaps. Together they always make up the same multiple of the squared length.

**Does a bound survive a new measurement?** In the [three-probe experiment](SCENE.md#which-information-does-a-new-probe-need) one sign decides whether the sharp bound $1/5$ survives. Changing it preserves every individual response and the magnitudes of all pairings. Compare [zero opposite entries](SCENE.md#the-nonuniform-plaquette-exact-admissible-holonomy-region), [unknown overlaps](SCENE.md#exact-completion-and-least-rank-of-a-four-contact-loop) and [loops that wind around the lattice](SCENE.md#what-do-local-wilson-actions-discern-about-closed-words).

<a id="2-theorem-ledger--standing"></a>

## Follow a claim into the evidence

[Choose a claim](https://thecosmicpattern.github.io/yang-mills/#claims) to read the paper at its proof, see its hypotheses and follow uses in either direction. The last step is conditional. Blocking to effective coupling at most $1/36$ would give a factor of $1/2$. To turn it into a continuum gap requires the stated physical time and convergence on a dense set of states.

```sh
python3 -B examples/worked_run.py
python3 -B tools/check_tex_parity.py --run
./verify_all.sh
```

The [review guide](FOR_REVIEWERS.md) pairs the checks with specific predictions. The [Lean proofs](lean/YangMillsKernel/SweepAndCommutator.lean) cover algebraic steps, including both directions of the three-probe test over rational inputs. The analytic argument is in the paper. The full build uses Python with NumPy and SciPy, Lean with the [pinned library](lean/lakefile.toml) and Tectonic. Open `_site/index.html` locally. Use `python3 -B tools/check_tex_parity.py --site` with Poppler to check the links.

<a id="3-navigation"></a>
<a id="3-navigation--peer-repositories"></a>

[Notation](NOTATION.md) · [Corrections](ERRATA.md) · [Shared results used by Lean](lean/Main.lean) · [Relational Distinction](https://github.com/TheCosmicPattern/relational-distinction/blob/main/lean/CROSS_KERNEL_MAP.md) · [Rotation constraints in Notes](https://github.com/TheCosmicPattern/notes/blob/main/tex/E3_Cographic_Holonomy_SLAM_Letter.tex) · [Dossiers](https://github.com/TheCosmicPattern/dossiers) · [Navier–Stokes](https://github.com/TheCosmicPattern/navier-stokes) · [TheCosmicPattern](https://github.com/TheCosmicPattern/TheCosmicPattern)
