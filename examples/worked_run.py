#!/usr/bin/env python3
"""Sweep, Cartan, Maxwell, winding and Gram examples, using exact arithmetic."""

from fractions import Fraction
from itertools import combinations, product
import math

if not __debug__:
    raise SystemExit("Refuse optimized Python: all checks must remain active.")


def transverse_modes(diagonal):
    """Mode count and squared slope for i·diag(diagonal) scaled to unit HS norm."""
    norm_squared = sum(x * x for x in diagonal)
    gaps = [abs(x - y) for x, y in combinations(diagonal, 2) if x != y]
    # Each gap occurs on two real colour directions, each with two polarizations.
    return 4 * len(gaps), Fraction((2 * sum(gaps)) ** 2, norm_squared)


def winding_witness(L, N, seam=None):
    """Normalized trace loss on a loop winding once through a diagonal seam."""
    identity = (1,) * N
    seam = (-1, -1) + (1,) * (N - 2) if seam is None else tuple(seam)
    if L < 2 or N < 2 or len(seam) != N or set(seam) - {-1, 1} or math.prod(seam) != 1:
        raise ValueError("Expected L,N >= 2 and a determinant-one diagonal of N signs")
    def exponent(x, axis):
        return int(axis == 0 and x[0] == L-1)
    def step(x, axis):
        return tuple((v+1) % L if i == axis else v for i, v in enumerate(x))
    actions = set()
    for x in product(range(L), repeat=4):
        for i, j in combinations(range(4), 2):
            plaquette = (exponent(x, i)+exponent(step(x, i), j)
                         -exponent(step(x, j), i)-exponent(x, j))
            assert plaquette % 2 == 0
        for axis in range(4):
            t, diagonal = x, identity
            for _ in range(L):
                if exponent(t, axis):
                    diagonal = tuple(v * s for v, s in zip(diagonal, seam))
                t = step(t, axis)
            assert t == x and diagonal == (seam if axis == 0 else identity)
            if axis == 0:
                actions.add(1 - Fraction(sum(diagonal), N))
    action, = actions
    return action


def phase_windows(period, allowance, *, endpoints=False):
    """Allowable arc endpoints, including endpoints supplied by other positions."""
    if type(period) is not int or period <= 0 or type(allowance) not in (int, Fraction):
        raise ValueError("Expected a positive integer grid and a rational half-width")
    if not 0 <= 2*allowance <= period:
        raise ValueError("A circular distance cannot exceed half a turn")
    # Any nonempty intersection contains an arc endpoint. No intermediate
    # phases need sampling. Closing a window exactly at its edge matters.
    phase = range(period)
    limits = {(i + side*allowance) % period for i in phase for side in (-1, 1)}
    return [{pin for pin in limits
             if (d := min((i-pin) % period, (pin-i) % period)) == allowance
             or (not endpoints and d < allowance)} for i in phase]


def phase_failures(period, allowance, *, endpoints=False):
    """Minimal failing sets for a continuous phase and an exact half-width."""
    allowed = phase_windows(period, allowance, endpoints=endpoints)
    phase = range(period)
    failed = []
    for size in range(2, period+1):
        for group in combinations(phase, size):
            if set.intersection(*(allowed[i] for i in group)):
                continue
            if all(not f.issubset(group) for f in failed):
                failed.append(frozenset(group))
    return set(failed)


