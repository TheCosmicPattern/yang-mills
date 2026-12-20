# Scene-as-Carrier Audit — 4D Yang–Mills

- **Native Scene:** Compact simple gauge group $G \in \{SU(2), SU(3)\}$ on the four-dimensional periodic Wilson lattice $n^4$, equipped with gauge-invariant cylinder observables $L^2(\mu_\beta)$, Osterwalder–Schrader reflection positivity, plaquette-disjoint colored conditional expectations $E_c$, and the non-Abelian BCH commutator defect $\mathcal{K}_{\mathrm{BCH}}(X,Y) = [X,Y]+O(3)$.
- **Retired Carriers:** Finite groups ($E_q$ of order 32, $GL(3,2)$ of order 168 $\neq SU(3)$), indefinite complement inner products $\langle f, Jf\rangle = \|f_+\|^2 - \|f_-\|^2$, profinite inverse limits ($\neq \mathbb{R}^4$), and normalized one-block random scans ($O(1/V)$ dilution).

| Admissible Scene | Reading / Operator | Target | Preserved Offset / Law | Explicit Failing Twin |
| :--- | :--- | :--- | :--- | :--- |
| Cylinder Hilbert space $P_0^\perp$ | Colored sweep $S = P_r \cdots P_1$ | Simultaneous Dirichlet form | Color-free bound $\frac{1-q}{1+q}$ & Neumann decoder (`Thm 1`) | Nearly parallel projections $q \to 1$ (`YM1`) |
| Weak-coupling flat Cartan valleys | BCH defect $\mathcal{K}_{\mathrm{BCH}} = [X,Y]+O(3)$ | Transverse estimate and two-channel gap | $4$/$12$ transverse oscillators on the named regular rays, slope $2\sqrt{2}$/$4\sqrt{2}$, $E_0 \ge |a'_1|$ (`Thm 2`) | $U(1)$ ($\mathcal{K}_{\mathrm{BCH}} \equiv 0$, $0$ modes, continuous spectrum, `YM2`–`YM3`) |
| 4D periodic Wilson lattice ($\beta < 1/18$) | 19-color Dobrushin coupling | Volume-uniform transfer gap | $\|S - P_0\|_2 \le 18\beta$, gap $\ge -\log(18\beta)/a$ (`Thm 3`) | One-block random scan ($1/V$ dilution, `YM5`) |
| 4D noncompact lattice Maxwell | Transverse 1-cochain $\ell_b$ | Massless Coulomb phase | $q_n \ge (1 - B_n)/(1 + B_n) \to 1$ (`Prop. 4`) | Non-Abelian commutator coupling (`YM4`) |
| All-$SU(N)$ Cartan sphere & RG tower | Weyl-cone $S(X)$, $C_4$ Sachs, $(\rho_m, \delta_m, \Lambda_m)$ | Universal non-Abelian confinement & scale guard | $S(X) \ge \sqrt{N(N-1)}\|X\|$, $\det G_{C_4} = 1 - 4r^2 + 2r^4(1-\cos\theta)$, $\Lambda_M N_M$ telescope | $N=1$ ($U(1)$) gives $0$; $T_m=1$ hides $N_m=2^{-m} \to 0$ (`YM6`) |
| Faithful 10-role Weyl + Bianchi + Schur scene | Weyl-Casimir $\mathcal{S}_{\mathrm{Weyl}}$, $6$-cube Bianchi $O_{\mathbf{q}}$, $\lambda G - M$ | Exact $h^\vee=N$ packing & spectral Schur eversion | $2\mathcal{S}_{\mathrm{Weyl}}(X)=N\|X\|^2$; $0$ vs $26$ Horn hallucinations; $5$-face raw vs `WHEN` `L1c` packing (Cysouw/Idiatov/Haspelmath/Reiter); sharp $\lambda=1/5$ | $U(1)^r$ gives $0$; unpolarized Horn adds $26$ cubes; $\lambda=1/6$ gives $\det=-19/500<0$ (`YM7`) |
| Block-RG crossover scene | Flow $\beta_{\mathrm{eff}}(L) \le \beta - c_N \ln L$ into $\beta_{\mathrm{eff}} \le 1/36$ | Dimensional-transmutation continuum gap | Exact $\beta$-cancellation $m_{\mathrm{phys}} \ge (\log 2)e^{1/(36c_N)}\Lambda_{\mathrm{YM}} > 0$ (`Thm 7`, conditional) | Abelian $U(1)$ ($c_1=0$) never enters $\beta_{\mathrm{eff}} < 1/18$ (`YM7`) |
| Weak-to-strong RG crossover | Non-perturbative block-RG trajectory | 4D continuum $SU(N)$ mass gap | Reflection-positive RG down to $\beta_{\mathrm{eff}} \le 1/36$ + OS/Mosco limit | Tracked `open` in `THEOREM_DAG.json` (`LTX-0`) |

