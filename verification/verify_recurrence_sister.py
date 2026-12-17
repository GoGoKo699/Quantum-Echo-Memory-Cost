"""Exact rational checks for the distinct balanced-root recurrence promise.

No sampling or dependencies beyond the Python standard library. The pointwise
arbitrary-tester converse and the classical-cut certificate are maintained in the
linked Quantum-Recurrence-Query-Depth proof, rather than inferred from this check.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import permutations, product

PERMS = list(permutations(range(4)))
SIGN = (1, 1, -1, -1)


def cycles(p):
    unseen = set(range(4))
    result = []
    while unseen:
        c = []
        i = min(unseen)
        while i in unseen:
            unseen.remove(i)
            c.append(i)
            i = p[i]
        result.append(c)
    return result


def solve_linear(a, b):
    """Gaussian elimination in Q, with exact pivoting."""
    z = [list(map(F, row))+[F(v)] for row, v in zip(a, b)]
    n = len(z)
    for i in range(n):
        j = next(j for j in range(i, n) if z[j][i])
        z[i], z[j] = z[j], z[i]
        pivot = z[i][i]
        z[i] = [v/pivot for v in z[i]]
        for j in range(n):
            if j != i and z[j][i]:
                w = z[j][i]
                z[j] = [a-w*b for a, b in zip(z[j], z[i])]
    return [row[-1] for row in z]


@lru_cache(None)
def coefficients(d, k):
    gram = [[d**len(cycles(tuple(p.index(q[i]) for i in range(4))))
             for q in PERMS] for p in PERMS]
    weights = []
    for p in PERMS:
        v = 1
        for c in cycles(p):
            v *= d if sum(SIGN[i] for i in c) % k == 0 else 0
        weights.append(v)
    return tuple(zip(PERMS, solve_linear(gram, weights)))


def probability(d, k, B, j):
    """Joint event (block B, output j), including the block's probability."""
    total = F(0)
    for a, b in product(B, B):
        row = (j, a, b, 0)
        col = (a, 0, j, b)
        total += sum(c for p, c in coefficients(d, k)
                     if all(row[i] == col[p[i]] for i in range(4)))
    return total


def observations(d, sizes):
    labels = []
    offset = 0
    for l, m in enumerate(sizes):
        block = list(range(offset, offset+m))
        for j in range(d):
            labels.append((l, j, probability(d, 2, block, j),
                           probability(d, 4, block, j)))
        offset += m
    assert offset == d
    assert all(a >= 0 and b >= 0 for _, _, a, b in labels)
    assert sum(a for _, _, a, _ in labels) == 1
    assert sum(b for _, _, _, b in labels) == 1
    return labels


def success(labels, decision):
    a = sum(p*decision(l, j) for l, j, p, q in labels)
    b = sum(q*(1-decision(l, j)) for l, j, p, q in labels)
    assert a == b
    return a


def minimax(labels):
    """Fractional classical likelihood-ratio rule, with every event counted."""
    # Events with zero probability under fourth roots have largest likelihood ratio.
    ordered = sorted(labels, key=lambda z: (z[3] == 0, z[2]/z[3] if z[3] else F(0)),
                     reverse=True)
    a = b = F(0)
    for _, _, p, q in ordered:
        if not p+q:
            continue
        f = min(F(1), (1-a-b)/(p+q))
        a += f*p
        b += f*q
        if a+b == 1:
            break
    assert a+b == 1
    return a


def partitions(n, maxm):
    if n == 0:
        yield ()
    else:
        for m in range(min(n, maxm), 0, -1):
            for tail in partitions(n-m, m):
                yield (m,)+tail


def covariant_probs(d, r, k):
    block = list(range(1, r+1))
    result = [F(d*d-1,d*r)*probability(d,k,block,j) for j in range(d)]
    assert all(p >= 0 for p in result) and sum(result) == 1
    return result


def covariant_success(d, r):
    a, b = covariant_probs(d, r, 2), covariant_probs(d, r, 4)
    assert a[0] == F((r+1)*(d+2), d*(d+3))
    assert b[0] == F(d*d-2-2*r, d*(d*d-4))
    alpha = (1-a[0]-b[0])/(sum(a[1:r+1])+sum(b[1:r+1]))
    value = a[0]+alpha*sum(a[1:r+1])
    assert 0 <= alpha <= 1
    assert value == 1-b[0]-alpha*sum(b[1:r+1])
    return alpha, value


def check():
    lab4 = observations(4, (2, 2))
    lab8 = observations(8, (4, 4))
    rule4 = lambda l, j: 1 if j == 0 else F(43,165) if l == 0 else 0
    rule8 = lambda l, j: 1 if j == 0 or (l == 0 and j < 4) else F(185,1328) if l == 0 else 0
    assert success(lab4, rule4) == minimax(lab4) == F(331,495)
    assert success(lab8, rule8) == minimax(lab8) == F(17501,26145)
    # Distinguished block contains 0; remaining block sizes are unordered.
    best = max(minimax(observations(8, (m,)+tail))
               for m in range(1,4) for tail in partitions(8-m,3))
    assert best == F(12937,20895) < F(2,3)
    assert covariant_success(4,2) == (F(25,132),F(23,33))
    assert covariant_success(8,3) == (F(283,398),F(1239,1990))
    assert covariant_success(8,4) == (F(281,664),F(561,830))
    for d in (4,8,16):
        for r in (1,d//2,d-1):
            a, b = covariant_probs(d,r,2)[0], covariant_probs(d,r,4)[0]
            assert a == F((r+1)*(d+2),d*(d+3))
            assert b == F(d*d-2-2*r,d*(d*d-4))
            if r == d//2:
                assert 2*a-b-1 == F(2*d+5,d*(d+2)*(d+3)) > 0
                assert a+b < 1
                assert (1-b)/(2-a-b) > F(2,3)
    print("Recurrence sister: exact block and covariant checks passed; full r=3 cut remains open.")


if __name__ == "__main__":
    check()
