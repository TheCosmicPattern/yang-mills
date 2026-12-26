# Gauge Fields, Plaquette Holonomy & Unread Contact Geometry

> **Navigation:** [`TheCosmicPattern`](https://github.com/TheCosmicPattern/TheCosmicPattern) › [`yang-mills`](README.md) › **`SCENE.md`** · [Worked Example](examples/worked_run.py) · [Reviewer Guide](FOR_REVIEWERS.md) · [Open Statements](OPEN_STATEMENTS.md)

This page traces what finite measurements establish in 4D Yang–Mills: from colored sweeps and commutator valleys (`YM1–YM7`), to [local Wilson plaquettes vs. flat global seams](#what-do-local-wilson-actions-discern-about-closed-words), to [exact nonuniform plaquette Schur regions](#the-nonuniform-plaquette-exact-admissible-holonomy-region), and finally to [arbitrary unread common-neighbor contact disks](#exact-completion-and-least-rank-of-a-four-contact-loop) (3-disk Helly feasibility and minimal realization rank `1/2/3`).

- **Native Scene:** Compact simple gauge group $G \in \{SU(2), SU(3)\}$ on the four-dimensional periodic Wilson lattice $n^4$, equipped with gauge-invariant cylinder observables $L^2(\mu_\beta)$, Osterwalder–Schrader reflection positivity, plaquette-disjoint colored conditional expectations $E_c$, and the non-Abelian BCH commutator defect $\mathcal{K}_{\mathrm{BCH}}(X,Y) = [X,Y]+O(3)$.
- **Excluded Carriers:** Finite groups ($E_q$ of order 32, $\mathrm{GL}(3,2)$ of order 168), indefinite forms $\langle f,Jf\rangle=\|f_+\|^2-\|f_-\|^2$, and profinite inverse limits change the group, the norm, or the underlying space of the Wilson problem.
- The update rule also matters. For three independent fair signs, refreshing exactly one per step with equal probabilities gives spectral gap $1/3$. Leave one sign untouched and that sign is a nonconstant observable with eigenvalue one. [YM5 compares both updates with an unequal scan that still visits every sign.](FOR_REVIEWERS.md#where-to-check-the-results)

| Admissible Scene | Reading / Operator | Target | Preserved Offset / Law | Explicit Failing Twin |
| :--- | :--- | :--- | :--- | :--- |
| Cylinder Hilbert space $P_0^\perp$ | Colored sweep $S = P_r \cdots P_1$ | Simultaneous Dirichlet form | Color-free bound $\frac{1-q}{1+q}$ & Neumann decoder (`Thm 1`) | Nearly parallel projections $q \to 1$ (`YM1`) |
| Weak-coupling flat Cartan valleys | BCH defect $\mathcal{K}_{\mathrm{BCH}} = [X,Y]+O(3)$ | Transverse estimate and two-channel gap | $4$/$12$ transverse oscillators on the named regular rays, slope $2\sqrt{2}$/$4\sqrt{2}$, $E_0 \ge \lvert a'_1\rvert$ (`Thm 2`) | $U(1)$ ($\mathcal{K}_{\mathrm{BCH}} \equiv 0$, $0$ modes, continuous spectrum, `YM2`–`YM3`) |
| Periodic four-dimensional lattice at $0<\beta<1/18$ | Heat-bath updates on disjoint links | Bounded plaquette action gives sweep contraction and correlation decay. The Wilson weight also gives a positive transfer operator. | $\|S-P_0\|_2\le18\beta$. With Wilson time-reflection positivity the gap is at least $-\log(18\beta)/a$. | A bounded circle-group action can have a negative transfer quadratic form (YM5). |
| 4D noncompact lattice Maxwell | Transverse 1-cochain $\ell_b$ | Massless Coulomb phase | $q_n \ge (1 - B_n)/(1 + B_n) \to 1$ (`Prop. 4`) | Non-Abelian commutator coupling (`YM4`) |
| All-$SU(N)$ Cartan sphere & RG tower | Weyl-cone $S(X)$, $C_4$ Sachs, $(\rho_m, \delta_m, \Lambda_m)$ | Universal non-Abelian confinement & scale guard | $S(X) \ge \sqrt{N(N-1)}\|X\|$, $\det G_{C_4} = 1 - 4r^2 + 2r^4(1-\cos\theta)$, $\Lambda_M N_M$ telescope | $SU(1)$ is trivial. The separate group $U(1)$ has no nonzero roots; $T_m=1$ hides $N_m=2^{-m} \to 0$ (`YM6`) |
| Faithful 10-role Weyl + Bianchi + Schur scene | Weyl-Casimir $\mathcal{S}_{\mathrm{Weyl}}$, $6$-cube Bianchi $O_{\mathbf{q}}$, $\lambda G - M$ | Exact $h^\vee=N$ packing & spectral Schur eversion | $2\mathcal{S}_{\mathrm{Weyl}}(X)=N\|X\|^2$; $0$ vs $26$ Horn hallucinations; $5$-face raw vs $1$-face minimal packing; sharp $\lambda=1/5$ | $U(1)^r$ gives $0$; unpolarized Horn adds $26$ cubes; $\lambda=1/6$ gives $\det=-19/500<0$ (`YM7`) |
| One blocked step | Ideal scale $L_*$, lattice scale $L=\lceil L_*\rceil$, step duration $aL$ | With the assumed Wilson estimate the centered transfer contracts by at most $1/2$. The continuum gap also requires convergence on a dense set of centered states. | In units of the limiting time, a step lasts $L/L_*$. At $L_*=5/2$ this is $6/5$. | For $c_1=0$ the upper estimate permits both a constant high coupling and one below $1/18$. YM7 checks both. |
| Weak-to-strong RG crossover | Non-perturbative block-RG trajectory | 4D continuum $SU(N)$ mass gap | Reflection-positive RG down to $\beta_{\mathrm{eff}} \le 1/36$ + OS/Mosco limit | Tracked `open` in `THEOREM_DAG.json` (`LTX-0`) |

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

### Can the choice of a later reading save an experiment?

An experiment here supplies one exact equilibrium joint probability for a chosen binary predicate before and after **one** update. For arbitrary refresh laws the least worst-case number is $2^n-1$, even choosing later predicates from earlier answers. The [parity witnesses](https://github.com/TheCosmicPattern/p-vs-np/blob/main/SCENE.md#which-witnesses-read-the-law) attain it.

Run a proposed shorter deterministic procedure at the uniform distribution on subsets. Every answer along that history is a linear functional of the law by conditioning on the refreshed set. Fewer than $2^n-1$ such equations leave a nonzero direction of total mass zero in their common kernel. Both sufficiently small signs of that change are probabilities since the starting law has full support. They reproduce each answer, hence the very choices of later questions, by induction. This is why [adaptive savings for finitely many correction rules](https://github.com/TheCosmicPattern/Rubicon#what-does-a-previous-answer-buy) need not persist for a whole simplex of laws. This calculation concerns the finite refresh model.

## What do local Wilson actions discern about closed words?

The preceding sections concern entries of a Gram matrix. In the native periodic Wilson lattice, the participants are instead actual $SU(N)$ link matrices. For an oriented closed word $C$ based at a vertex, write $U_C$ for its product and $s_C=1-\mathrm{Re}\mathrm{tr}(U_C)/N=\|U_C-I\|_F^2/(2N)$.

Suppose a word has an actual filling relation: it is the product of conjugates of oriented elementary plaquette words or their inverses, with $n_{Cp}$ occurrences of each plaquette. This is a certificate in the link-word algebra, not an area assigned by a planar projection. For a rectangular disk of elementary plaquettes it follows by successively adjoining cells, cancelling their common oriented edges and using paths from the base vertex for conjugation. Unitarity preserves the Frobenius discrepancy under conjugation, inversion and common multiplication. Telescoping the actual product therefore gives
$$\sqrt{s_C}\le\sum_p n_{Cp}\sqrt{s_p}.$$
With positive weights $w_p$ and any nonnegative coefficients $\alpha_C$ whose denominator below is positive, the same simultaneous relation gives
$$\sum_p w_p s_p\ \ge\
\frac{(\sum_C\alpha_C\sqrt{s_C})^2}
{\sum_p(\sum_C\alpha_C n_{Cp})^2/w_p}.$$
Indeed sum the word inequalities and apply Cauchy–Schwarz. Overlapping fillings charge each actual plaquette only through its accumulated occurrences. The bound is independent of commutativity, of the common gauge frame, and of whether one word contains another. It is the Wilson-action counterpart of the [joint rotation correction certificate](https://github.com/TheCosmicPattern/notes/blob/main/notes/E3_SLAM_HOLONOMY_BRIEF.md#when-a-loop-constrains-a-residue).

**The topology participates.** On a periodic lattice of side length $L\ge2$, put $R=\mathrm{diag}(-1,-1,1,\ldots,1)\in SU(N)$ on precisely the positive first-axis links crossing from $x_1=L-1$ to $x_1=0$, with every other positive link the identity. All elementary plaquettes have identity product: those crossing this seam in the first-axis direction encounter $R$ and $R^{-1}$, and the other plaquettes contain only identities. Yet a word winding once around the first periodic axis has product $R$ and $s_C=4/N$. Consequently no identity formed from conjugated elementary plaquettes can fill that word in this scene. Local action zero does not identify the global holonomy. This is a configuration-wise theorem, and the distinction survives arbitrary lattice side lengths. [The worked run](examples/worked_run.py) exercises it exactly on finite lattices. No relation between the probability of these configurations and the physical-clock spectral gap is asserted by this calculation.

## The nonuniform plaquette: exact admissible holonomy region

The manuscript's uniform overlap bound $r \le 1/2$ is a sufficient scene, not the full positive-semidefinite region. Retain the four magnitudes $r_1, r_2, r_3, r_4 \ge 0$ in cyclic edge order and the actual loop phase $\theta$ (when an edge vanishes its phase is irrelevant). The four unit-diagonal Hermitian Gram slots, with nonedges zero, can be reordered by the bipartition of $C_4$ to give

$$G = \begin{pmatrix} I_2 & A \\ A^* & I_2 \end{pmatrix},$$

where $A$ has entries of the four magnitudes, with $|\det A|^2 = r_1^2 r_3^2 + r_2^2 r_4^2 - 2 r_1 r_2 r_3 r_4 \cos\theta$. Completing the square in the first block proves $G \succeq 0$ iff $I_2 - A^* A \succeq 0$. The latter is a Hermitian $2 \times 2$ matrix; its two real eigenvalues are nonnegative iff their sum and product are nonnegative. Therefore the exact region is

$$\sum_{i=1}^4 r_i^2 \le 2, \qquad 1 - \sum_{i=1}^4 r_i^2 + r_1^2 r_3^2 + r_2^2 r_4^2 - 2 r_1 r_2 r_3 r_4 \cos\theta \ge 0.$$

Strict inequalities characterize positive definiteness (the identity block is strictly positive). This is a necessary and sufficient Schur return for **every nonuniform** plaquette, not only a determinant sign test. For example all magnitudes 4/5, θ=π gives determinant 49/625>0 but trace of the Schur complement −14/25: the determinant alone accepts an indefinite Gram even though every individual magnitude is below one.

For equal r, a diagonal unitary gauge reduces the loop to equal edge phases θ/4, and the four Fourier eigenvalues are 1+2r cos((θ+2πj)/4), j=0,1,2,3. Equivalently the largest squared singular value of A is 2r²(1+|cos(θ/2)|), so positivity requires and suffices that this be at most one. At flat holonomy θ=0 this gives r≤1/2; at θ=π it gives r≤1/√2. At r=3/5 the exact criterion is cosθ≤−113/162. The flat twin fails, the fully frustrated twin passes. Thus the attained phase relation increases the admissible overlap **without making the four edges equal by assumption**.

This calculation belongs to the finite Gram/Schur scene, not to the existence of a continuum Yang–Mills measure or uniform mass gap. It gives the actual native local condition to use before asking whether a blocking map preserves it. The finite determinant and sign identity in [SweepAndCommutator](lean/YangMillsKernel/SweepAndCommutator.lean) is a base reading; the block argument supplies the complete region. [Exact rational replay](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/tools/check_relational_returns.py).

## When more contacts participate than a plaquette

For unit-diagonal Hermitian Gram data with genuinely zero within-group off-diagonals, let the cross-contact matrix be an arbitrary complex $m\times n$ matrix $A$. The actual positivity condition for the entire $G=\left(\begin{smallmatrix}I_m&A\\ A^*&I_n\end{smallmatrix}\right)$ is $I_n-A^*A\succeq0$ by completing the square. For every nonempty column selection $S$, this is equivalent to the joint inequalities

$$\sum_{T\subseteq S}(-1)^{|T|}
       \sum_{\substack{R\subseteq\{1,\dots,m\}\\ |R|=|T|}}
             |\det A_{R,T}|^2\ \ge 0.$$

The empty determinant is one. Indeed expanding the principal determinant of $I-A_S^*A_S$ in identity entries gives the alternating sum of principal minors of $A_S^*A_S$; Cauchy–Binet gives the displayed squares. A Hermitian matrix is positive semidefinite iff all its principal minors are nonnegative: the forward implication follows by restriction; conversely the coefficients of $\det(tI+H)$ are sums of these minors, hence that polynomial is strictly positive for $t>0$ and $H$ has no negative eigenvalue. This recovers the four-contact calculation when $m=n=2$ and retains the phases and magnitudes through the actual minors at arbitrary size. It requires the stated absent intra-group contacts; an arbitrary Gram network must retain those entries too. The inequalities are a finite local admissibility relation, not a claim of scale-uniform continuum coercivity.

## When the omitted contacts are unread rather than zero

The preceding Gram theorem fixes nonedges to zero. If entries are instead **unread**, the question is positive-semidefinite completion. For a finite partial Hermitian matrix with positive diagonal, suppose its specified-entry graph admits an elimination ordering in which the remaining neighbors of each removed vertex form a clique. Then a positive-semidefinite completion exists exactly when every fully specified clique matrix is positive semidefinite. Moreover the least possible rank of a completion is the largest rank of those clique matrices.

To prove sufficiency at rank $d$ equal to that largest rank, first realize the remaining graph in $\mathbb C^d$ by induction along the elimination ordering. The removed vertex and its remaining neighbors give one fully specified clique matrix, hence have a Gram realization in $\mathbb C^d$. Its neighbor vectors have exactly the same Gram matrix as the already realized neighbor vectors. The linear map sending the former list to the latter is well-defined and isometric on their spans (the Gram matrix supplies every squared norm of a linear combination), and extends to a unitary of $\mathbb C^d$. Apply it to the new vertex vector. Its required entries now agree, without placing any constraint on the unread contacts. Continue until all vectors participate. Necessity and the rank lower bound follow by restriction to cliques. No inversion of a singular overlap matrix is needed. This argument is the finite chordal Gram completion mechanism stated with its actual elimination hypothesis.

For the four-contact loop with all observed magnitudes $3/5$ and flat phase, fixing both nonedges to zero fails the preceding Schur test. Leaving them unread instead permits the matrix with diagonal one and every off-diagonal $3/5$: it is $(2/5)I+(3/5)\mathbf1\mathbf1^*$ and is positive definite. On a four-loop, even positive-semidefinite edge cliques need not suffice: observed overlaps $1,1,1,-1$ force equal vectors along the first three contacts while the fourth requires opposite vectors. Thus the missing contacts, actual loop relation, and chosen completion rank all matter. This determines local admissibility, not whether a continuum gauge measure realizes these inner products or maintains a mass gap.

<a id="exact-completion-and-least-rank-of-a-four-contact-loop"></a>

### Which collections of Gram contacts can share an unread overlap?

Suppose two vertices 1 and 3 have an arbitrary nonempty collection $J$ of common neighbors, with unit diagonal and prescribed overlaps $a_j=G_{1j}$ and $b_j=G_{3j}$ for $j\in J$. The contact $c=G_{13}$ and all contacts among the common neighbors are unread. The four-contact loop is just the case of two common neighbors. Provided all read magnitudes are at most one, the full set of allowable $c$ is

$$\bigcap_{j\in J}\{c\in\mathbb C:|c-a_j\overline{b_j}|^2\le(1-|a_j|^2)(1-|b_j|^2)\}.$$

Eliminating the unit entry at each common neighbor gives a Schur matrix with these diagonal entries and upper-right entry $c-a_j\overline{b_j}$; positivity is exactly the corresponding closed disk. For fixed $c$, all triangles share the specified contact and admit a clique elimination ordering. The preceding Gram construction proves simultaneous sufficiency, including singular cases. It retains every specified occurrence rather than choosing incompatible realizations for different contacts.

**For feasibility it suffices to test every collection of at most three of the disks; testing every two is not sufficient.** To prove the first statement, suppose a minimal empty intersection has at least four members, and choose a point $x_j$ in all disks except the $j$th. Among any four of the points in the real plane there is an affine dependence; its nonzero positive and negative coefficients, separately normalized, give one point common to the convex hulls of disjoint subcollections. For every disk, at least one of those subcollections avoids its omitted index. Convexity places the common point in that disk, contradicting the empty intersection.

The failure of two-at-a-time checks occurs with rational complex contacts. Take $a_j=5/7$ and $b_j=(5/7)\overline{\omega_j}$ for $\omega_j=1,-3/5+4i/5,-3/5-4i/5$. The three disk centers have modulus $25/49$ and radii $24/49$. Every two centers have squared distance at most $2000/2401$, below the squared sum of radii $2304/2401$, so every two disks intersect. But weights $3/8,5/16,5/16$ average the centers to zero. Their weighted mean squared distance from any putative common $c$ is $|c|^2+625/2401$, larger than the common squared radius $576/2401$. All three cannot coexist. Every prescribed contact is individually admissible and every two-neighbor subscene is realizable.

The least possible rank is one if all read magnitudes are one and their centers coincide. Otherwise it is two exactly when **every disk boundary has a common point**, and three when the disks intersect but their boundaries do not all share a point. The clique rank theorem establishes this because each triangle's rank is one plus its Schur rank, and rank at most two is precisely a vanishing Schur determinant. To decide the boundary condition, if any radius is zero test its center throughout; if every boundary is the same nonzero circle it automatically holds; otherwise the intersection candidates of two distinct circle boundaries (at most two) must be tested against every remaining boundary. In the flat four-contact $3/5$ example, $c=1$ lies on both boundaries; setting the remaining unread contact to one realizes rank two, not the rank-four completion with all off-diagonals $3/5$.

This closes the feasibility and least dimension of the entire common-contact family, not arbitrary Gram graphs or continuum gauge measures. Specified zero contacts change the scene. The [moment-tower inertia calculation](https://github.com/TheCosmicPattern/exact-residuals/blob/main/docs/PROOFS_AND_PLAYBOOKS.md#theorem-iii12--two-blind-moment-towers-neighbor-gap-equipoise-e--2gr-one-way-continuous-seam--cauchybinet-hankel-law) likewise requires the full positive form, not a determinant sign. For how distinguishing unread contacts from prescribed zeros—and non-Abelian loop seams from flat local plaquettes—connects across the workshop, see the [Atlas primordial-cleave compass](https://github.com/TheCosmicPattern/TheCosmicPattern/blob/main/ATLAS.md#navigating-across-charts-chains-and-primordial-cleaves).

### Measuring an update through retained events

For the fair-sign model above, observe a nonempty product of signs indexed by $A$ and mark when it equals one. Under the stationary uniform law the probability of two successive marks is $(1+\lambda_A)/4$ by expanding the product of the two indicators. Thus the joint event counts alone recover the labelled eigenvalues and hence the entire subset law. This assumes access to each labelled event. Aggregating by the number of signs can hide which positions moved. The [affine witness calculation](https://github.com/TheCosmicPattern/p-vs-np/blob/main/SCENE.md#return-the-update-law-to-the-witness-count) computes the event probability in the other direction for arbitrary disjoint affine cells.
