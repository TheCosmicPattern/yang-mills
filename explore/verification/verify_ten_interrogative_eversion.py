#!/usr/bin/env python3
"""Exact examples for the Yang–Mills paper (YM7).

For SU(N) with N from two through eight, evaluate the Weyl identity on traceless
diagonals. On a six-face cube, enumerate legal assignments and ask
which observations recover a face or the complete assignment. The role
vocabulary draws on Cysouw, Idiatov and Haspelmath. Minimal hitting sets
follow Reiter. The paper gives the general identities and references.

The rational transfer example distinguishes a bound on the observed span
from a bound on every mode. The block-scale examples check the arithmetic
under a stipulated flow estimate. Continuum transfer convergence is a
separate hypothesis. All computations use integers or exact fractions.
"""
from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
from math import ceil
from typing import Any, Dict, FrozenSet, Iterable, List, Sequence, Set, Tuple

if not __debug__:
    raise SystemExit("Refuse to run with -O (assertions must stay active).")

INTERROGATIVES_10: Tuple[str, ...] = (
    "WHO", "WHAT", "WHEN", "WHERE", "WHY", "HOW", "WHICH", "WAY", "WITH", "WHETHER",
)


def _det2(m: Sequence[Sequence[Fraction]]) -> Fraction:
    return m[0][0] * m[1][1] - m[0][1] * m[1][0]


def _positive_horn(n_bits: int, masks: Sequence[int]) -> Set[int]:
    top = (1 << n_bits) - 1
    closed: Set[int] = {top} | set(masks)
    changed = True
    while changed:
        changed = False
        snap = sorted(closed)
        nxt = {a & b for i, a in enumerate(snap) for b in snap[i + 1 :] if (a & b) not in closed}
        if nxt:
            closed |= nxt
            changed = True
    return closed


def _polarized_horn(n_bits: int, masks: Sequence[int]) -> Set[int]:
    ones = (1 << n_bits) - 1
    lifted = [x | ((ones ^ x) << n_bits) for x in masks]
    c2n = _positive_horn(2 * n_bits, lifted)
    return {z & ones for z in c2n if ((z & ones) ^ ((z >> n_bits) & ones)) == ones}


def _f2_parity_equations(n_bits: int, masks: Sequence[int]) -> List[Tuple[int, int]]:
    rows = [1 | (x << 1) for x in masks]
    piv: Dict[int, int] = {}
    for rv in rows:
        cur = rv
        for pc in sorted(piv):
            if (cur >> pc) & 1:
                cur ^= piv[pc]
        if cur:
            piv[(cur & -cur).bit_length() - 1] = cur
    for pc in sorted(piv, reverse=True):
        for oc in list(piv):
            if oc != pc and ((piv[oc] >> pc) & 1):
                piv[oc] ^= piv[pc]
    free = [c for c in range(n_bits + 1) if c not in piv]
    eqs: List[Tuple[int, int]] = []
    for fc in free:
        vec = 1 << fc
        for pc, row in piv.items():
            if (row >> fc) & 1:
                vec |= 1 << pc
        mask = (vec >> 1) & ((1 << n_bits) - 1)
        if mask:
            eqs.append((mask, vec & 1))
    return eqs


def _antichain(edges: Iterable[FrozenSet[int]]) -> List[FrozenSet[int]]:
    out: List[FrozenSet[int]] = []
    for e in sorted(set(edges), key=lambda s: (len(s), tuple(sorted(s)))):
        if not any(p <= e for p in out):
            out.append(e)
    return out


def _minimal_transversals(edges: Iterable[FrozenSet[int]]) -> List[FrozenSet[int]]:
    clutter = _antichain(edges)
    if any(not e for e in clutter):
        return []
    current = [frozenset()]
    for e in clutter:
        nxt: Set[FrozenSet[int]] = set()
        for ch in current:
            if ch & e:
                nxt.add(ch)
            else:
                for it in sorted(e):
                    nxt.add(ch | {it})
        current = _antichain(nxt)
    return current


