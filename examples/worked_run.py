#!/usr/bin/env python3
"""Compute finite examples from the sweep, Cartan-ray and Maxwell bounds."""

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


def winding_witness(L, N):
    """Exponents of the same order-two SU(N) matrix on periodic seam links."""
    def exponent(x, axis):
        return int(axis == 0 and x[0] == L-1)
    def step(x, axis):
        return tuple((v+1) % L if i == axis else v for i, v in enumerate(x))
    for x in product(range(L), repeat=4):
        for i, j in combinations(range(4), 2):
            plaquette = (exponent(x, i)+exponent(step(x, i), j)
                         -exponent(step(x, j), i)-exponent(x, j))
            assert plaquette % 2 == 0
        # The winding word is a different occurrence relation.
        t, winding = x, 0
        for _ in range(L):
            winding += exponent(t, 0)
            t = step(t, 0)
        assert t == x and winding == 1
    return Fraction(4, N)


def main() -> None:
    q = Fraction(3, 5)
    margin = (1 - q) / (1 + q)
    assert margin == Fraction(1, 4)
    print(f"Sweep norm bound {q}: coercivity margin {margin}.")

    print("Unit Cartan directions: nonzero transverse modes and zero-point slope")
    for group, diagonal, expected in [
        ("U(1)", (1,), (0, 0)),
        ("SU(2)", (1, -1), (4, 8)),
        ("SU(3)", (1, 0, -1), (12, 32)),
        ("SU(3)", (1, 1, -2), (8, 24)),
    ]:
        modes, slope_squared = transverse_modes(diagonal)
        assert (modes, slope_squared) == expected, (group, diagonal, modes, slope_squared)
        print(f"  {group} {diagonal}: {modes} modes, slope {math.sqrt(slope_squared):.4f}")

    beta = Fraction(1, 24)
    contraction = 6 * 3 * beta
    assert contraction == Fraction(3, 4) < 1
    print(f"Wilson lattice at beta={beta}: sweep contraction bound {contraction}.")

    n = 12
    b_n = 4 * math.sin(math.pi / n) ** 2 / 6
    assert math.isclose(b_n, (2 - math.sqrt(3)) / 6)
    print(f"Periodic Maxwell lattice at n={n}: sweep norm at least {(1-b_n)/(1+b_n):.4f}.")
    for L, N in product(range(2, 6), (2, 3)):
        winding = winding_witness(L, N)
        print(f"  Flat SU({N}) lattice, L={L}: winding action {winding}.")
    print("WORKED RUN PASSED.")


if __name__ == "__main__":
    main()
