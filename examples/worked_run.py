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


def phase_failures(period, allowance, *, endpoints=False):
    """Positive integer period, exact half-width in [0, period/2], continuous phase."""
    if type(period) is not int or period <= 0 or type(allowance) not in (int, Fraction):
        raise ValueError("Expected a positive integer grid and a rational half-width")
    if not 0 <= 2*allowance <= period:
        raise ValueError("A circular distance cannot exceed half a turn")
    # Any nonempty intersection contains an arc endpoint. No intermediate
    # phases need sampling. Closing a window exactly at its edge matters.
    phase = range(period)
    limits = {(i + side*allowance) % period for i in phase for side in (-1, 1)}
    def permitted(i, pin):
        distance = min((i-pin) % period, (pin-i) % period)
        return distance == allowance if endpoints else distance <= allowance

    allowed = [{pin for pin in limits if permitted(i, pin)} for i in phase]
    failed = []
    for size in range(2, period+1):
        for group in combinations(phase, size):
            if set.intersection(*(allowed[i] for i in group)):
                continue
            if all(not f.issubset(group) for f in failed):
                failed.append(frozenset(group))
    return set(failed)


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
    print("WORKED RUN PASSED.")


if __name__ == "__main__":
    main()
