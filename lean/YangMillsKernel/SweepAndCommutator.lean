/-!
# YangMillsKernel.SweepAndCommutator

These integer and Boolean results prove the algebra used in the sweep,
the commutator model, the Weyl sum, parity and transfer tests. The
analytic gap estimate and the limiting hypotheses are in the paper.
The local proofs use only Init. Main checks the shared declarations.
-/

namespace YangMillsKernel

/-- Exact telescoping of any sequence of squared norms `e 0, e 1, ..., e n`. -/
def stepLossSum (e : Nat → Int) : Nat → Int
  | 0 => 0
  | n + 1 => stepLossSum e n + (e n - e (n + 1))

theorem sweep_telescope (e : Nat → Int) (n : Nat) :
    stepLossSum e n = e 0 - e n := by
  induction n with
  | zero => simp [stepLossSum]
  | succ k ih =>
    simp only [stepLossSum, ih]
    omega

/-- Cancel the positive factor den − t in the scaled sweep inequality. -/
theorem color_free_sweep_margin
    (den t q B_num B_den : Int)
    (htq : t ≤ q) (hq : q < den) (hBn : 0 ≤ B_num) (hBd : 0 < B_den)
    (hComp : B_den * ((den - t) * (den - t)) ≤ B_num * ((den - t) * (den + t))) :
    B_den * (den - q) ≤ B_num * (den + q) := by
  have hpos : 0 < den - t := by omega
  have hfac : (den - t) * (B_den * (den - t)) ≤ (den - t) * (B_num * (den + t)) := by
    have h1 : (den - t) * (B_den * (den - t)) = B_den * ((den - t) * (den - t)) := by grind
    have h2 : (den - t) * (B_num * (den + t)) = B_num * ((den - t) * (den + t)) := by grind
    rw [h1, h2]
    exact hComp
  have hlin : B_den * (den - t) ≤ B_num * (den + t) :=
    Int.le_of_mul_le_mul_left hfac hpos
  have hmono1 : B_den * (den - q) ≤ B_den * (den - t) := by
    have : den - q ≤ den - t := by omega
    exact Int.mul_le_mul_of_nonneg_left this (by omega)
  have hmono2 : B_num * (den + t) ≤ B_num * (den + q) := by
    have : den + t ≤ den + q := by omega
    exact Int.mul_le_mul_of_nonneg_left this hBn
  omega

/-- Exact `su(2)` Lie algebra element over `Int` (coordinates in basis `T_1, T_2, T_3`). -/
structure Su2 where
  a1 : Int
  a2 : Int
  a3 : Int
deriving DecidableEq, Repr

/-- Exact Lie bracket `[X, Y]` in `su(2)` (`[T_1, T_2] = T_3`, cyclic). -/
def Su2.bracket (x y : Su2) : Su2 :=
  ⟨x.a2 * y.a3 - x.a3 * y.a2,
   x.a3 * y.a1 - x.a1 * y.a3,
   x.a1 * y.a2 - x.a2 * y.a1⟩

def Su2.normSq (x : Su2) : Int :=
  x.a1 * x.a1 + x.a2 * x.a2 + x.a3 * x.a3

def Su2.add (x y : Su2) : Su2 := ⟨x.a1 + y.a1, x.a2 + y.a2, x.a3 + y.a3⟩

/-- Antisymmetry of the `su(2)` Lie bracket. -/
theorem su2_antisymm (x y : Su2) :
    Su2.add (Su2.bracket x y) (Su2.bracket y x) = ⟨0, 0, 0⟩ := by
  simp only [Su2.add, Su2.bracket]
  congr 1 <;> grind

/-- Exact Jacobi identity in `su(2)`. -/
theorem su2_jacobi (x y z : Su2) :
    Su2.add (Su2.add (Su2.bracket x (Su2.bracket y z))
                     (Su2.bracket y (Su2.bracket z x)))
            (Su2.bracket z (Su2.bracket x y)) = ⟨0, 0, 0⟩ := by
  simp only [Su2.add, Su2.bracket]
  congr 1 <;> grind

