#!/usr/bin/env python3
"""
verify_yang_mills_commutator_and_sweep.py -- Rational and numerical checks for
Yang--Mills sweep coercivity, non-Abelian BCH commutator-valley separation
(SU(2)/SU(3) vs. U(1) failing twin), strong-coupling Dobrushin contraction, and
4D lattice Maxwell failing twin.

The programs distinguish exact identities from numerical comparisons.
  YM1. Color-free sweep inequality sum ||(I-P_i)f||^2 >= ((1-q)/(1+q)) ||f||^2
       (exact rational matrices) + failing twin: nearly parallel projections q->1.
  YM2. Numerical BCH plaquette defect and transverse slopes compared with
       their leading coefficient and root-space predictions:
       U(1): 0 modes, slope 0 (FAILING TWIN);
       SU(2): 4 modes, slope 2*sqrt(2);
       SU(3) regular sample (1,0,-1): 12 modes, slope 4*sqrt(2);
       SU(3) wall sample (1,1,-2): 8 modes, slope 2*sqrt(6).
  YM3. The 18-by-18 product Hermite basis gives a numerical ground energy
       and level spacing. The paper proves the lower bound by operator splitting.
  YM4. Exact 4D periodic lattice Maxwell transverse mode:
       exact discrete curl d*d l = 4 sin^2(pi/n) l and sweep lower bound
       q_n >= (1 - B_n)/(1 + B_n), B_n = (4/6) sin^2(pi/n) -> 0 as n -> inf.
  YM5. Exact strong-coupling 4D Wilson Dobrushin threshold: 6 plaquettes * 3
       links = 18 -> contraction c = 18*beta < 1 for beta < 1/18 and exact
       comparison with a uniform refresh of one of V independent fair signs (gap 1/V).
  YM6. Two-sided root-sum bounds at N=2..6 with both equality cases (the two
       SU(3) samples of YM2 are the extremes) and what each bound leaves out:
       above, squares over pairs of entries; below, products of two gaps.
       Signed four-link determinants and a constant ratio with shrinking
       numerator and denominator.
"""
from __future__ import annotations

if not __debug__:
    raise SystemExit("Refuse optimized Python: all checks must remain active.")


from fractions import Fraction
from itertools import permutations, product
import math
import sys


def check_ym1_color_free_sweep_exact():
    """YM1: Exact rational check of sum ||(I-P_i)f||^2 >= ((1-q)/(1+q)) ||f||^2."""
    # Two rank-1 orthogonal projections on R^2 at angle theta with cos(theta) = 3/5, sin(theta) = 4/5:
    # P1 = [[1,0],[0,0]], P2 = [[9/25, 12/25], [12/25, 16/25]].
    # S = P2 P1 has norm q = 3/5 on R^2 (common fixed space = {0} since theta != 0!).
    q = Fraction(3, 5)
    margin = (1 - q) / (1 + q)  # (2/5)/(8/5) = 1/4
    assert margin == Fraction(1, 4)

    def apply(M, v):
        return (M[0][0] * v[0] + M[0][1] * v[1], M[1][0] * v[0] + M[1][1] * v[1])

    def norm2(v):
        return v[0] * v[0] + v[1] * v[1]

    P1 = ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(0)))
    P2 = ((Fraction(9, 25), Fraction(12, 25)), (Fraction(12, 25), Fraction(16, 25)))
    I = ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)))

    def sub(A, B):
        return tuple(tuple(A[r][c] - B[r][c] for c in range(2)) for r in range(2))

    Q1, Q2 = sub(I, P1), sub(I, P2)
    # In these coordinates the excess over the sharp bound is a single square.
    for f in [(Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)),
              (Fraction(4), Fraction(2)), (Fraction(3), Fraction(1)), (Fraction(-1), Fraction(3))]:
        lhs = norm2(apply(Q1, f)) + norm2(apply(Q2, f))
        rhs = margin * norm2(f)
        assert lhs >= rhs, f"YM1 sweep bound failed: {lhs} < {rhs}"
        x, y = f
        assert lhs - (1 - q) * norm2(f) == Fraction(6, 25) * (x - 2*y)**2
        # Verify exact Pythagorean telescope ||f||^2 - ||P2 P1 f||^2 = ||Q1 f||^2 + ||Q2 P1 f||^2:
        p1f = apply(P1, f)
        sf = apply(P2, p1f)
        tele = norm2(apply(Q1, f)) + norm2(apply(Q2, p1f))
        assert tele == norm2(f) - norm2(sf), "YM1 Pythagorean telescope failed"

    bisector = (2, 1)
    loss = norm2(apply(Q1, bisector)) + norm2(apply(Q2, bisector))
    sharp = loss / norm2(bisector)
    assert sharp == 1 - q == Fraction(2, 5)

    # For unit directions u,v with inner product q, f=u+v has squared norm
    # 2(1+q). Each projection of f has squared norm (1+q)^2.
    q_twin = Fraction(999, 1000)
    margin_twin = (1 - q_twin) / (1 + q_twin)
    squared_norm = 2 * (1 + q_twin)
    relative_loss = 2 * (squared_norm - (1 + q_twin)**2) / squared_norm
    assert margin_twin == Fraction(1, 1999)
    assert relative_loss == Fraction(1, 1000) and margin_twin <= relative_loss < margin
    return (f"YM1 PASS: q={q}, guarantee {margin}, minimum {sharp} at (2,1). "
            f"At q={q_twin} the bisector has loss {relative_loss}, guarantee {margin_twin}.")