def check_neighbors():
    neighbors = (0, 1, 2, 3, 4, 6)
    windows = phase_windows(10, 3)
    boundaries = phase_windows(10, 3, endpoints=True)
    # The gap from 6 to 0 leaves no slack. A boundary contact has zero
    # residual length, so it cannot transmit an alignment or a reversal.
    pin, = set.intersection(*(windows[j] for j in neighbors))
    interior = tuple(j for j in neighbors if pin not in boundaries[j])
    assert pin == 3 and interior == (1, 2, 3, 4)

    def records(loop, agree=None):
        edges = tuple(zip(loop, loop[1:] + loop[:1]))
        for signs in product((1, -1), repeat=len(interior)):
            direction = dict.fromkeys(neighbors, 0)
            direction.update(zip(interior, signs))
            if agree and math.prod(direction[j] for j in agree) < 0:
                continue
            yield tuple(direction[i]*direction[j] for i, j in edges)

    # Construct actual directions first. Compare the resulting edge
    # assignments with the cycle test, including every single withdrawal.
    feasible = set(records(interior))
    all_words = set(product((1, -1), repeat=len(interior)))
    assert feasible == {w for w in all_words if math.prod(w) == 1}
    for j in range(len(interior)):
        assert {w[:j]+w[j+1:] for w in feasible} == set(product((1, -1), repeat=3))
    for chord, positions in [((1, 3), (0, 1)), ((2, 4), (1, 2))]:
        i, j = positions
        kept = set(records(interior, chord))
        assert kept == {w for w in feasible if w[i] == w[j]}
        choices = ((1, 1, -1, -1), (1, -1, -1, 1))
        word, = kept.intersection(choices)
        print(f"Agreement at {chord} admits " + "".join("+" if s == 1 else "-" for s in word)
              + " of the two proposed cycles.")
    assert set(records((0, 1, 2, 3))) == {(0, i, j, 0) for i, j in product((1, -1), repeat=2)}
    print(f"Phase {pin}. All paths possible after one cut. "
          f"{len(feasible)} of {len(all_words)} cycles close.")


def check_overlaps():
    grid = range(10)
    # Compare actual subsets against the independent circular gap criterion.
    predicted = set()
    for size in range(2, len(grid)+1):
        for group in combinations(grid, size):
            gaps = [(x-group[i-1]) % len(grid) for i, x in enumerate(group)]
            if max(gaps) < 4 and all(x+gaps[i-1] >= 4 for i, x in enumerate(gaps)):
                predicted.add(frozenset(group))
    closed = phase_failures(10, 3)
    assert closed == predicted
    quartets = sum(len(g) == 4 for g in closed)
    quintuples = {g for g in closed if len(g) != 4}
    assert quartets == 25
    assert quintuples == {frozenset(grid[::2]), frozenset(grid[1::2])}
    ends = phase_failures(10, 3, endpoints=True)
    assert ends == {frozenset((i, j)) for i, j in combinations(grid, 2) if j-i not in (4, 6)}

    # Increasing the half-width enlarges a closed window but moves
    # both endpoints. All exact coincidences here disappear either way.
    tiny = Fraction(1, 10**120)
    for offset in (-tiny, tiny):
        assert phase_failures(10, 3+offset, endpoints=True) == {
            frozenset(pair) for pair in combinations(grid, 2)
        }
    # At four all ten are needed. Test the change just below the boundary.
    all_ten = {frozenset(grid)}
    assert phase_failures(10, 4-tiny) != all_ten
    assert phase_failures(10, 4) == phase_failures(10, 4+tiny) == all_ten
    assert not phase_failures(10, Fraction(9,2))
    triangles = phase_failures(6, 1, endpoints=True)
    assert {g for g in triangles if len(g)==3} == {frozenset((0,2,4)), frozenset((1,3,5))}
    for n in range(3, 11):
        assert phase_failures(n, Fraction(n-2,2)) == {frozenset(range(n))}

    # Units of 1/8. The three indicated points on each circle force all
    # pairwise intersections. Every point misses the remaining circle.
    points = [(0,0), (2,0), (0,2), (2,4)]
    for omitted, (x, y), square in [(3,(1,1),2), (2,(1,2),5), (1,(3,1),10), (0,(2,2),4)]:
        assert 2*(x*x+y*y+square) < 8**2  # |center| + radius < 1
        own = [(u-x)**2+(v-y)**2 == square for u,v in points]
        assert own == [i != omitted for i in range(len(points))]
    print(f"Ten phases. Minimal failures with closed windows: "
          f"{quartets} quartets and {len(quintuples)} quintuples.")
    print(f"With only the ends: {len(ends)} pairs. Four circles: every triple meets, all four fail.")