## The nonuniform plaquette: exact admissible holonomy region

The manuscript's uniform overlap bound r≤1/2 is a sufficient scene, not the full positive-semidefinite region. Retain the four magnitudes r₁,r₂,r₃,r₄≥0 in cyclic edge order and the actual loop phase θ (when an edge vanishes its phase is irrelevant). The four unit-diagonal Hermitian Gram slots, with nonedges zero, can be reordered by the bipartition of C₄ to give

    G = [[I₂, A], [A*, I₂]],

where A has entries of the four magnitudes, with |det A|²=r₁²r₃²+r₂²r₄²−2r₁r₂r₃r₄ cosθ. Completing the square in the first block proves G≥0 iff I₂−A*A≥0. The latter is a Hermitian 2×2 matrix; its two real eigenvalues are nonnegative iff their sum and product are nonnegative. Therefore the exact region is

    Σ_i r_i² ≤ 2,
    1−Σ_i r_i²+r₁²r₃²+r₂²r₄²−2r₁r₂r₃r₄ cosθ ≥ 0.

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

### Exact completion and least rank of a four-contact loop

For a unit-diagonal four-contact loop, let $a_j=G_{1j}$ and $b_j=G_{3j}$ for $j=2,4$. Both opposite contacts are unread. The admissible values of the single contact $c=G_{13}$ are precisely the intersection of these two closed complex disks:

$$|c-a_j\overline{b_j}|^2\le (1-|a_j|^2)(1-|b_j|^2),\qquad j=2,4,$$

provided the four read magnitudes are at most one. Indeed eliminating the unit entry at vertex $j$ in the triangle $(1,j,3)$ gives a $2\times2$ Schur matrix with diagonal $1-|a_j|^2,1-|b_j|^2$ and upper right $c-a_j\overline{b_j}$. Its positivity is exactly that disk. With $c$ fixed, the two triangles are the cliques of a graph with the elimination property above, so their joint positivity is sufficient, including singular cases. Equivalently the distance between the disk centers must not exceed the sum of the radii, allowing disks of radius zero.

Moreover the least possible rank is one if both triangles can have rank one simultaneously; otherwise it is two exactly when the disk boundaries meet, and three if the disks intersect but their boundaries do not. This follows from the attained clique rank result: each triangle has rank one plus the rank of its Schur matrix; rank at most two is exactly a vanishing determinant, including a zero-radius disk. Rank one requires all observed magnitudes to be one and the two centers to coincide. In the earlier flat $3/5$ example, take $c=1$ in both disks; choosing the remaining unread contact also equal to one realizes rank two, rather than the rank-four completion given above. The rank-two lower bound follows from any edge of magnitude $3/5$.

This closes feasibility and least dimension for the partially read four-contact Gram scene. The prescribed-zero scene has different conditions. Neither local completion supplies an independently unproved continuum measure or a scale-uniform mass gap.