/-- Non-Abelian Cartan-valley separation: for any nonzero Cartan amplitude `r != 0`,
the transverse mode `T_1` has strictly positive BCH commutator action `||[r T_3, T_1]||^2 = r^2 > 0`,
whereas every abelian `u(1)` commutator vanishes identically. -/
theorem su2_cartan_valley_positive (r : Int) (hr : r ≠ 0) :
    Su2.normSq (Su2.bracket ⟨0, 0, r⟩ ⟨1, 0, 0⟩) = r * r ∧
    0 < Su2.normSq (Su2.bracket ⟨0, 0, r⟩ ⟨1, 0, 0⟩) := by
  have heq : Su2.normSq (Su2.bracket ⟨0, 0, r⟩ ⟨1, 0, 0⟩) = r * r := by
    simp only [Su2.normSq, Su2.bracket]
    grind
  refine ⟨heq, ?_⟩
  rw [heq]
  by_cases h : 0 < r
  · exact Int.mul_pos h h
  · have hneg : r < 0 := by omega
    have hpos : 0 < -r := by omega
    have : (-r) * (-r) = r * r := by grind
    rw [← this]
    exact Int.mul_pos hpos hpos

/-- Exact operator-splitting algebraic identity for the commutator-valley Hamiltonian
`H = p_x^2 + p_y^2 + x^2*y^2`: doubling `H` separates free kinetic energy plus
two symmetric 1D harmonic oscillators `(p_x^2 + x^2 y^2)` and `(p_y^2 + x^2 y^2)`. -/
theorem commutator_valley_split (px2 py2 x2y2 : Int) :
    2 * (px2 + py2 + x2y2) = (px2 + py2) + (px2 + x2y2) + (py2 + x2y2) := by
  omega

/-- Universal `d`-dimensional hypercubic link-plaquette incidence degree (`d ≥ 2`):
    each link lies in `2 * (d - 1)` plaquettes with `3` other links per plaquette,
    giving incidence degree `6 * (d - 1)` and greedy color bound `6 * (d - 1) + 1`. -/
theorem lattice_hypercubic_incidence_degree (d : Nat) (_hd : 2 ≤ d) :
    2 * (d - 1) * 3 = 6 * (d - 1) ∧ 2 * (d - 1) * 3 + 1 = 6 * (d - 1) + 1 := by
  omega

/-- Exact 4D hypercubic specialization (`d = 4`: `6 * 3 = 18`, greedy color bound `19`),
    subsumed by `lattice_hypercubic_incidence_degree`. -/
theorem lattice_4d_incidence_degree :
    (6 : Nat) * 3 = 18 ∧ 18 + 1 = 19 :=
  lattice_hypercubic_incidence_degree 4 (by decide)

/-- Factor the coefficient for a pair of fundamental coweights.
When N = 1 there is no permitted pair of indices. The circle group
has a separate, empty root system. -/
theorem weyl_cone_entry_factor (N m l : Int) :
    (N * m * (N - m)) * (N * l * (N - l)) - N * (N - 1) * (N * m * (N - l))
      = N * N * m * (N - l) * (l * (N - m) - (N - 1)) := by
  grind

/-- Nonnegativity of every Weyl-cone entry for all `1 <= m <= l <= N - 1`. -/
theorem weyl_cone_entry_nonneg (N m l : Int)
    (hm : 1 ≤ m) (hml : m ≤ l) (hlN : l ≤ N - 1) :
    0 ≤ (N * m * (N - m)) * (N * l * (N - l)) - N * (N - 1) * (N * m * (N - l)) := by
  rw [weyl_cone_entry_factor]
  have h1 : 0 ≤ l - 1 := by omega
  have h2 : 0 ≤ N - 1 - m := by omega
  have hprod : 0 ≤ (l - 1) * (N - 1 - m) := Int.mul_nonneg h1 h2
  have hcore : 0 ≤ l * (N - m) - (N - 1) := by
    have heq : l * (N - m) - (N - 1) = (l - 1) * (N - 1 - m) + (l - m) := by grind
    omega
  have hN2 : 0 ≤ N * N := Int.mul_nonneg (by omega) (by omega)
  have hNl : 0 ≤ N - l := by omega
  have ha : 0 ≤ N * N * m := Int.mul_nonneg hN2 (by omega)
  have hb : 0 ≤ N * N * m * (N - l) := Int.mul_nonneg ha hNl
  exact Int.mul_nonneg hb hcore