def check_ym2_bch_commutator_valley():
    """Check the BCH coefficient numerically and compare transverse slopes on three rays."""
    import numpy as np
    from scipy.linalg import expm

    s1 = np.array([[0, 1], [1, 0]], dtype=complex)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=complex)
    s3 = np.array([[1, 0], [0, -1]], dtype=complex)
    su2 = [-0.5j * s1, -0.5j * s2, -0.5j * s3]
    su3_lam = [
        np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]], dtype=complex),
        np.array([[0, -1j, 0], [1j, 0, 0], [0, 0, 0]], dtype=complex),
        np.array([[1, 0, 0], [0, -1, 0], [0, 0, 0]], dtype=complex),
        np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]], dtype=complex),
        np.array([[0, 0, -1j], [0, 0, 0], [1j, 0, 0]], dtype=complex),
        np.array([[0, 0, 0], [0, 0, 1], [0, 1, 0]], dtype=complex),
        np.array([[0, 0, 0], [0, 0, -1j], [0, 1j, 0]], dtype=complex),
        np.array([[1, 0, 0], [0, 1, 0], [0, 0, -2]], dtype=complex) / math.sqrt(3.0),
    ]
    su3 = [-0.5j * L for L in su3_lam]

    def zpe_slope(gens, ray=2):
        basis = [g / math.sqrt(float(np.real(np.trace(g.conj().T @ g)))) for g in gens]
        d = len(basis)
        H = basis[ray] if d >= 3 else basis[0]
        adH = np.zeros((d, d))
        for a in range(d):
            for b in range(d):
                c = H @ basis[b] - basis[b] @ H
                adH[a, b] = float(np.real(np.trace(basis[a].conj().T @ c)))
        # These named rays are diagonal in the given basis. Equal entries
        # force zero roots. A frequency threshold could erase a small split.
        diagonal = np.diag(H)
        assert np.array_equal(H, np.diag(diagonal))
        roots = [abs(a-b) for a in diagonal for b in diagonal if a != b]
        predicted = sorted([0.0]*(d-len(roots)) + [w*w for w in roots])
        squared = np.linalg.eigvalsh(adH.T @ adH)
        np.testing.assert_allclose(squared, predicted, rtol=1e-12, atol=0)
        return 2*len(roots), float(sum(roots)**2)

    slopes = []
    for generators, ray, modes, square in (
        ([np.array([[1j]])], 0, 0, 0), (su2, 2, 4, 8),
        (su3, 2, 12, 32), (su3, 7, 8, 24),
    ):
        count, observed = zpe_slope(generators, ray)
        assert count == modes and abs(observed - square) < 1e-12
        slopes.append((count, observed, observed - square))

    # Check leading g^4 Wilson plaquette commutator ratio at g = 0.05:
    g, remainders = 0.05, {}
    for name, N, X, Y, exp_hs2 in [
        ("U(1)", 1, np.array([[1j]]), np.array([[1j]]), 0.0),
        ("SU(2)", 2, su2[0], su2[1], 0.5),
        ("SU(3)", 3, su3[0], su3[3], 0.125),
    ]:
        Up = expm(g * X) @ expm(g * Y) @ expm(-g * X) @ expm(-g * Y)
        wilson = 1.0 - float(np.real(np.trace(Up))) / N
        pred = (g**4) * exp_hs2 / (2.0 * N)
        remainders[name] = wilson - pred
        assert abs(remainders[name]) < (1e-3 * pred if pred else 1e-15)
    return (f"YM2 PASS: U(1), SU(2), SU(3) regular and wall numerical "
            f"(modes, squared slope, deviation) {slopes}. "
            f"Wilson loss minus leading term at g={g}: {remainders}.")


