# Gauge fields, plaquette holonomy and unread contacts

[The paper](arxiv_submission/YangMills_Residual.tex) · [Run the examples](examples/worked_run.py) · [Review the proofs](FOR_REVIEWERS.md) · [Open problem](OPEN_STATEMENTS.md) · [Across scales](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#where-does-the-argument-still-have-to-cross-scales)

A circuit on the periodic lattice can have a [nonidentity product](#what-do-local-wilson-actions-discern-about-closed-words) even when every elementary square closes. In the Gram calculation four adjacent overlaps of $3/5$ can be [impossible](#the-nonuniform-plaquette-exact-admissible-holonomy-region) or [realizable in dimension two](#exact-completion-and-least-rank-of-a-four-contact-loop). The answer depends on what was actually measured on the diagonals.

The four-dimensional Wilson calculation uses a compact gauge group such as $SU(2)$ or $SU(3)$, gauge-invariant cylinder observables in $L^2(\mu_\beta)$ and conditional expectations on colors of links sharing no plaquette within a color. Reflection positivity enters at the transfer step. Replacing the group by $E_q$ of order 32 or $\mathrm{GL}(3,2)$ of order 168, using the indefinite form $\lVert f_+\rVert^2-\lVert f_-\rVert^2$ or taking a profinite inverse limit changes these hypotheses. The [comparison models](README.md#outstanding-findings) each isolate a different question.

## Which information does a new probe need?

In [YM7](arxiv_submission/anc/verify_ten_interrogative_eversion.py) the transfer bound on the measured span is $1/5$. Add an orthogonal unit mode. Write $r,s$ for its two mixed pairings and $t$ for its own. An uncoupled mode changes the upper edge to $\max(1/5,t)$. If the mixed pairings are unread, setting them to zero can decide the question prematurely.

For a positive transfer the [paper’s two tests](arxiv_submission/YangMills_Residual.tex) give the complete set of extensions that preserve the bound.

$$s=-2r,\qquad 25|r|^2\le t\le 1/5-25|r|^2/4.$$

Knowing $t$ bounds a whole disk of possible $r$. Conversely $|r|=2/25$ forces $t=4/25$. Even then, checking the bound for an actual extension requires the relative sign or phase. At $r=2/25$, $s=4/25$ gives another positive contraction with the same magnitudes that violates the bound. A change of phase of the third probe rotates both mixed entries together. It cannot fix $2r+s\ne0$.

The same program asks for the sixth face of a cube of even parity. Every one of the first five faces is needed if they are available separately. Their joint parity (`WHEN` in the program) or their count (`WHERE`) suffices alone. An arbitrary single face does not. Pairwise intersections of legal marked sets generate 26 spurious assignments under repeated intersection. Keeping each face and its complement together excludes them. For the **whole** cube, four relative bits suffice if any one named face is independently known. The [review guide](FOR_REVIEWERS.md#where-to-check-the-results) gives the lower bound.

## Which update law produced the same equilibrium?

In the fair-sign example, let a random subset $S$ of the $n$ positions be refreshed independently with fresh fair signs. The subset has an arbitrary law independent of the current signs. Each update law preserves the uniform distribution. For $A$ a set of positions, the product of their signs is an eigenfunction with eigenvalue

$$
\lambda_A=\Pr(S\cap A=\varnothing).
$$

One refreshed factor gives conditional mean zero. Otherwise the product is unchanged. These products are an orthogonal basis under uniform measure, so the gap on the mean-zero space is exactly $\min_i\Pr(i\in S)$ for $n>0$. The full spectrum **with position labels** recovers the whole joint refresh law. Write $F(B)=\lambda_{B^c}=\Pr(S\subseteq B)$. Then

$$
\Pr(S=B)=\sum_{A\subseteq B}(-1)^{|B|-|A|}F(A).
$$

Each atom contributes only to its own sum by binomial cancellation. For two signs, refreshing one uniformly or refreshing both or neither with equal probabilities gives gap $1/2$ in either case. The product eigenvalues are respectively zero and $1/2$. An equilibrium and its gap together still miss the interaction. [Change the response law at fixed completed records](https://github.com/TheCosmicPattern/dossiers/blob/main/RESIDUAL_TRANSPORT_AND_FIELD_OF_FIELDS_BRIDGE.md#which-coordinates-were-computed). Here independence of fresh signs supplies the eigenbasis. Interacting gauge updates require a separate derivation.

### Measuring an update through retained events

For a nonempty $A$ mark the event that the product of its signs is one. The product has mean zero. Expanding the two indicators, the equilibrium probability of two consecutive marks is $(1+\lambda_A)/4$. These exact probabilities recover the labelled eigenvalues and hence the subset law. Finite sample counts estimate them. Pooling by the number of signs can hide which positions moved. The [affine witness calculation](https://github.com/TheCosmicPattern/p-vs-np/blob/main/SCENE.md#return-the-update-law-to-the-witness-count) works in the other direction for arbitrary disjoint affine cells.

### Can the choice of a later reading save an experiment?

An experiment here supplies one exact equilibrium joint probability for a chosen binary predicate before and after **one** update. For arbitrary refresh laws the least worst-case number is $2^n-1$, even choosing later predicates from earlier answers. The [parity witnesses](https://github.com/TheCosmicPattern/p-vs-np/blob/main/SCENE.md#which-witnesses-read-the-law) attain it.

Run a proposed shorter deterministic procedure at the uniform distribution on subsets. Every answer along that history is a linear functional of the law by conditioning on the refreshed set. Fewer than $2^n-1$ such equations leave a nonzero direction of total mass zero in their common kernel. Both sufficiently small signs of that change are probabilities since the starting law has full support. They reproduce each answer, hence the very choices of later questions, by induction. This is why [adaptive savings for finitely many correction rules](https://github.com/TheCosmicPattern/Rubicon#what-does-a-previous-answer-buy) need not persist for a whole simplex of laws. This calculation concerns the finite refresh model.

## What do local Wilson actions discern about closed words?

On a periodic Wilson lattice the observations come from actual $SU(N)$ link matrices. For an oriented closed word $C$ based at a vertex, write $U_C$ for the ordered product and $s_C=1-\mathrm{Re}\,\mathrm{tr}(U_C)/N=\lVert U_C-I\rVert_F^2/(2N)$.

Suppose a word has an actual filling relation: it is the product of conjugates of oriented elementary plaquette words or their inverses, with $n_{Cp}$ occurrences of each plaquette. This is a certificate in the link-word algebra, not an area assigned by a planar projection. For a rectangular disk of elementary plaquettes it follows by successively adjoining cells, cancelling their common oriented edges and using paths from the base vertex for conjugation. Unitarity preserves the Frobenius discrepancy under conjugation, inversion and common multiplication. Telescoping the actual product therefore gives
$$\sqrt{s_C}\le\sum_p n_{Cp}\sqrt{s_p}.$$
With positive weights $w_p$ and any nonnegative coefficients $\alpha_C$ whose denominator below is positive, the same simultaneous relation gives
$$\sum_p w_p s_p\ \ge\
\frac{(\sum_C\alpha_C\sqrt{s_C})^2}
{\sum_p(\sum_C\alpha_C n_{Cp})^2/w_p}.$$
Indeed sum the word inequalities and apply Cauchy–Schwarz. Overlapping fillings charge each actual plaquette only through its accumulated occurrences. The bound is independent of commutativity, of the common gauge frame, and of whether one word contains another. It is the Wilson-action counterpart of the [joint rotation correction certificate](https://github.com/TheCosmicPattern/notes/blob/main/notes/E3_SLAM_HOLONOMY_BRIEF.md#when-a-loop-constrains-a-residue).

The [two triangles in the E3 letter](https://github.com/TheCosmicPattern/notes/blob/main/tex/E3_Cographic_Holonomy_SLAM_Letter.tex) show why such a lower bound needs a separate attainment test. The best combined circuit estimate is 4. Enforcing the same rotation on both routes gives minimum cost 8. The Wilson estimate above uses a specified filling in place of a proposed correction.

**The topology participates.** On a periodic lattice of side length $L\ge2$, put $R=\mathrm{diag}(-1,-1,1,\ldots,1)\in SU(N)$ on precisely the positive first-axis links crossing from $x_1=L-1$ to $x_1=0$, with every other positive link the identity. All elementary plaquettes have identity product: those crossing this seam in the first-axis direction encounter $R$ and $R^{-1}$, and the other plaquettes contain only identities. Yet a word winding once around the first periodic axis has product $R$ and $s_C=4/N$. Consequently no identity formed from conjugated elementary plaquettes can fill that word in this scene. Local action zero does not identify the global holonomy. This is a configuration-wise theorem, and the distinction survives arbitrary lattice side lengths. [The worked run](examples/worked_run.py) exercises it exactly on finite lattices. No relation between the probability of these configurations and the physical-clock spectral gap is asserted by this calculation.

## The nonuniform plaquette: exact admissible holonomy region

The manuscript's uniform overlap bound $r \le 1/2$ is a sufficient scene, not the full positive-semidefinite region. Retain the four magnitudes $r_1, r_2, r_3, r_4 \ge 0$ in cyclic edge order and the actual loop phase $\theta$ (when an edge vanishes its phase is irrelevant). The four unit-diagonal Hermitian Gram slots, with nonedges zero, can be reordered by the bipartition of $C_4$ to give

$$G = \begin{pmatrix} I_2 & A \\ A^* & I_2 \end{pmatrix},$$

where $A$ has entries of the four magnitudes, with $|\det A|^2 = r_1^2 r_3^2 + r_2^2 r_4^2 - 2 r_1 r_2 r_3 r_4 \cos\theta$. Completing the square in the first block proves $G \succeq 0$ iff $I_2 - A^* A \succeq 0$. The latter is a Hermitian $2 \times 2$ matrix; its two real eigenvalues are nonnegative iff their sum and product are nonnegative. Therefore the exact region is

$$\sum_{i=1}^4 r_i^2 \le 2, \qquad 1 - \sum_{i=1}^4 r_i^2 + r_1^2 r_3^2 + r_2^2 r_4^2 - 2 r_1 r_2 r_3 r_4 \cos\theta \ge 0.$$

Strict inequalities characterize positive definiteness (the identity block is strictly positive). This is a necessary and sufficient Schur return for **every nonuniform** plaquette, not only a determinant sign test. For example all magnitudes 4/5, θ=π gives determinant 49/625>0 but trace of the Schur complement −14/25: the determinant alone accepts an indefinite Gram even though every individual magnitude is below one.

For equal r, a diagonal unitary gauge reduces the loop to equal edge phases θ/4, and the four Fourier eigenvalues are 1+2r cos((θ+2πj)/4), j=0,1,2,3. Equivalently the largest squared singular value of A is 2r²(1+|cos(θ/2)|), so positivity requires and suffices that this be at most one. At flat holonomy θ=0 this gives r≤1/2; at θ=π it gives r≤1/√2. At r=3/5 the exact criterion is cosθ≤−113/162. The flat twin fails, the fully frustrated twin passes. Thus the attained phase relation increases the admissible overlap **without making the four edges equal by assumption**.

The [Lean proof](lean/YangMillsKernel/SweepAndCommutator.lean) checks the sign once the factors are supplied. The [exact calculation](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/tools/check_relational_returns.py) tests the finite Gram conditions. A continuum gauge measure would require more.

## When more contacts participate than a plaquette

Take [five unit vectors](https://github.com/TheCosmicPattern/yang-mills/issues/2), an orthogonal pair and an orthogonal triple. Their cross inner products form

$$A=q\begin{pmatrix}1&1&1\\1&i&z\end{pmatrix},\qquad q\ge0.$$

At $q^2=2/7$ the first diagonal of $7(I-AA^*)$ is one. Completing the square in its determinant gives the entire allowed disk

$$3-2|z|^2-4|1+i+z|^2=1/3-6|z+2(1+i)/3|^2\ge0.$$

Zero is excluded. If only the phase is free, $z=x+iy$ with $|z|=1$, the disk cuts out the arc $x+y\le-11/8$. The choice $-1$ fails and $(-3-4i)/5$ works. [YM6](arxiv_submission/anc/verify_yang_mills_commutator_and_sweep.py) checks the same three loops in both cases. Every loop works separately.

**How large can the common multiplier be?** On the unit circle, $AA^*$ has equal diagonal entries $3q^2$ and off-diagonal magnitude $q^2|1+i+z|$. Its largest eigenvalue is at least $q^2(2+\sqrt2)$ by the reverse triangle inequality. Equality for $q>0$ requires $z=-(1+i)/\sqrt2$. Thus the sharp multiplier is $1/\sqrt{2+\sqrt2}$. At this value the block Gram matrix is positive semidefinite and so has a vector realization.

The first two columns alone impose the same upper limit. At that limit, pairing the last column separately with each of them requires $|1+z|,|i+z|\le\sqrt2$, or $x,y\le0$. Even using **one** phase throughout these separate checks still leaves a quarter circle. Requiring a common realization selects one point. The best scale survived the local test. Almost every proposed witness for that scale failed.

With $n$ fixed unit phases summing to $S$ below a row of ones, the same argument gives $q^2(n+1+\big||S|-1\big|)\le1$ for the existence of one additional unit phase. When $S=0$ every phase attains the same maximum. Otherwise only $-S/|S|$ does.

For unit-diagonal Hermitian Gram data with genuinely zero within-group off-diagonals, let the cross-contact matrix be an arbitrary complex $m\times n$ matrix $A$. The actual positivity condition for the entire $G=\left(\begin{smallmatrix}I_m&A\\ A^*&I_n\end{smallmatrix}\right)$ is $I_n-A^*A\succeq0$ by completing the square. For every nonempty column selection $S$, this is equivalent to the joint inequalities

$$\sum_{T\subseteq S}(-1)^{|T|}
       \sum_{\substack{R\subseteq\{1,\dots,m\}\\ |R|=|T|}}
             |\det A_{R,T}|^2\ \ge 0.$$

The empty determinant is one. Indeed expanding the principal determinant of $I-A_S^*A_S$ in identity entries gives the alternating sum of principal minors of $A_S^*A_S$; Cauchy–Binet gives the displayed squares. A Hermitian matrix is positive semidefinite iff all its principal minors are nonnegative: the forward implication follows by restriction; conversely the coefficients of $\det(tI+H)$ are sums of these minors, hence that polynomial is strictly positive for $t>0$ and $H$ has no negative eigenvalue. This recovers the four-contact calculation when $m=n=2$ and retains the phases and magnitudes through the actual minors at arbitrary size. The within-group off-diagonal entries here are **known zeros**. Leaving them unread changes the problem. These finite inequalities give no uniform continuum estimate.

## When the omitted contacts are unread rather than zero

Suppose the specified entries of a partial Hermitian matrix form a finite graph, with all diagonal entries positive and known. If the vertices can be removed so that each one's remaining neighbors form a clique, a positive semidefinite completion exists exactly when each specified clique is positive semidefinite. The least rank is the largest clique rank $d$.

Indeed any completion restricts to those cliques. Conversely restore vertices in reverse order in $\mathbb C^d$. Realize the new vertex with its neighbor clique. Equal Gram matrices give equal squared norms of **every** linear combination, so the map taking these neighbors to their already placed copies is a well-defined isometry of spans. Extend it to a unitary and use it to place the new vector. This works even for singular overlaps.

For the flat four-loop with edge overlaps $3/5$, setting both diagonals across the square to zero fails the Schur test. Leaving them unread permits $(2/5)I+(3/5)\mathbf1\mathbf1^*$, positive definite. Can we reduce its rank? The loop alone has no such removal order. Its edges can even pass separately while $1,1,1,-1$ demand that a unit vector equal its negative. The [same obstruction](#can-a-forced-phase-still-fail) can hide inside a larger Gram matrix. These tests concern vector realizations. A continuum gauge measure requires more.

<a id="exact-completion-and-least-rank-of-a-four-contact-loop"></a>

### Which collections of Gram contacts can share an unread overlap?

Call the two endpoints $u,v$. Their unit neighbors $j\in J$ have prescribed overlaps $a_j=G_{uj}$ and $b_j=G_{vj}$ of magnitude at most one. Leave $c=G_{uv}$ and the contacts among neighbors unread. Two neighbors give the four-loop. For any nonempty $J$ the allowable overlaps form

$$\bigcap_{j\in J}\{c\in\mathbb C:|c-a_j\overline{b_j}|^2\le(1-|a_j|^2)(1-|b_j|^2)\}.$$

Eliminate each neighbor’s diagonal entry one. Its triangle is positive semidefinite exactly when the product of the remaining diagonal entries $1-|a_j|^2,1-|b_j|^2$ is at least the squared off-diagonal magnitude shown above. Conversely, fix $c$ in every disk. Realize the two endpoint vectors once. Place each triangle by the isometry above in dimension equal to the maximum triangle rank. No prescribed entry joins two neighbors. This works even for infinitely many neighbors.

**Test every subfamily of at most three disks. Pairs alone can miss an obstruction.** If the intersection is empty, some finite subfamily has empty intersection by compactness of any one disk. Take a minimal such family. If there are at least four members, choose $x_j$ in all but the $j$th. Among any four points in the plane there is an affine dependence. Normalizing its positive and negative parts separately gives a point in the convex hulls of two disjoint subcollections. For every disk one subcollection avoids its omitted index. Convexity puts this point in every disk, a contradiction.

The failure of two-at-a-time checks occurs with rational complex contacts. Take $a_j=5/7$ and $b_j=(5/7)\overline{\omega_j}$ for $\omega_j=1,-3/5+4i/5,-3/5-4i/5$. The three disk centers have modulus $25/49$ and radii $24/49$. Every two centers have squared distance at most $2000/2401$, below the squared sum of radii $2304/2401$, so every two disks intersect. But weights $3/8,5/16,5/16$ average the centers to zero. Their weighted mean squared distance from any putative common $c$ is $|c|^2+625/2401$, larger than the common squared radius $576/2401$. All three cannot coexist. Every prescribed contact is individually admissible and every two-neighbor subscene is realizable.

Each triangle has rank one plus its Schur rank. Rank one throughout requires unit magnitudes with identical centers and then suffices. Otherwise the least rank is two at a common boundary point and three if the disks intersect without one. A zero radius fixes the candidate. For two different positive-radius circles test their at most two intersections against every other boundary. Identical circles already agree. In the flat $3/5$ example, $c=1$ is on both boundaries. Setting the other unread diagonal across the square to one gives rank two.

### Can one more measurement make a contradiction harder to find?

Count neighbors. Keep both endpoints, the prescribed overlaps and any additional requirement fixed. A failure is **minimal** when deleting any one neighbor restores a realization. How many neighbors can a minimal failure need?

| Requirement for the common overlap | Any dimension | Dimension at most two |
|---|---:|---:|
| Magnitude unread | 3 | 4 |
| Magnitude prescribed between zero and one, exclusive | No uniform bound | 3 |

The disk proof gives the first entry. The other three change the **same feasibility test**. A timing experiment supplies useful examples. Each point on a circle represents a phase, with no specified turn number. A known appointment in [the signed timing calculation](https://github.com/TheCosmicPattern/exact-residuals/blob/4b6047ecd5dd9183e66aba81198dde140f996d46/docs/PROOFS_AND_PLAYBOOKS.md#can-one-clock-explain-every-arrival) supplies additional information.

**Fix the magnitude.** Write $c=r e^{i\phi}$, $0<r<1$. Take $0\le\alpha\le\pi$ and set

$$s=\frac{1-r^2}{2(1-r\cos\alpha)},\qquad a_j=\sqrt s\,e^{i\theta_j},\quad b_j=\sqrt s.$$

Here $(1-r)/2\le s\le(1+r)/2$. The disk condition becomes

$$r^2+s^2-2rs\cos(\phi-\theta_j)\le(1-s)^2
\quad\Longleftrightarrow\quad \cos(\phi-\theta_j)\ge\cos\alpha.$$

A selection works exactly when its phases fit in one closed arc of width $2\alpha$. Place $n\ge3$ points at equal spacing and take $\alpha=\pi(1-2/n)$. The forbidden arcs are open, centered opposite each point with half-width one spacing. They cover the circle. Removing any one frees its center, including the two exact boundary contacts. Thus even at fixed $r$ a minimal failure can be arbitrarily large.

**Which magnitudes work if the observations stay fixed?** Let the largest gap between the given phases have angular length $g$ (one point gives $2\pi$). For a finite nonempty list the shortest covering arc has length $2\pi-g$. Its midpoint minimizes the greatest angular distance. Therefore at fixed $s$ every candidate $0\le\rho\le1$ is decided by

$$\rho^2+2s\rho\cos(g/2)+2s-1\le0.$$

This includes zero without assigning it a phase. Put $s=3/(7+\sqrt5)$ on the ten equally spaced phases. At $\rho=0$ every selection works. At $\rho=1/2$ each phase permits a distance of three spacings. The largest gap must be at least four. Deleting a point joins its two gaps. Thus a minimal failure has every gap smaller than four and every adjacent sum at least four. Four points have gaps $1,3,3,3$ or $2,2,3,3$ in some order. Marking a start and then forgetting it gives $10(4+6)/4=25$ choices. The adjacent sums total twenty, so at most five points occur. Equality forces alternating gaps adding to four, all two on an odd cycle. This gives just the even and odd positions. Three gaps below four cannot span ten.

**Limit the dimension.** For rank at most two we need the boundaries themselves. Two distinct circles have at most two common points. Each surviving point that fails can be excluded by one more neighbor. Equal circles already work, and a circle of radius zero leaves just its center. Hence four suffice.

For sharpness use the four points $(0,0),(2,0),(0,2),(2,4)$ divided by eight. Take the circle through each triple. Any three circles meet at the point in those three triples. Two circles have just their two defining shared points in common and each is absent from another circle. All four disks intersect by the three-disk test, so the least dimension is three.

These circles really come from Gram data. With center $z$ and radius $R$, each satisfies $|z|+R<1$. Take $|a|^2,|b|^2$ to be the two roots of

$$X^2-(1+|z|^2-R^2)X+|z|^2=0.$$

The discriminant is $((1-|z|)^2-R^2)((1+|z|)^2-R^2)>0$. The roots are nonnegative by their sum and product, less than one by the product and the value at one. Choose the relative phase so $a\overline b=z$.

**Impose both requirements.** Now one circle is already given. One different boundary and at most two exclusions suffice. Take $r=s=1/2$ with phases $0,2\pi/3,4\pi/3$. Each pair shares an endpoint at angular distance $\pi/3$ from both. No endpoint belongs to all three.

**When will a pair suffice?** Measure the half-width $J$ in grid spacings. Centers $i\ne j$ have a common endpoint precisely when $j-i\equiv\pm2J\pmod n$. A single endpoint can serve at most two distinct centers, since these must lie at distance $J$ from it. So the only other minimal failures are triangles of pairwise matches. Starting at $i$, the other two centers must be $i\pm2J$. They must be distinct grid positions and match each other. Equivalently, $2J$ must be an integer whose first positive multiple divisible by $n$ is the third. Each triangle then recurs from its three starts. At $n=10,J=3$ there are ten matching pairs, no triangles and $\binom{10}{2}-10=35$ minimal failures. Change $J$ by any nonzero amount smaller than half a spacing. All 45 pairs now fail, even if the windows grew.

### Can a forced phase still fail?

Keep the ten-place grid, $r=1/2$ and $s=3/(7+\sqrt5)$. Use neighbors at **0, 1, 2, 3, 4, 6**. Only the gap from 6 to 0 spans four places. The complementary arc forces phase 3. Every triangle fits. What could a measurement **between neighbors** still rule out?

Project each neighbor onto the span of the two endpoints. Their Gram matrix $E$ is invertible since $r<1$. Write $y_j=(a_j,b_j)^T$. The projections have Gram entries $p_{ij}=y_i^*E^{-1}y_j$. What remains perpendicular to the endpoints has length $\ell_j=\sqrt{1-p_{jj}}$. The triangle determinant is $(1-r^2)\ell_j^2$, so only 0 and 6 have zero length left. The four interior positions require a third dimension.

On the cycle $1,2,3,4,1$ now prescribe $G_{ij}=p_{ij}+\sigma_{ij}\ell_i\ell_j$ with signs $\sigma_{ij}=\pm1$. Equality in Cauchy–Schwarz forces the unit residuals to agree or reverse. A single reversal makes closure impossible in **any** dimension. Remove any edge and every assignment on the remaining path works. Restore it and exactly eight of the sixteen assignments work, those with positive product.

More generally, on the nonzero residuals every cycle product must be positive. Conversely propagate a sign from one vertex of each component. The cycle condition makes it independent of the path. Multiplying one extra unit vector by those signs and the respective lengths realizes all the constraints, with other contacts unread. Flipping a whole component leaves every edge unchanged. Thus on $m$ such vertices in $k$ components there are $2^{m-k}$ feasible edge patterns. At a zero residual either sign writes the same entry. It imposes no direction.

**Move one measurement.** Both `++--` and `+--+` close. Require agreement also on $1,3$ and only the first works. Move that requirement to $2,4$ and only the second works. The phase, sign counts and cycle product never changed. [Run the comparison](examples/worked_run.py) by constructing the assignments. Compare [the two moment towers](https://github.com/TheCosmicPattern/exact-residuals/blob/main/docs/PROOFS_AND_PLAYBOOKS.md#theorem-iii12--two-blind-moment-towers-neighbor-gap-equipoise-e--2gr-one-way-continuous-seam--cauchybinet-hankel-law). [Return to the workshop atlas](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#navigating-across-charts-chains-and-primordial-cleaves).