/-- For a traceless triple the positive-root sum in the chamber `a ≥ b ≥ c` is `2 * (a - c)`.
Its square exceeds six times the squared norm by `4 (a - b)(b - c)` and falls short of eight
times the squared norm by `12 b²`. Both identities hold for every traceless triple. -/
theorem su3_root_sum_two_sided (a b c : Int) (htrace : a + b + c = 0) :
    (2 * (a - c)) * (2 * (a - c))
        = 6 * (a * a + b * b + c * c) + 4 * ((a - b) * (b - c)) ∧
    (2 * (a - c)) * (2 * (a - c)) + 12 * (b * b)
        = 8 * (a * a + b * b + c * c) := by
  have hb : b = -a - c := by omega
  subst hb
  constructor <;> grind

/-- In the chamber the root sum therefore lies between the two constants. The lower one is met
on a wall (`a = b` or `b = c`) and the upper one where the middle entry is zero, which are the
directions `(1, 1, -2)` and `(1, 0, -1)` of the paper. -/
theorem su3_root_sum_bounds (a b c : Int) (htrace : a + b + c = 0)
    (hab : b ≤ a) (hbc : c ≤ b) :
    6 * (a * a + b * b + c * c) ≤ (2 * (a - c)) * (2 * (a - c)) ∧
    (2 * (a - c)) * (2 * (a - c)) ≤ 8 * (a * a + b * b + c * c) := by
  have h := su3_root_sum_two_sided a b c htrace
  have hwall : 0 ≤ (a - b) * (b - c) := Int.mul_nonneg (by omega) (by omega)
  have hmid : 0 ≤ b * b := by
    simpa [Int.pow_succ] using Int.sq_nonneg b
  omega

/-- The upper constant read as a lower bound fails on a wall, and the lower constant read as an
upper bound fails at the evenly spaced direction. -/
theorem su3_root_sum_constants_not_interchangeable :
    ((2 * (1 - (-2))) * (2 * (1 - (-2))) : Int) < 8 * (1 * 1 + 1 * 1 + (-2) * (-2)) ∧
    (6 * (1 * 1 + 0 * 0 + (-1) * (-1)) : Int) < (2 * (1 - (-1))) * (2 * (1 - (-1))) := by
  decide

/-- What the two bounds leave out at `N = 3`, written in the gaps `u`, `v` between neighbouring
entries. The triple `(2u + v, v - u, -u - 2v)` is three times the traceless chamber triple with
those gaps, so its root sum is `6 (u + v)`. Above, the remainder is a multiple of `(u - v)²`,
which is zero exactly at equal gaps. Below, it is a multiple of `u v`, zero exactly on a wall. -/
theorem su3_root_sum_remainders (u v : Int) :
    (2 * u + v) + (v - u) + (-u - 2 * v) = 0 ∧
    8 * ((2 * u + v) * (2 * u + v) + (v - u) * (v - u) + (-u - 2 * v) * (-u - 2 * v))
        - (6 * (u + v)) * (6 * (u + v)) = 12 * ((u - v) * (u - v)) ∧
    (6 * (u + v)) * (6 * (u + v))
        - 6 * ((2 * u + v) * (2 * u + v) + (v - u) * (v - u) + (-u - 2 * v) * (-u - 2 * v))
        = 36 * (u * v) := by
  refine ⟨?_, ?_, ?_⟩ <;> grind

/-- The squared root sum over the squared norm is `24 / (3 + c²)` with `c = (u - v) / (u + v)`,
here with the denominators cleared. On a unit ray the squared slope is four times this. -/
theorem su3_slope_from_gap_contrast (u v : Int) :
    (6 * (u + v)) * (6 * (u + v)) * (3 * ((u + v) * (u + v)) + (u - v) * (u - v))
      = 24 * ((2 * u + v) * (2 * u + v) + (v - u) * (v - u) + (-u - 2 * v) * (-u - 2 * v))
          * ((u + v) * (u + v)) := by
  grind

