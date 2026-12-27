"""Independent finite checks of the single-pair converse. Run with run_all.py."""
from fractions import Fraction as Q
from itertools import combinations

import numpy as np


def optimum(d, r):
    if (d, r) == (2, 1):
        return Q(1, 4)
    return Q(d*r - 1, d*(d+1))


def check_constants():
    """Evaluate the bounds at the endpoints in the proof with rational inputs."""
    rows = [
        (Q(1112, 2025), Q(1033, 2025), Q(712, 1323)),
        (Q(759, 1280), Q(2793, 5120), Q(3865, 6272)),
        (Q(17, 25), Q(1209, 2000), Q(699, 980)),
    ]
    for d, expected in enumerate(rows, 3):
        a, e = 1-Q(1, d), Q(1, 2*d)
        b, c = (1-Q(1, d*d), Q(2, d)) if d < 5 else (Q(1), Q(0))
        target = a*(1-e)
        s = Q(29, 50)
        small = b*(b*s + e*(1-c*s))
        ends = tuple(b*(a*y*y + (1-y)**2/a + e*(1-c*y*y))
                     for y in (Q(7, 10), Q(6, 7)))
        assert (small, *ends) == expected and max(expected) < target
    assert Q(1, 13) <= Q(5, 18)**2
    for b, e, ell, target in [(Q(8, 9), Q(1, 6), Q(5, 6), Q(5, 9)),
                              (Q(1), Q(1, 8), Q(7, 6), Q(21, 32))]:
        bound = b*(Q(1, 13)+e) + (b*Q(5, 18)+e*ell)**2/target + (e*ell)**2/(1-e)
        assert bound < Q(51, 100) < target


def check_allowances():
    """Exhaust a rational grid, including zeros and the qutrit breakpoints."""
    count = 0
    for d, k in [(3, Q(1, 9)), (4, Q(1, 4))]:
        e = Q(1, d)
        for cuts in combinations(range(1, 12+d), d-1):
            edges = (0, *cuts, 12+d)
            p = [Q(j-i-1, 12) for i, j in zip(edges, edges[1:])]
            assert sum(p) == 1
            t = [(1-e)**2-e*sum(max(0, e-x-y) for y in p) for x in p]
            for i, x in enumerate(p):
                assert t[i] - ((1-2*e)*x + e**2) >= k*(1-x)
                for j in range(i):
                    assert t[i]*t[j] >= (1-k)**2*x*p[j]
            count += 1
    return count


def branch_value(w):
    """Evaluate the Helstrom score without choosing Schmidt bases or an effect."""
    d = w.shape[0]
    w = w/np.linalg.norm(w)
    echo = np.einsum("ijia->ja", w)
    marginal = np.einsum("ijba,ikbc->jakc", w, w.conj())
    h = np.einsum("ja,kc->jakc", echo, echo.conj()) - marginal/d
    h -= np.einsum("jk,ac->jakc", np.eye(d)/d, np.einsum("jajc->ac", h))
    eig = np.linalg.eigvalsh(h.reshape(d*d, d*d))
    assert abs(sum(eig)) < 1e-10
    return d*eig.clip(0).sum()/(d*d-1)


def check_branches():
    """Projectors, Bell flag and complex rank-constrained perturbations."""
    rng = np.random.default_rng(7619)
    count = 0
    for d in range(2, 7):
        for r in range(1, d+1):
            target = float(optimum(d, r))
            v = np.zeros((d, d, r), dtype=complex)
            v[:r, 0, :] = np.eye(r)
            w = np.einsum("ijm,bam->ijba", v, v)
            assert abs(branch_value(w)-(d*r-1)/(d*(d+1))) < 1e-10
            if (d, r) == (2, 1):
                bell = np.einsum("ij,ba->ijba", np.eye(d), np.eye(d))
                assert abs(branch_value(bell)-target) < 1e-10
            for scale in (1e-5, 0.01, 0.1, 1.0):
                x, y = (v + scale*(rng.normal(size=v.shape) +
                                   1j*rng.normal(size=v.shape)) for _ in range(2))
                assert branch_value(np.einsum("ijm,bam->ijba", x, y)) <= target + 1e-10
                count += 1
    return count


def check_exact():
    check_constants()
    grids = check_allowances()
    branches = check_branches()
    print(f"Exact converse: endpoint bounds, {grids} rational flags, {branches} complex perturbations.")


if __name__ == "__main__":
    check_exact()