def main() -> None:
    q = Fraction(3, 5)
    margin = (1 - q) / (1 + q)
    assert margin == Fraction(1, 4)
    print(f"Sweep norm bound {q}: coercivity margin {margin}.")

    print("Unit Cartan directions: nonzero transverse modes and squared zero-point slope")
    for group, diagonal, expected in [
        ("U(1)", (1,), (0, 0)),
        ("SU(2)", (1, -1), (4, 8)),
        ("SU(3)", (1, 0, -1), (12, 32)),
        ("SU(3)", (1, 1, -2), (8, 24)),
    ]:
        modes, slope_squared = transverse_modes(diagonal)
        assert (modes, slope_squared) == expected, (group, diagonal, modes, slope_squared)
        print(f"  {group} {diagonal}: {modes} modes, slope squared {slope_squared}")
    # Those two SU(3) rows are the extremes. All entries but one equal gives
    # the least squared slope 4N(N-1); evenly spaced entries give the
    # greatest, 4N(N^2-1)/3. Every other traceless direction lies between.
    for N in range(2, 7):
        least, greatest = 4 * N * (N - 1), Fraction(4 * N * (N * N - 1), 3)
        wall = (N - 1,) + (-1,) * (N - 1)
        spaced = tuple(range(N - 1, -N, -2))
        assert transverse_modes(wall) == (4 * (N - 1), least)
        assert transverse_modes(spaced) == (2 * N * (N - 1), greatest)
        for head in product(range(-2, 3), repeat=N - 1):
            diagonal = head + (-sum(head),)
            if any(diagonal):
                assert least <= transverse_modes(diagonal)[1] <= greatest
        print(f"  SU({N}): slope squared from {least} to {greatest} over unit directions.")
    # Between the two SU(3) rows nothing is lost: with u, v the differences
    # between neighbouring sorted entries, slope squared = 96/(3 + c^2),
    # c = (u - v)/(u + v). One closed gap gives 24, equal gaps give 32.
    for u, v in product(range(0, 7), repeat=2):
        if u + v:
            diagonal = (2 * u + v, v - u, -u - 2 * v)
            contrast_squared = Fraction((u - v) ** 2, (u + v) ** 2)
            assert transverse_modes(diagonal)[1] == Fraction(96) / (3 + contrast_squared)
    print("  SU(3): slope squared = 96/(3+c^2), c = (u-v)/(u+v) for neighbouring gaps u, v.")

    beta = Fraction(1, 24)
    contraction = 6 * 3 * beta
    assert contraction == Fraction(3, 4) < 1
    print(f"Wilson lattice at beta={beta}: sweep contraction bound {contraction}.")

    # At n=12 the normalized eigenvalue is (2−√3)/6. Keep both
    # coefficients of the bound. Multiplying by 8−√3 must give 4+√3.
    a, b = Fraction(35, 61), Fraction(12, 61)
    assert (8*a-3*b, 8*b-a) == (4, 1)
    print(f"Periodic Maxwell lattice at n=12: sweep norm at least {a} + {b} sqrt(3).")
    for L, N in product(range(2, 6), (2, 3)):
        winding = winding_witness(L, N)
        assert winding == Fraction(4, N)
        print(f"  Flat SU({N}) lattice, L={L}: winding action {winding}.")
    for seam, expected in [((1, 1, 1, 1), 0), ((-1, -1, 1, 1), 1), ((-1,) * 4, 2)]:
        action = winding_witness(3, 4, seam)
        assert action == expected
        print(f"  SU(4) on the same periodic grid, seam {seam}: winding action {action}.")
    check_overlaps()
    check_neighbors()
    print("WORKED RUN PASSED.")


if __name__ == "__main__":
    main()