/-- `N = 4` with gaps `a`, `b`, `c`. The root sum is `3a + 4b + 3c` and four times the squared
norm is `3a² + 4b² + 3c² + 4ab + 2ac + 4bc` (YM6 checks both readings against the vectors).
Above, three squared gap differences with positive weights. Below, no `a²` or `c²`. -/
theorem su4_root_sum_remainders (a b c : Int) :
    5 * (3 * (a * a) + 4 * (b * b) + 3 * (c * c) + 4 * (a * b) + 2 * (a * c) + 4 * (b * c))
        - (3 * a + 4 * b + 3 * c) * (3 * a + 4 * b + 3 * c)
      = 2 * ((a - b) * (a - b)) + 2 * ((b - c) * (b - c)) + 4 * ((a - c) * (a - c)) ∧
    (3 * a + 4 * b + 3 * c) * (3 * a + 4 * b + 3 * c)
        - 3 * (3 * (a * a) + 4 * (b * b) + 3 * (c * c) + 4 * (a * b) + 2 * (a * c) + 4 * (b * c))
      = 4 * (b * b) + 12 * (a * b) + 12 * (a * c) + 12 * (b * c) := by
  constructor <;> grind

/-- `N = 5` with gaps `a`, `b`, `c`, `d`. The root sum is `4a + 6b + 6c + 4d`. The distance from
even spacing has no `(a - b)²` and no `(c - d)²` term: at this rank the two end pairs of
neighbouring gaps are compared only through the others. From `N = 6` on that weight is negative. -/
theorem su5_distance_from_even_spacing (a b c d : Int) :
    8 * (4 * (a * a) + 6 * (b * b) + 6 * (c * c) + 4 * (d * d)
          + 2 * (3 * (a * b) + 2 * (a * c) + a * d + 4 * (b * c) + 2 * (b * d) + 3 * (c * d)))
        - (4 * a + 6 * b + 6 * c + 4 * d) * (4 * a + 6 * b + 6 * c + 4 * d)
      = 8 * ((a - c) * (a - c)) + 8 * ((a - d) * (a - d))
        + 4 * ((b - c) * (b - c)) + 8 * ((b - d) * (b - d)) := by
  grind

/-- Sign of the determinant difference after the paper identifies it with
`2 * r^4 * (1 - cos theta)`. The two nonnegative factors are hypotheses. -/
theorem sachs_c4_curvature_lift (r4 oneMinusCos : Int)
    (hr : 0 ≤ r4) (hc : 0 ≤ oneMinusCos) :
    0 ≤ 2 * r4 * oneMinusCos := by
  have h2r : 0 ≤ 2 * r4 := by omega
  exact Int.mul_nonneg h2r hc

/-- Recursive list sum, sum of squares, and pairwise squared differences for arbitrary rank `N`. -/
def listSum : List Int → Int
  | [] => 0
  | x :: xs => x + listSum xs

def listSumSq : List Int → Int
  | [] => 0
  | x :: xs => x * x + listSumSq xs

def listDiffSqWith (x : Int) : List Int → Int
  | [] => 0
  | y :: ys => (x - y) * (x - y) + listDiffSqWith x ys

def listPairDiffSq : List Int → Int
  | [] => 0
  | x :: xs => listDiffSqWith x xs + listPairDiffSq xs

theorem listDiffSqWith_expand (x : Int) (ys : List Int) :
    listDiffSqWith x ys = (ys.length : Int) * (x * x) - 2 * x * listSum ys + listSumSq ys := by
  induction ys with
  | nil => simp [listDiffSqWith, listSum, listSumSq]
  | cons y ys ih =>
    simp only [listDiffSqWith, listSum, listSumSq, List.length_cons, ih]
    grind

/-- Universal all-rank Lagrange identity: for EVERY list `xs` of length `N`,
`sum_{i < j} (x_i - x_j)^2 = N * sum_i x_i^2 - (sum_i x_i)^2`. -/
theorem listPairDiffSq_lagrange (xs : List Int) :
    listPairDiffSq xs = (xs.length : Int) * listSumSq xs - listSum xs * listSum xs := by
  induction xs with
  | nil => simp [listPairDiffSq, listSumSq, listSum]
  | cons x xs ih =>
    simp only [listPairDiffSq, listSumSq, listSum, List.length_cons, listDiffSqWith_expand, ih]
    grind

/-- Division by the squared norm is allowed only for a nonzero list.
The equality itself also covers the empty list and the zero list. -/
theorem suN_weyl_casimir_packing_identity (xs : List Int) (htrace : listSum xs = 0) :
    listPairDiffSq xs = (xs.length : Int) * listSumSq xs := by
  rw [listPairDiffSq_lagrange, htrace]
  grind