def check_ym3_commutator_hamiltonian_gap():
    """Compute the low Ritz values for the two-channel Hamiltonian and the free control."""
    import numpy as np

    M = 18
    # Squaring can pass through level M and return to M-1. Keep that level
    # until both products are formed, then restrict to the trial space.
    a = np.zeros((M + 1, M + 1))
    for n in range(1, M + 1):
        a[n - 1, n] = math.sqrt(n)
    x_op = (a + a.T) / math.sqrt(2.0)
    p2_op = (-(a.T - a) @ (a.T - a) / 2.0)[:M, :M]
    x2_op = (x_op @ x_op)[:M, :M]
    # A sign error can preserve every diagonal entry. Check the two-level
    # hops too, from the ladder coefficients rather than another matrix square.
    level = np.arange(M)
    hop = np.sqrt((level[:-2]+1)*(level[:-2]+2))/2
    off = np.diag(hop, 2) + np.diag(hop, -2)
    for squared_op, sign in ((x2_op, 1), (p2_op, -1)):
        np.testing.assert_allclose(squared_op, np.diag(level + 0.5) + sign*off, rtol=1e-14, atol=0)
    I = np.eye(M)
    H = np.kron(p2_op, I) + np.kron(I, p2_op) + np.kron(x2_op, x2_op)
    # If we had cut off the intermediate level M before squaring, the
    # last diagonal term would lose the excursion through it, of size M/2.
    early = x_op[:M, :M] @ x_op[:M, :M]
    assert np.isclose(x2_op[-1,-1] - early[-1,-1], M/2, rtol=1e-14, atol=0)
    # The first two min–max lower bounds in the paper apply to every
    # conforming trial basis. Only the ground level has a trial upper
    # bound of 5/4. The difference of Ritz values is a numerical result.
    ground, first = map(float, np.linalg.eigvalsh(H)[:2])
    assert math.isclose(H[0,0], 5/4, rel_tol=1e-14)
    assert 1 < ground <= H[0,0] and first > 3/2
    free = float(np.linalg.eigvalsh(np.kron(p2_op, I) + np.kron(I, p2_op))[0])
    assert 0 < free < 1/4 < first-ground
    return (f"YM3 PASS: {M} Hermite states per axis, numerical Ritz values {ground}, "
            f"{first}, spacing {first-ground}, free ground Ritz value {free}.")


