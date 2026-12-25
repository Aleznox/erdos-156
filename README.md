# Erdős #156 — a 10-mark maximal Sidon set in {1,…,220}

Let a(n) be the least size of a maximal Sidon subset of {1,…,n}
(Sidon: all pair sums a+b with a≤b distinct; maximal: no further
element of {1,…,n} can be adjoined). OEIS A382397 (Huber, Aug 2026)
gives a(n)=9 for 145≤n≤183 and stops there.

**Claim.** S = {18, 23, 78, 88, 107, 115, 118, 119, 135, 198} is
Sidon and maximal in {1,…,220}. Hence a(220) ≤ 10, and by
translation a(n) ≤ 10 for every 181≤n≤220. In particular
a(184) ∈ {9,10} given the cited a(n)=9 range and no 8-mark maximal
set for n≥145; this package does **not** determine a(184), and no
9-mark maximal set in {1,…,184} was found (local search reached
2 unblocked points; SAT/CEGIS undecided).

Verify: `python3 verify_erdos156.py` (standard library, <1 s).
It checks Sidon-ness and maximality directly from the definition
for n=220 and for every translate used for 181≤n≤220, with
negative controls. Ends PASS/FAIL.

Found by local search (single-replacement hill climbing on the
number of unblocked points); how it was found is irrelevant to
checking it. No claim of absolute bibliographic novelty: no value
or bound for n≥184 was located on the problem page, in OEIS
A382397/A399118, or in web search on 25 December 2026.

License: MIT.
