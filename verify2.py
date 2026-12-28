#!/usr/bin/env python3
"""Independent second implementation: pair census in floating point.
Every counted circle contains a pair of the points at distance <=2; its centre
is one of the two unit-circle centres on that pair. Centres are clustered with
tolerance 1e-7 (distinct centres in these sets are separated by >>1e-7, checked
below), then incidences |p-c|=1 are counted with tolerance 1e-7.
"""
import math, sys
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
        pts.append(complex(i/10, j/10))
    assert len(pts) == n and len(set(pts)) == n
    return pts

def count_unit_circles(pts):
    raw = []
    n = len(pts)
    for a in range(n):
        for b in range(a+1, n):
            d = abs(pts[a]-pts[b])
            if d > 2 or d == 0:
                continue
            mid = (pts[a]+pts[b])/2
            h = math.sqrt(max(0.0, 1-d*d/4))
            perp = 1j*(pts[b]-pts[a])/d
            raw.append(mid+h*perp)
            raw.append(mid-h*perp)
    centres = []
    for c in raw:
        if all(abs(c-e) > 1e-7 for e in centres):
            centres.append(c)
    # separation check between distinct clustered centres
    minsep = min((abs(centres[i]-centres[j])
                  for i in range(len(centres)) for j in range(i+1, len(centres))),
                 default=1.0)
    count = 0
    margin = 1.0
    for c in centres:
        k = 0
        for p in pts:
            dist = abs(abs(p-c)-1)
            if dist < 1e-7:
                k += 1
            elif dist < margin:
                margin = dist
        if k >= 3:
            count += 1
    return count, minsep, margin

def main():
    ok = True
    for n, expected in EXPECTED.items():
        got, minsep, margin = count_unit_circles(load(n))
        status = "OK" if got == expected else "FAIL"
        if got != expected:
            ok = False
        print(f"n={n} pair-census unit circles={got} expected={expected} {status} "
              f"min centre separation={minsep:.2e} closest non-incidence={margin:.2e}")
        assert minsep > 1e-6 and margin > 1e-6  # >10x the 1e-7 tolerance
    print("ALL CHECKS PASS" if ok else "FAILURES PRESENT")
    return 0 if ok else 1

if __name__ == "__main__":
    sys.exit(main())
