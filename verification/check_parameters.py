#!/usr/bin/env python3
"""Exact finite diagnostic of the recursion, not a substitute for PROOF.md."""
from fractions import Fraction
from argparse import ArgumentParser

def ceil_div(x, y): return (x + y - 1) // y

def run(levels):
    L, M = 1, 2
    a, b, c = 0, 1, 1  # numbers of 1s in A, B, C
    left, right = 0, 2
    max_contamination = Fraction(0)
    for n in range(levels):
        R = ceil_div((1 << (n + 6)) * (L + M), L)
        L2 = (R + 1) * L + M
        P = ceil_div(L2, L)
        Q = ceil_div((1 << (n + 1)) * L2, 2 * L)
        M2 = (P + 2 * Q) * L + M
        assert (L + M) * (1 << (n + 6)) <= L2
        assert P * L >= L2 and 2 * Q * L >= (1 << (n + 1)) * L2
        a2, b2, c2 = R*a + b + c, R*b + a + c, P*a + c + Q*(a+b)
        max_contamination += Fraction(1, 1 << (n + 6))
        assert Fraction(a2, L2) <= max_contamination < Fraction(1,32)
        assert Fraction(b2, L2) >= 1 - max_contamination
        copies, remainder = divmod(L2, L)
        assert copies + bool(remainder) <= P
        assert Fraction(copies*a + remainder, L2) < Fraction(31,64)
        assert Fraction(2 * L2, right + 2 * Q * L) <= Fraction(1,1 << n)
        left2, right2 = left + P*L, right + 2*Q*L
        assert left2 + right2 == M2 and left2 > left and right2 > right
        L, M, a, b, c, left, right = L2, M2, a2, b2, c2, left2, right2
    print(f"Exact checks passed on {levels} transitions; level-{levels} L has {L.bit_length()} bits.")

if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--levels", type=int, default=12)
    opt = parser.parse_args()
    run(opt.levels)