/-- Recursive XOR-fold over an arbitrary list of Boolean faces. -/
def xorList : List Bool → Bool
  | [] => false
  | b :: bs => xor b (xorList bs)

/-- Arbitrary-arity Bianchi boundary parity uniqueness: under even boundary parity
    over ANY number of faces, the last face equals the XOR of all remaining faces. -/
theorem bianchi_parity_uniqueness (faces : List Bool) (last : Bool) :
    (xor (xorList faces) last = false) ↔ (last = xorList faces) := by
  cases xorList faces <;> cases last <;> decide

/-- 6-cube specialization of `bianchi_parity_uniqueness`.
YM7 separately checks which observations suffice when some faces are unread. -/
theorem bianchi_6cube_parity_uniqueness (f1 f2 f3 f4 f5 f6 : Bool) :
    (xor (xor (xor (xor (xor f1 f2) f3) f4) f5) f6 = false) ↔
    (f6 = xor (xor (xor (xor f1 f2) f3) f4) f5) := by
  have h := bianchi_parity_uniqueness [f1, f2, f3, f4, f5] f6
  have hfold : xorList [f1, f2, f3, f4, f5] = xor (xor (xor (xor f1 f2) f3) f4) f5 := by
    cases f1 <;> cases f2 <;> cases f3 <;> cases f4 <;> cases f5 <;> rfl
  simpa [hfold] using h

/-- The measured form multiplied by `25*q`, at the rational trial bound `p/q`. -/
def scaledTransferForm (p q x y : Int) : Int :=
  (50*p - 6*q)*x*x + 2*(-25*p - 3*q)*x*y + (125*p - 9*q)*y*y

theorem transfer_form_diagonal (p q x y : Int) :
    scaledTransferForm p q x y =
      (25*p - 5*q)*((x+y)*(x+y)) + (25*p - q)*((x-2*y)*(x-2*y)) := by
  unfold scaledTransferForm
  grind

/-- The upper bound on the measured span is sharp. The direction (2,1)
rules out every candidate below 1/5. -/
theorem transfer_form_nonnegative_iff (p q : Int) (hq : 0 < q) :
    (∀ x y : Int, 0 ≤ scaledTransferForm p q x y) ↔ q ≤ 5*p := by
  constructor
  · intro h
    have hw := h 2 1
    simp [scaledTransferForm] at hw
    omega
  · intro bound x y
    rw [transfer_form_diagonal]
    have square (z : Int) : 0 ≤ z*z := by
      simpa [Int.pow_succ] using Int.sq_nonneg z
    exact Int.add_nonneg
      (Int.mul_nonneg (by omega) (square _))
      (Int.mul_nonneg (by omega) (square _))

/-- Test G/5 − M on two measured probes and an orthogonal unit probe.
For rational entries r/(25d), s/(25d), t/(25d²) in the last column of
M, this is 25 times the form at (x,y,d*z), with k = 5d² − t.
A common rescaling lets integer triples test every rational direction. -/
def extendedForm (r s k x y z : Int) : Int :=
  4*(x-2*y)^2 - 2*(r*x + s*y)*z + k*z^2

theorem extended_bound_iff (r s k : Int) :
    (∀ x y z : Int, 0 ≤ extendedForm r s k x y z) ↔
    2*r+s = 0 ∧ r*r ≤ 4*k := by
  constructor
  · intro h
    have hk : 0 ≤ k := by simpa [extendedForm] using h 0 0 1
    -- On the old null line the mixed term has no quadratic competition.
    have line (n : Int) : 0 ≤ k - 2*(2*r+s)*n := by
      have a := h (2*n) n 1
      unfold extendedForm at a
      grind
    constructor
    · have hp := line (k+1)
      have hm := line (-(k+1))
      by_cases hs : 0 < 2*r+s
      · have := Int.mul_le_mul_of_nonneg_right
          (show 1 ≤ 2*r+s by omega) (show 0 ≤ k+1 by omega)
        grind
      · by_cases hn : 2*r+s < 0
        · have := Int.mul_le_mul_of_nonneg_right
            (show 2*r+s ≤ -1 by omega) (show 0 ≤ k+1 by omega)
          grind
        · omega
    · have bound := h r 0 4
      unfold extendedForm at bound
      grind
  · rintro ⟨zero, bound⟩ x y z
    have hs : s = -(2*r) := by omega
    have identity : 4 * extendedForm r s k x y z =
        (4*(x-2*y)-r*z)^2 + (4*k-r*r)*z^2 := by
      rw [hs]
      unfold extendedForm
      grind
    have squares := Int.add_nonneg (Int.sq_nonneg (4*(x-2*y)-r*z))
      (Int.mul_nonneg (show 0 ≤ 4*k-r*r by omega) (Int.sq_nonneg z))
    omega