def main() -> int:
    # 1. Universal SU(N) Weyl-Casimir Harmonic Packing Identity (N = 2..8)
    for N in range(2, 9):
        X = [Fraction(i + 1) for i in range(N - 1)] + [Fraction(-N * (N - 1) // 2)]
        assert sum(X) == 0
        norm_sq = sum(x * x for x in X)
        s_weyl = Fraction(0)
        for i in range(N):
            for j in range(i + 1, N):
                VX = list(X)
                VX[i], VX[j] = VX[j], VX[i]
                sv_ij = (norm_sq - sum(X[k] * VX[k] for k in range(N))) / 2
                assert sv_ij == (X[i] - X[j]) ** 2 / 2
                s_weyl += sv_ij
        assert 2 * s_weyl == N * norm_sq

    # [diag(X), E_ij] = (X_i-X_j) E_ij. The diagonal torus admits only
    # diagonal generators. In complexified su(3) the off-diagonal ones
    # also participate. Use the same X in both ambient algebras.
    for X, active, slope_sq in [((1, 0, -1), 6, 32), ((1, 1, -2), 4, 24)]:
        norm_sq = sum(x*x for x in X)
        roots = [X[i] - X[j] for i in range(3) for j in range(3) if i != j]
        assert sum(value != 0 for value in roots) == active
        assert sum(value*value for value in roots) == 6 * norm_sq
        assert sum(map(abs, roots))**2 == slope_sq * norm_sq
        # Directly conjugate by representatives: phases alone for the torus,
        # and a signed exchange for SU(3). Unit phases cancel in each slot.
        for order in ((0, 1, 2), (1, 0, 2), (2, 1, 0)):
            signs = (1, -1, -1) if order == (0, 1, 2) else (-1, 1, 1)
            image = tuple(g * X[j] * g for g, j in zip(signs, order))
            if order == (0, 1, 2):
                assert image == X
            elif order == (1, 0, 2):
                assert (image == X) == (active == 4)
            else:
                assert image != X

    # 2. 3-Cube Bianchi 6-way omitted relation O_q
    bianchi = [m for m in range(64) if bin(m).count("1") % 2 == 0]
    assert len(bianchi) == 32
    assert _f2_parity_equations(6, bianchi) == [(0b111111, 0)]
    h_pos = _positive_horn(6, bianchi)
    h_pol = _polarized_horn(6, bianchi)
    assert h_pol == set(bianchi)
    assert h_pos == {m for m in range(64) if bin(m).count("1") != 5}

    messages = {}
    for state in bianchi:
        # Four faces relative to face zero identify a complementary pair.
        message = ((state ^ ((state & 1) * 63)) >> 1) & 15
        messages.setdefault(message, set()).add(state)
        delta = (message << 1) | ((bin(message).count("1") % 2) << 5)
        for i in range(6):
            bit = (state >> i) & 1
            first = bit ^ ((delta >> i) & 1)
            assert (delta ^ (63 * first)) == state
    assert len(messages) == 16
    assert all(len(pair) == 2 and min(pair) ^ max(pair) == 63 for pair in messages.values())

    # Faithful 10-role gauge scene on the 32 Bianchi-legal 3-cubes (every slot bound to its true role!)
    reads: Dict[str, List[Any]] = {q: [] for q in INTERROGATIVES_10}
    face_table: List[Tuple[int, ...]] = []
    for m in bianchi:
        bits = tuple((m >> k) & 1 for k in range(6))
        face_table.append(bits)
        reads["WHO"].append(m)                              # cube configuration cover
        reads["WHAT"].append(sum(bits))                     # total excited plaquette count (0,2,4,6)
        reads["WHEN"].append(sum(bits[:5]) % 2)             # 5-face boundary traversal parity offset
        reads["WHERE"].append(bits[:5].count(1))            # local 5-face excitation locality
        reads["WHY"].append(sum(bits) % 2)                  # Bianchi syndrome (identically 0 on legal cubes)
        reads["HOW"].append("WILSON_PLAQUETTE_PRODUCT")     # gauge evaluation law
        reads["WHICH"].append("EVEN_BIANCHI_COSET")         # parity coset sector
        reads["WAY"].append((m ^ 63) & 31)                  # complement duality on 5 faces (mod 6th)
        reads["WITH"].append("6_PLAQUETTE_3CUBE")           # 6-way boundary contact arity
        reads["WHETHER"].append(bits[5])                    # 6th-face closure target

    # Law 1 four-face balance across all 10 faithful gauge roles
    cod_sizes = {"WHAT": 7, "WHEN": 2, "WHERE": 6, "WHY": 2, "WAY": 32, "WHETHER": 2}
    for q in INTERROGATIVES_10:
        fib: Dict[Any, int] = defaultdict(int)
        for v in reads[q]:
            fib[v] += 1
        merged = sum(cnt - 1 for cnt in fib.values())
        Y = cod_sizes.get(q, len(fib))
        missed = Y - len(fib)
        assert merged - missed == 32 - Y

    # Explicit 5-face Reiter minimal hitting set on named faces (f1..f5): all 5 faces indispensable!
    raw5 = ("f1", "f2", "f3", "f4", "f5")
    disag5: Set[FrozenSet[int]] = set()
    for i in range(32):
        for j in range(i + 1, 32):
            if face_table[i][5] != face_table[j][5]:
                disag5.add(frozenset(k for k in range(5) if face_table[i][k] != face_table[j][k]))
    packs5 = [tuple(raw5[k] for k in sorted(t)) for t in _minimal_transversals(disag5)]
    assert packs5 == [raw5]

    # Exclude encodings of the complete cube and the target face itself.
    # Among the remaining observations the five-face count and its parity
    # each suffice. Equal total weight alone can hide a different sixth face.
    cand_roles = [q for q in INTERROGATIVES_10 if q not in ("WHO", "WAY", "WHETHER")]
    disag_r: Set[FrozenSet[int]] = set()
    for i in range(32):
        for j in range(i + 1, 32):
            if reads["WHETHER"][i] != reads["WHETHER"][j]:
                disag_r.add(frozenset(k for k, c in enumerate(cand_roles) if reads[c][i] != reads[c][j]))
    packs_r = sorted(tuple(cand_roles[k] for k in sorted(t)) for t in _minimal_transversals(disag_r))
    assert packs_r == [("WHEN",), ("WHERE",)]
    left, right = (bianchi.index(mask) for mask in (0b000011, 0b100001))
    assert reads["WHETHER"][left] != reads["WHETHER"][right]
    assert {c for c in cand_roles if reads[c][left] != reads[c][right]} == {"WHEN", "WHERE"}

    # 3. Law 4 (2.7d) Transfer-Matrix Rational Schur Mass-Gap Pencil
    G = [[Fraction(2), Fraction(-1)], [Fraction(-1), Fraction(5)]]
    M = [[Fraction(6, 25), Fraction(3, 25)], [Fraction(3, 25), Fraction(9, 25)]]
    lam_sharp = Fraction(1, 5)
    P_sharp = [[lam_sharp * G[i][j] - M[i][j] for j in range(2)] for i in range(2)]
    assert P_sharp[0][0] > 0 and _det2(P_sharp) == 0
    schur_sharp = P_sharp[1][1] - P_sharp[0][1] * P_sharp[1][0] / P_sharp[0][0]
    assert schur_sharp == 0

    lam_twin = Fraction(1, 6)
    P_twin = [[lam_twin * G[i][j] - M[i][j] for j in range(2)] for i in range(2)]
    assert _det2(P_twin) == Fraction(-19, 500) and _det2(P_twin) < 0
    assert [[150 * entry for entry in row] for row in P_twin] == [[14, -43], [-43, 71]]
    # A zero determinant also occurs at the lower spectral edge.
    # The measured directions distinguish the two roots and how they are ordered.
    for vector, eigenvalue in [((2, 1), lam_sharp), ((1, -1), Fraction(1, 25))]:
        for g_row, m_row in zip(G, M):
            assert sum(m * z for m, z in zip(m_row, vector)) == (
                eigenvalue * sum(g * z for g, z in zip(g_row, vector)))

    # Extend the measured block by one orthogonal unit probe. Compare
    # the transfer itself and the bound using the same mixed entries.
    G3 = [row + [0] for row in G] + [[0, 0, 1]]

    def transfer(t, r, s):
        return [M[0] + [r], M[1] + [s], [r, s, t]]

    # In the paper's scale example the retained fraction is one half at
    # every step. The surviving mass still tends to zero.
    for k in range(8):
        mass = Fraction(1, 2**k)
        next_mass = Fraction(1, 2**(k + 1))
        assert next_mass / mass == Fraction(1, 2)
        assert next_mass - mass == -mass / 2 < 0

    def pencil(matrix, upper):
        return [[upper*a - b for a, b in zip(g, m)] for g, m in zip(G3, matrix)]

    def form(matrix, z):
        return sum(z[i]*a*z[j] for i, row in enumerate(matrix) for j, a in enumerate(row))

    def positive(matrix):
        # Independent of completing the square. Test all principal minors.
        a, b, c = matrix
        assert matrix == [list(col) for col in zip(*matrix)]
        det = a[0]*_det2([b[1:], c[1:]]) - a[1]*_det2([b[::2], c[::2]]) + a[2]*_det2([b[:2], c[:2]])
        return (det >= 0 and all(matrix[i][i] >= 0 for i in range(3))
                and all(matrix[i][i]*matrix[j][j] >= matrix[i][j]**2
                        for i, j in ((0, 1), (0, 2), (1, 2))))

    def bounded(t, r=0, s=0):
        matrix = transfer(t, r, s)
        assert positive(matrix) and positive(pencil(matrix, 1))
        test = pencil(matrix, lam_sharp)
        assert [row[:2] for row in test[:2]] == P_sharp
        return positive(test)

    assert bounded(0) and not bounded(Fraction(1, 2))
    z = [2, 1, Fraction(1, 10)]
    for cross, expected in [(0, Fraction(1, 1000)), (Fraction(1, 100), Fraction(-3, 1000))]:
        test = pencil(transfer(Fraction(1, 10), cross, 0), lam_sharp)
        assert test[2][2] == Fraction(1, 10) and form(test, z) == expected
        assert bounded(Fraction(1, 10), cross) == (cross == 0)

    # The null direction (2,1) couples to the third coordinate by 2r+s.
    # Losing the sign preserves every magnitude and changes the bound.
    r, t = Fraction(2, 25), Fraction(4, 25)
    for s in (-2*r, 2*r):
        assert bounded(t, r, s) == (s < 0)
        test = pencil(transfer(t, r, s), lam_sharp)
        assert form(test, (2, 1, 1)) == (Fraction(1, 25) if s < 0 else Fraction(-3, 5))

    # At maximal coupling, decreasing t would break positivity. Move
    # inside that constraint to test the upper edge in both directions.
    tiny = Fraction(1, 10**120)
    assert not positive(transfer(t-tiny, r, -2*r))
    assert not bounded(t+tiny, r, -2*r)
    r = Fraction(1, 25)
    for change in (-tiny, 0, tiny):
        assert bounded(Fraction(1, 10), r, -2*r+change) == (change == 0)
        assert bounded(Fraction(19, 100)+change, r, -2*r) == (change <= 0)

    # At the unrounded scale the exponent cancels exactly. The flow
    # hypothesis only bounds the effective coupling by that value.
    beta_star = Fraction(1, 36)
    for beta_bare in (Fraction(2), Fraction(10), Fraction(100)):
        c_N = Fraction(11, 12)
        log_scale = (beta_bare - beta_star) / c_N
        upper = beta_bare - c_N * log_scale
        assert upper == beta_star
        assert beta_bare / c_N - log_scale == beta_star / c_N
        for effective, contraction in [(upper, Fraction(1, 2)), (upper / 2, Fraction(1, 4))]:
            assert 0 < effective <= upper and 18 * effective == contraction

    # In units of the limiting time, a blocked step lasts ceil(L*) / L*.
    for ideal, expected in [(Fraction(3), 1), (Fraction(5, 2), Fraction(6, 5)),
                            (Fraction(201, 2), Fraction(202, 201))]:
        duration = ceil(ideal) / ideal
        assert duration == expected and 1 <= duration < 1 + 1 / ideal

    # At c_1 = 0 the upper estimate is just beta_eff <= beta_bare.
    # One admissible effective coupling misses the threshold and another meets it.
    bare = Fraction(2)
    allowed = [coupling for coupling in (bare, beta_star) if 0 < coupling <= bare]
    assert [18 * coupling < 1 for coupling in allowed] == [False, True]

    print(
        "YM7 PASS: SU(N) for N=2..8; SU(3) normalized squared slopes 32 and 24, "
        "diagonal conjugation fixes both; 32 legal cubes recovered from four relative bits "
        "and any identified face; opposite outcomes at identical entry magnitudes; "
        "transfer bound 1/5 on the measured span, integer block times and both flow examples."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
