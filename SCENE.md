# Scene-as-Carrier Audit — 4D Yang–Mills

- **Native Scene:** Compact simple gauge group $G \in \{SU(2), SU(3)\}$ on the four-dimensional periodic Wilson lattice $n^4$, equipped with gauge-invariant cylinder observables $L^2(\mu_\beta)$, Osterwalder–Schrader reflection positivity, plaquette-disjoint colored conditional expectations $E_c$, and the non-Abelian BCH commutator defect $\mathcal{K}_{\mathrm{BCH}}(X,Y) = [X,Y]$.
- **Retired Carriers:** Finite groups ($E_q$ of order 32, $GL(3,2)$ of order 168 $\neq SU(3)$), indefinite complement inner products $\langle f, Jf\rangle = \|f_+\|^2 - \|f_-\|^2$, profinite inverse limits ($\neq \mathbb{R}^4$), and normalized one-block random scans ($O(1/V)$ dilution).

| Admissible Scene | Reading / Operator | Target | Preserved Offset / Law | Explicit Failing Twin |
| :--- | :--- | :--- | :--- | :--- |
| Cylinder Hilbert space $P_0^\perp$ | Colored sweep $S = P_r \cdots P_1$ | Simultaneous Dirichlet form | Color-free bound $\frac{1-q}{1+q}$ & Neumann decoder (`Thm 1`) | Nearly parallel projections $q \to 1$ (`YM1`) |
| Weak-coupling flat Cartan valleys | BCH defect $\mathcal{K}_{\mathrm{BCH}} = [X,Y]$ | Quantum confinement & gap | $4$/$12$ transverse oscillators, slope $2\sqrt{2}$/$4\sqrt{2}$, $E_0 \ge |a'_1|$ (`Thm 2`) | $U(1)$ ($\mathcal{K}_{\mathrm{BCH}} \equiv 0$, $0$ modes, continuous spectrum, `YM2`–`YM3`) |
| 4D periodic Wilson lattice ($\beta < 1/18$) | 19-color Dobrushin coupling | Volume-uniform transfer gap | $\|S - P_0\|_2 \le 18\beta$, gap $\ge -\log(18\beta)/a$ (`Thm 3`) | One-block random scan ($1/V$ dilution, `YM5`) |
| 4D noncompact lattice Maxwell | Transverse 1-cochain $\ell_b$ | Massless Coulomb phase | $q_n \ge (1 - B_n)/(1 + B_n) \to 1$ (`Prop. 4`) | Non-Abelian commutator coupling (`YM4`) |
| Weak-to-strong RG crossover | Cofinal continuum trajectory | 4D continuum $SU(N)$ mass gap | Physical-clock margin + OS/Mosco limit | Tracked `open` in `THEOREM_DAG.json` (`LTX-0`) |