def check_ym4_4d_maxwell_failing_twin():
    """Check the periodic mode in the exact field of 2*cos(2*pi/n)."""
    # Each (a,b) denotes a+b*sqrt(d). The doubled cosine has initial
    # values 2 and u. The recurrence must also hold across the seam.
    for n, d, u in ((4, 0, (0, 0)), (6, 0, (1, 0)), (8, 2, (0, 1)), (12, 3, (0, 1))):
        def times(a, b):
            return a[0]*b[0]+d*a[1]*b[1], a[0]*b[1]+a[1]*b[0]

        wave = [(2, 0), u]
        while len(wave) < n:
            x, y = times(wave[-1], u)
            a, b = wave[-2]
            wave.append((x-a, y-b))
        assert tuple(map(sum, zip(*(times(v, v) for v in wave)))) == (2*n, 0)
        for i, v in enumerate(wave):
            before, after = wave[i-1], wave[(i+1) % n]
            laplacian = tuple(2*z-a-b for z, a, b in zip(v, before, after))
            assert laplacian == times(v, (2-u[0], -u[1]))
        # B=(2-u)/6, so the bound is (4+u)/(8-u).
        if n == 12:
            assert times((35, 12), (8, -1)) == (4*61, 61)
    return "YM4 PASS: exact periodic modes at n=4,6,8,12. At n=12 the sweep bound is (35+12 sqrt(3))/61."


def check_ym5_strong_coupling_and_dilution_twin():
    """YM5: Exact 4D Dobrushin incidence degree 18 (beta < 1/18) + O(1/V) volume-dilution twin."""
    # Each link in Z^4 lies in 2*(4-1) = 6 plaquettes, each with 3 other links:
    deg = 6 * 3
    assert deg == 18
    beta = Fraction(1, 24)
    c = deg * beta
    assert c == Fraction(3, 4) < 1
    # Uniform, unequal and missing refreshes on the same three independent signs.
    # A state's bits encode its minus signs. A subset product is negative when
    # an odd number of its signs are negative. These eight products form a basis.
    for weights, expected_gap in (((1, 1, 1), Fraction(1, 3)),
                                  ((3, 2, 1), Fraction(1, 6)),
                                  ((3, 3, 0), Fraction(0))):
        size = 1 << len(weights)
        total = sum(weights)
        nonconstant = []
        for subset in range(size):
            values = [(-1)**bin(state & subset).count("1") for state in range(size)]
            # Refreshing one fair sign leaves it alone or flips it with equal probability.
            after = [Fraction(sum(weight * (values[state] + values[state ^ (1 << i)])
                                  for i, weight in enumerate(weights)), 2 * total)
                     for state in range(size)]
            touched = sum(weight for i, weight in enumerate(weights) if subset & (1 << i))
            eigenvalue = 1 - Fraction(touched, total)
            assert after == [eigenvalue * value for value in values]
            if subset:
                nonconstant.append(after[0])  # Every product equals 1 at the all-plus state.
        assert 1 - max(nonconstant) == expected_gap
    # The coefficients at charges 1 and 2 of 1+(cos(theta)-cos(2 theta))/100.
    # With beta=1/20, |log(W)|/beta <= 20*(1/50)/(1-1/50).
    assert Fraction(20, 49) < 1 and 18 * Fraction(1, 20) < 1
    def weight(cos_theta):
        return 1 + Fraction(cos_theta - (2*cos_theta**2 - 1), 100)

    # For this cosine polynomial of degree two, these samples recover its
    # signed Fourier coefficients exactly (including the factor of two).
    w0, wpi, whalf = weight(1), weight(-1), weight(0)
    coefficients = {1: (w0-wpi)/4, 2: (w0+wpi-2*whalf)/8}
    for side in range(3, 13):
        start, end = (0, 0), (1, 0)
        links = [(start, end, -2)]
        for y in (1, side-1):
            path = (start, (0, y), (1, y), end)
            links.extend((u, v, 1) for u, v in zip(path, path[1:]))
        assert len({frozenset((u, v)) for u, v, charge in links}) == 7
        divergence = {}
        for u, v, charge in links:
            divergence[u] = divergence.get(u, 0) + charge
            divergence[v] = divergence.get(v, 0) - charge
        assert not any(divergence.values())
        multiplier = math.prod(coefficients[abs(charge)] for u, v, charge in links)
        assert multiplier == -Fraction(1, 200)**7
    return (f"YM5 PASS: sweep bound {c}; independent-sign refresh gaps 1/3, 1/6 and 0; "
            "bounded non-Wilson weight has a negative transfer form")


