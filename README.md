# Erdős problem #104 — explicit point sets with many unit circles (n = 80, 100, 120)

**Finite partial result only.** This does not solve Erdős problem #104, is not
a complete solution, and is not eligible for the prize. No optimality or
priority is claimed.

## Claim

Let `U(n)` be the maximum, over sets of `n` points in the plane, of the number
of distinct circles of radius 1 containing at least three of the points.
Explicit point sets in `certificates/` (points `(i/10, j/10)` with integer
`i, j`) show

- `U(80) >= 228`
- `U(100) >= 288`
- `U(120) >= 342`

Each count is the exact number of unit circles through at least three points
of the exhibited set, verified in exact rational arithmetic (`verify.py`,
all triples, exact circumcentres) and by an independent floating-point pair
census (`verify2.py`). Negative controls (collinear set, four axial points,
moved-point tamper, claim-plus-one) are included in `verify.py`.
Run `./run.sh` (about 1–2 minutes).

## Context and caveats (read before citing)

- Erdős #104 asked whether the maximum is `o(n^2)`; the stronger
  `O(n^{3/2})` question was also posed (prize £100 / $100 in the sources
  checked). December-2026 claims by others (Epoch AI, 10 Dec 2026; the
  Erdős 104 research project / ThVerg Lean proof, 12–15 Dec 2026, EPAD
  submission 7f5zrd VERIFIED 27 Dec 2026) assert the `o(n^2)` statement.
  Those claims are **not** ours and are not duplicated here; this package is
  only finite lower-bound data. The `O(n^{3/2})` question remains open in
  the assessments checked.
- Best finite table located before computing (28 Dec 2026): Iban Ameztoy,
  EPAD submission m3ng8y, VERIFIED 27 Dec 2026 — nested sets on seven lines
  `y = sqrt(3)d/6` giving 150, 156, 164, 169, 174, 179, 185, 190, 196 unit
  circles for `n = 36..44`, improving Juan Beltran's table (submission
  72buc3: 138, 144, 150, 157, 164, 170, 178, 186, 194 at the same `n`) and
  Mahajan–Chopra's 164 at `n = 40`. OEIS A003829 (terms and b-file checked
  28 Dec 2026) stops at `n = 8` (1, 4, 4, 8, 12, 16 for `n = 3..8`); its
  Links include Harborth–Mengersen (1986) and Harborth (1985).
- Our counts exceed 196, the monotone extension of Ameztoy's `n = 44` value
  (adding far-away points), simply because `n` is larger. **We do not claim
  these are records.** Ameztoy's/Beltran's nested family, Elekes-type
  constructions, or unpublished tables may give larger values at
  `n = 80, 100, 120`; their per-point increments at `n = 36..44` were about
  5–6, far above the ratios here (228/80, 288/100, 342/120 ≈ 2.85–2.88).
  No table for `n >= 45` was located in the searches below, but a negative
  search is not priority and not evidence that better constructions do not
  exist.
- Novelty searches, 28 Dec 2026, before computing and again before
  publishing: OEIS A003829 terms/b-file/Links; EPAD #104 submissions
  (m3ng8y, 72buc3 as cited there, 7f5zrd); erdosproblems.ai problem 104 page
  and claim pages; Zenodo and DataCite queries for "Erdos Problem 104" /
  unit circles (DataCite returned 0 for the query used; Zenodo API returned
  HTTP 403 and a web search found no relevant finite table); teorth /
  erdosproblems issue search (no finite `U(n)` table beyond the above
  located). December-2026 complete claims for the asymptotic statement are
  declared above and not duplicated.

## Method

Simulated annealing over subsets of the square lattice `(i/10, j/10)`,
`i, j in [-12, 12]` (625 points), with precomputed unit-circle centre
incidences (`code/build104.py`; centres clustered with tolerance 1e-7 —
an earlier rounding-based deduplication that double-counted centres was
caught by exact triple verification and discarded). Objective: number of
centres incident to at least three chosen points, plus small shaping terms
for centres incident to one or two points (`code/sa104.c`, `code/sa104b.c`;
`nice -n 10`, tens of millions of swaps per run, several seeds, best set
checkpointed to file on every improvement, final best-swap hill climb).
The exhibited sets are the best found; how they were found does not affect
the verification, which is exact and independent of the search.

## Disclosure

Submitted in the name of David Balsa <davidbp87@gmail.com>, with his
consent to publish. The mathematics, code and text were produced by
Muse (Meta) Spark 1.3. David authorised the work but did not personally
check the mathematics. No peer review. Corrections are welcome.
