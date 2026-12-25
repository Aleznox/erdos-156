#!/usr/bin/env python3
"""Verify a 10-mark maximal Sidon witness for Erdős #156.

Claim: S = {18,23,78,88,107,115,118,119,135,198} is Sidon and maximal
in {1,...,220}; hence a(220) <= 10, and by translation a(n) <= 10 for
181 <= n <= 220.  (a(n) = least size of a maximal Sidon subset of
{1,...,n}; OEIS A382397 gives a(n)=9 for 145<=n<=183, so this does
not determine a(184).)
"""
S = [18, 23, 78, 88, 107, 115, 118, 119, 135, 198]
N = 220

def is_sidon(A):
    sums = [a + b for i, a in enumerate(A) for b in A[i:]]
    return len(sums) == len(set(sums))

def blocked(A, x):
    # x can be adjoined iff A + {x} is Sidon
    return not is_sidon(sorted(A + [x]))

def main():
    assert len(S) == 10 and all(1 <= s <= N for s in S)
    assert is_sidon(S), "S is not Sidon"
    # maximality in {1..220}, checked directly from the definition
    for x in range(1, N + 1):
        if x not in S:
            assert blocked(S, x), f"{x} can be adjoined"
    # translates give maximal 10-sets in {1..n} for 181<=n<=220:
    # shift left by t=198-n (0<=t<=17); blocked interval [1-t,220-t]
    # covers [1,n] and the shifted set lies in [1,n].
    for n in range(181, 221):
        t = max(0, 198 - n)
        A = [s - t for s in S]
        assert all(1 <= a <= n for a in A) and is_sidon(A)
        for x in range(1, n + 1):
            if x not in A:
                assert blocked(A, x), f"n={n}: {x} can be adjoined"
    # negative controls
    assert not is_sidon([1, 2, 3, 4])          # 1+4 = 2+3
    assert not blocked([1, 2, 4], 8)           # {1,2,4,8} is Sidon
    print("PASS: 10-mark Sidon set maximal in {1..220}; a(n)<=10 for 181<=n<=220")

if __name__ == "__main__":
    main()