def check_ym6_all_sun_weyl_cone_sachs_and_rg_cocycle():
    """YM6: Universal all-SU(N) Weyl-cone confinement (N=2..6 vs N=1), C4 Sachs holonomy,
    and denominator-free RG balance cocycle vs scale-escape failing twin."""
    # 1. The positive-root sum S(X) = sum_{i<j} |x_i - x_j| of a traceless diagonal
    # obeys N(N-1)||X||^2 <= S(X)^2 <= (N(N^2-1)/3)||X||^2, both constants attained.
    def root_sum(x):
        return sum(abs(a - b) for i, a in enumerate(x) for b in x[i + 1:])

    squared_slopes = {}
    for N in range(2, 7):
        w = [[N - m] * m + [-m] * (N - m) for m in range(1, N)]
        # In the chamber x_i occurs with a plus sign N-i times and a minus sign
        # i-1 times, so S is the pairing with rho = (N-1, N-3, ..., 1-N).
        rho = [N - 1 - 2 * i for i in range(N)]
        low, top = N * (N - 1), sum(v * v for v in rho)
        assert 3 * top == N * (N * N - 1) and sum(rho) == 0 and root_sum(rho) == top
        reach = 3 if N < 5 else 2
        trials = [head + (-sum(head),) for head in product(range(-reach, reach + 1), repeat=N - 1)]
        # The box is too small to hold rho at N = 6. Add it and the two extreme
        # coweights in a shuffled order, so each equality case is met at every N.
        trials += [tuple(rho[1:] + rho[:1]), tuple(w[0][::-1]), tuple(w[-1][1:] + w[-1][:1])]
        on_wall = evenly_spaced = short_coefficient_refused = 0
        pairs = [(m, l) for m in range(1, N) for l in range(m, N)]
        # Gap-difference weights of the upper remainder. They are forced by the
        # products of two different gaps, so there is no second choice to try.
        weight = {(m, l): Fraction(m * (N - l) * (3 * l * (N - m) - (N * N - 1)), 3)
                  for m, l in pairs if m < l}
        for x in trials:
            norm2 = sum(v * v for v in x)
            if not norm2:
                continue
            chamber = sorted(x, reverse=True)
            s = root_sum(x)
            assert s == sum(r * v for r, v in zip(rho, chamber))
            assert low * norm2 <= s * s <= top * norm2
            # What each bound leaves out, as equations. Above: squares over pairs
            # of entries, which is top times the squared distance to the ray of rho.
            gap = [a - b for a, b in zip(chamber, chamber[1:])]
            above = sum((rho[i] * chamber[j] - rho[j] * chamber[i]) ** 2
                        for i in range(N) for j in range(i + 1, N))
            # Below: products of two gaps. The square of the first or the last gap
            # has coefficient zero and every mixed product a positive one.
            below = sum((1 + (m < l)) * m * (N - l) * ((l - 1) * (N - 1 - m) + (l - m))
                        * gap[m - 1] * gap[l - 1] for m, l in pairs)
            assert top * norm2 - s * s == above and s * s - low * norm2 == below
            assert above + below == Fraction(N * (N - 1) * (N - 2), 3) * norm2
            # The norm and the root sum themselves, read from the gaps alone.
            assert s == sum(m * (N - m) * gap[m - 1] for m in range(1, N))
            assert N * norm2 == sum((1 + (m < l)) * m * (N - l) * gap[m - 1] * gap[l - 1]
                                    for m, l in pairs)
            assert above == sum(w * (gap[m - 1] - gap[l - 1]) ** 2 for (m, l), w in weight.items())
            # Failing twin: drop (l - m) from the bracket and the identity is refused.
            short = sum((1 + (m < l)) * m * (N - l) * ((l - 1) * (N - 1 - m))
                        * gap[m - 1] * gap[l - 1] for m, l in pairs)
            short_coefficient_refused += short != below
            wall = len(set(chamber[1:])) == 1 or len(set(chamber[:-1])) == 1
            even = len({a - b for a, b in zip(chamber, chamber[1:])}) == 1
            assert (s * s == low * norm2) == wall, (N, x)
            assert (s * s == top * norm2) == even, (N, x)
            on_wall += wall
            evenly_spaced += even
        assert on_wall and evenly_spaced
        assert bool(short_coefficient_refused) == (N >= 3)
        # Squares of gap differences stay nonnegative term by term only up to N = 5:
        # the weight on the first two gaps is (N-1)(N-2)(5-N)/3.
        if N >= 3:
            assert weight[1, 2] == Fraction((N - 1) * (N - 2) * (5 - N), 3)
            assert (min(weight.values()) >= 0) == (N <= 5)
            assert {k for k, w in weight.items() if w == 0} == ({(1, 2), (3, 4)} if N == 5 else set())
        # Failing twin: read as an upper bound, the lower constant is refused by rho
        # itself from N = 3 on. At N = 2 the two constants are the same number.
        assert (low * top < root_sum(rho) ** 2) == (N >= 3) and (low == top) == (N == 2)
        squared_slopes[N] = (4 * low, Fraction(4 * N * (N * N - 1), 3))
        for m in range(1, N):
            # The proof uses S(w_m) = N m (N - m). Compute it from the vector.
            assert sum(w[m - 1]) == 0 and root_sum(w[m - 1]) == N * m * (N - m)
            for l in range(1, N):
                ip = sum(a * b for a, b in zip(w[m - 1], w[l - 1]))
                assert ip == N * min(m, l) * (N - max(m, l))
                a_ml = (N * m * (N - m)) * (N * l * (N - l)) - N * (N - 1) * ip
                fact = N * N * min(m, l) * (N - max(m, l)) * (max(m, l) * (N - min(m, l)) - (N - 1))
                assert a_ml == fact and a_ml >= 0
        # Exact saturation at fundamental coweight m=1:
        assert (N * 1 * (N - 1)) ** 2 == N * (N - 1) * (N * 1 * (N - 1))
    # Squared zero-point slope (2S)^2 on a unit ray. SU(2) has one value. The two
    # SU(3) rays of YM2, (1,1,-2) and (1,0,-1), are the least and the greatest.
    assert squared_slopes[2] == (8, 8) and squared_slopes[3] == (24, 32)
    for a, c in product(range(-6, 7), repeat=2):
        b = -a - c
        norm2, s2 = a * a + b * b + c * c, 4 * (a - c) ** 2
        # Both gaps at N = 3, as identities. They need no ordering of a, b, c.
        assert s2 == 6 * norm2 + 4 * (a - b) * (b - c) == 8 * norm2 - 12 * b * b
        if a >= b >= c:
            assert s2 == root_sum((a, b, c)) ** 2
            # In the two gaps u, v: remainders (4/3)(u-v)^2 and 4uv, and
            # S^2 / ||X||^2 = 24 / (3 + c^2) with c = (u - v) / (u + v).
            u, v = a - b, b - c
            assert 3 * (8 * norm2 - s2) == 4 * (u - v) ** 2 and s2 - 6 * norm2 == 4 * u * v
            assert s2 * (3 * (u + v) ** 2 + (u - v) ** 2) == 24 * norm2 * (u + v) ** 2
    # SU(1) has no nonzero traceless diagonal. U(1) has a nonzero
    # Cartan direction but no pair of indices defining a nonzero root.
    circle = (1,)
    assert sum(circle) != 0
    assert sum(abs(x-y) for i, x in enumerate(circle) for y in circle[i+1:]) == 0

    # 2. Recover the determinant from the four signed links. Moving a minus
    # sign around the loop can preserve its product while changing the matrix.
    for r in (Fraction(1, 3), Fraction(1, 2)):
        for signs in product((-1, 1), repeat=4):
            gram = [[int(i == j) for j in range(4)] for i in range(4)]
            for i, sign in enumerate(signs):
                j = (i + 1) % 4
                gram[i][j] = gram[j][i] = sign * r
            det = 0
            for cols in permutations(range(4)):
                inversions = sum(cols[i] > cols[j] for i in range(4) for j in range(i + 1, 4))
                det += (-1)**inversions * math.prod(gram[i][cols[i]] for i in range(4))
            holonomy = math.prod(signs)
            assert det == 1 - 4 * r**2 + 2 * r**4 * (1 - holonomy)
            if r == Fraction(1, 2):
                assert det == (0 if holonomy == 1 else Fraction(1, 4))

    # Two orthogonal rows against three mutually orthogonal columns.
    # All local loops can work with the same phase yet lack a joint Gram.
    for x, y, expected in ((-1, 0, -3), (0, -1, -3), (Fraction(-3, 5), Fraction(-4, 5), Fraction(1, 5))):
        assert x*x + y*y == 1
        phases = [(1, 0), (0, 1), (x, y)]
        def minor(indices):
            u, v = (sum(phases[i][j] for i in indices) for j in range(2))
            return (7-2*len(indices))**2 - 4*(u*u+v*v)
        for omit in range(3):
            assert minor([i for i in range(3) if i != omit]) >= 0
        assert minor(range(3)) == expected == -11-8*(x+y)

    # The ratio N/J stays one even while both quantities shrink.
    def audit_cocycle(rhos, N0, J0, deltas):
        Ns, Js, Lam = [N0], [J0], [Fraction(1)]
        for rho, d in zip(rhos, deltas):
            Js.append(rho * Js[-1])
            Ns.append(rho * Ns[-1] + d)
            Lam.append(Lam[-1] / rho)
        assert Lam[-1] * Ns[-1] == N0 + sum(Lam[m + 1] * deltas[m] for m in range(len(deltas)))
        return Ns[-1], Js[-1], Ns[-1] / Js[-1]

    n_esc, j_esc, t_esc = audit_cocycle([Fraction(1, 2)] * 6, Fraction(1), Fraction(1), [Fraction(0)] * 6)
    n_per, j_per, _ = audit_cocycle([1 - Fraction(1, 2 ** (k + 2)) for k in range(6)],
                                    Fraction(1), Fraction(1), [Fraction(1, 100)] * 6)
    # Failing twin: constant normalized ratio T_6 = 1 hides scale escape N_6 = 1/64 -> 0!
    assert t_esc == 1 and n_esc == Fraction(1, 64)
    assert j_per > Fraction(1, 2) and n_per > Fraction(1, 2)
    return ("YM6 PASS: root sums between sqrt(N(N-1)) and sqrt(N(N^2-1)/3) for SU(2) through SU(6), "
            "both attained, and each bound is an equation with its remainder written out; "
            "SU(3) squared slopes are 96/(3+c^2), from 24 to 32; the separate U(1) root sum is zero. "
            "C4 Sachs lift (0 -> 1/4), and RG cocycle vs scale-escape twin (T=1, N=1/64)")


def main() -> int:
    expected = {"YM1", "YM2", "YM3", "YM4", "YM5", "YM6"}
    observed = set()
    for fn in (
        check_ym1_color_free_sweep_exact,
        check_ym2_bch_commutator_valley,
        check_ym3_commutator_hamiltonian_gap,
        check_ym4_4d_maxwell_failing_twin,
        check_ym5_strong_coupling_and_dilution_twin,
        check_ym6_all_sun_weyl_cone_sachs_and_rg_cocycle,
    ):
        report = fn()
        if not isinstance(report, str):
            raise ValueError("missing verification report")
        case, marker, detail = report.partition(" PASS: ")
        if not marker or not detail.strip() or case not in expected or case in observed:
            raise ValueError(f"unexpected or duplicate report: {report!r}")
        observed.add(case)
        print(report)
    if observed != expected:
        raise ValueError(f"missing checks: {sorted(expected - observed)}")
    print(f"ALL YANG-MILLS COMMUTATOR & SWEEP CHECKS PASSED ({len(observed)}/{len(expected)}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