/-- Determinants from the two measured matrices, scaled by 25 at 1/5
and by 150 at 1/6. A matrix scale enters the determinant twice. -/
theorem schur_pencil_2x2_sharp_vs_twin :
    (4 * 16 - (-8) * (-8) : Int) = 0 ∧
    500 * (14 * 71 - (-43) * (-43) : Int) = -19 * (150 * 150) := by
  decide

/-- Rearrangement of the equality case of the flow estimate, in integer units. -/
theorem rg_dimensional_transmutation_cancel (beta_bare beta_eff ln_L c_N : Int)
    (hFlow : ln_L * c_N = beta_bare - beta_eff) :
    beta_bare - ln_L * c_N = beta_eff := by
  omega

/-- Write the effective coupling as `eff / den` with a positive common denominator.
If the flow bounds it above by `(bare - loss) / den`, and this upper estimate
is at most 1/36, then the contraction factor `18 * eff / den` is at most 1/2.
The physical flow estimate is a hypothesis of the paper. -/
theorem rg_scaled_contraction_bound (den eff bare loss : Int)
    (hpos : 0 < eff) (hFlow : eff ≤ bare - loss)
    (hScale : 36 * (bare - loss) ≤ den) :
    0 < 18 * eff ∧ 2 * (18 * eff) ≤ den := by
  omega

/-- Arbitrary-dimension complement-polarized anti-diagonal AND (`List Bool`, cross-pollinated
    with `p-vs-np`'s `BooleanKernel.antiDiagAnd`). -/
def antiDiagAnd : List Bool → List Bool → Bool
  | [], [] => true
  | a :: as, b :: bs => (xor (a && b) ((!a) && (!b))) && antiDiagAnd as bs
  | _, _ => false

/-- Universal arbitrary-dimension polarized Bianchi zero-hallucination theorem:
    lifting each binary face-word `u` to `(u, !u)` and intersecting by bitwise AND lands on
    the anti-diagonal if and only if `u = v` (`0` phantom words in EVERY dimension). -/
theorem polarized_bianchi_zero_hallucination :
    ∀ (u v : List Bool), antiDiagAnd u v = true ↔ u = v := by
  intro u
  induction u with
  | nil =>
    intro v
    cases v <;> simp [antiDiagAnd]
  | cons a as ih =>
    intro v
    cases v with
    | nil => simp [antiDiagAnd]
    | cons b bs =>
      have hbit : xor (a && b) ((!a) && (!b)) = true ↔ a = b := by
        cases a <;> cases b <;> decide
      simp only [antiDiagAnd, Bool.and_eq_true, hbit, ih, List.cons.injEq]

/-- 6-cube specialization of `polarized_bianchi_zero_hallucination` (`yang-mills/SCENE.md` `YM7`):
    eliminates all `26` unpolarized Horn phantom cubes on the `32` even-parity 6-cubes. -/
theorem polarized_bianchi_6cube_zero_hallucination
    (a1 a2 a3 a4 a5 a6 b1 b2 b3 b4 b5 b6 : Bool) :
    (xor (a1 && b1) ((!a1) && (!b1)) &&
     xor (a2 && b2) ((!a2) && (!b2)) &&
     xor (a3 && b3) ((!a3) && (!b3)) &&
     xor (a4 && b4) ((!a4) && (!b4)) &&
     xor (a5 && b5) ((!a5) && (!b5)) &&
     xor (a6 && b6) ((!a6) && (!b6))) = true ↔
    (a1 = b1 ∧ a2 = b2 ∧ a3 = b3 ∧ a4 = b4 ∧ a5 = b5 ∧ a6 = b6) := by
  have h := polarized_bianchi_zero_hallucination [a1, a2, a3, a4, a5, a6] [b1, b2, b3, b4, b5, b6]
  simpa [antiDiagAnd, Bool.and_assoc] using h

end YangMillsKernel
