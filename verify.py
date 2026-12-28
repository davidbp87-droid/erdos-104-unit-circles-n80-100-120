#!/usr/bin/env python3
"""Exact verification: count distinct radius-1 circles through >=3 points
by enumerating all triples and computing circumcentres in exact rationals.
Points are (i/10, j/10) with integer i,j from certificates/points_n*.txt.
A circle through >=3 points is the circumcircle of any non-collinear triple
on it, so distinct exact circumcentres with radius exactly 1 are counted once.
"""
import itertools, sys
from fractions import Fraction
from pathlib import Path

EXPECTED = {80: 228, 100: 288, 120: 342}
ROOT = Path(__file__).resolve().parent

def load(n):
    pts = []
    for line in (ROOT / "certificates" / f"points_n{n}.txt").read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        i, j = map(int, line.split())
        pts.append((Fraction(i, 10), Fraction(j, 10)))
    assert len(pts) == n, (n, len(pts))
    assert len(set(pts)) == n, "duplicate points"
    return pts

def count_unit_circles(pts):
    centres = set()
    for a, b, c in itertools.combinations(pts, 3):
        A11, A12 = 2*(b[0]-a[0]), 2*(b[1]-a[1])
        A21, A22 = 2*(c[0]-a[0]), 2*(c[1]-a[1])
        r1 = b[0]**2 + b[1]**2 - a[0]**2 - a[1]**2
        r2 = c[0]**2 + c[1]**2 - a[0]**2 - a[1]**2
        det = A11*A22 - A12*A21
        if det == 0:
            continue  # collinear triple
        x = (r1*A22 - r2*A12) / det
        y = (A11*r2 - A21*r1) / det
        if (x-a[0])**2 + (y-a[1])**2 == 1:
            centres.add((x, y))
    return len(centres)

def main():
    ok = True
    for n, expected in EXPECTED.items():
        got = count_unit_circles(load(n))
        status = "OK" if got == expected else "FAIL"
        if got != expected:
            ok = False
        print(f"n={n} exact unit circles={got} expected={expected} {status}")
        # negative control: claiming one more must fail
        assert got != expected + 1
    # negative / sanity controls
    collinear = [(Fraction(i, 10), Fraction(0)) for i in range(10)]
    assert count_unit_circles(collinear) == 0, "collinear control"
    square = [(Fraction(1), Fraction(0)), (Fraction(-1), Fraction(0)),
              (Fraction(0), Fraction(1)), (Fraction(0), Fraction(-1))]
    assert count_unit_circles(square) == 1, "square control"
    # tamper control: move one point of the n=80 set far away; count must drop
    pts = load(80)
    tampered = pts[:-1] + [(Fraction(100), Fraction(100))]
    t = count_unit_circles(tampered)
    print(f"tamper control n=80 moved-point count={t} (<228 required)")
    assert t < 228
    print("controls OK")
    print("ALL CHECKS PASS" if ok else "FAILURES PRESENT")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
