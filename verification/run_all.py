"""Reproducible finite checks for Quantum Echo Memory Cost.

These checks corroborate selected finite identities and numerical consequences.
The dimension-uniform and adaptive claims depend on the analytical proofs.
"""
from collections import deque
from fractions import Fraction
import numpy as np

from verify_exact import check_exact, optimum

ATOL = 1e-10
SEED = 20261217


def close(actual, expected, name, atol=ATOL):
    if not np.allclose(actual, expected, rtol=0, atol=atol):
        err = np.max(np.abs(actual - expected))
        raise AssertionError(f"{name}: discrepancy {err:.3e}")


def outer(x):
    return np.outer(x, x.conj())


def canonical(u):
    """Projective-unitary key (global phase is not a channel parameter)."""
    phase = next(z / abs(z) for z in u.ravel() if abs(z) > 1e-8)
    a = u / phase
    return tuple(np.round(np.stack([a.real, a.imag]), 10).ravel())


def projective_clifford(d):
    """Generate the entire single-qudit projective Clifford for d=2 or 3."""
    if d not in (2, 3):
        raise ValueError("The finite fixture uses only d=2 and d=3.")
    j = np.arange(d)
    omega = np.exp(2j * np.pi / d)
    f = omega ** (j[:, None] * j[None, :]) / np.sqrt(d)
    s = np.diag([1, 1j]) if d == 2 else np.diag(omega ** (j * (j - 1) // 2))
    x = np.roll(np.eye(d), 1, axis=0)
    pending = deque([np.eye(d, dtype=complex)])
    seen = {}
    while pending:
        u = pending.popleft()
        key = canonical(u)
        if key in seen:
            continue
        seen[key] = u
        pending.extend(g @ u for g in (f, s, x))
        if len(seen) > d**3 * (d**2 - 1):
            raise AssertionError("Unexpected Clifford group order")
    assert len(seen) == d**3 * (d**2 - 1)
    result = list(seen.values())
    for u in result:
        close(u.conj().T @ u, np.eye(d), "unitarity")
    return result


def isometry(rows, cols, rng):
    a = rng.normal(size=(rows, cols)) + 1j * rng.normal(size=(rows, cols))
    return np.linalg.qr(a)[0]


def trace_norm(a):
    return float(np.linalg.svd(a, compute_uv=False).sum())


def choi(u):
    """Normalized pure Choi state; factor order (output,input)."""
    return outer(u.reshape(-1) / np.sqrt(u.shape[0]))


def crossed_product(a, b, d):
    """Place (out1,in2) and (in1,out2) two-factor operators into
    (out1,in1,out2,in2) product order.
    """
    return np.kron(a, b).reshape((d,) * 8).transpose(
        0, 2, 3, 1, 4, 6, 7, 5
    ).reshape(d**4, d**4)


def check_parallel(d, ensemble):
    unitary_choi = [choi(u) for u in ensemble]
    phi = choi(np.eye(d))
    j0 = np.eye(d**4) / d**4
    close(np.mean(unitary_choi, axis=0), np.eye(d*d) / d**2, "one-call marginal")
    j1 = np.mean(
        [np.kron(choi(u), choi(u.conj().T)) for u in ensemble], axis=0
    )
    delta = j1 - j0
    # Crossed Bell factors express the two-call Haar fourth moment.
    c = phi - np.eye(d*d) / d**2
    expected_delta = crossed_product(c, c, d) / (d*d - 1)
    close(delta, expected_delta, "parallel Choi difference")
    exact_tv = 2 * (d*d - 1) / d**4
    close(trace_norm(delta) / 2, exact_tv, "parallel optimal value (Bell probes)")
    eig = np.linalg.eigvalsh(j1)
    close(np.sort(eig), np.sort(np.array(
        [0.] * (2 * (d*d - 1)) +
        [1. / (d*d * (d*d - 1))] * (d*d - 1)**2 +
        [1. / d**2]
    )), "inverse-pair Choi spectrum")
    assert np.linalg.eigvalsh(j0 - j1 / d**2).min() > -ATOL
    # The unrestricted sequential maximally-entangled echo returns with
    # probability |Tr(VU)/d|^2, independent draws at H0 and exact 1 at H1.
    p1 = np.mean([abs(np.trace(u.conj().T @ u) / d)**2 for u in ensemble])
    p0 = np.mean([abs(np.trace(u) / d)**2 for u in ensemble])
    close(p1, 1., "full-memory H1 return")
    close(p0, 1 / d**2, "full-memory H0 return")
    print(
        f"d={d}: parallel TV={exact_tv:.12g}; full-memory TV={p1-p0:.12g}; "
        f"Choi identity max error={np.max(np.abs(delta-expected_delta)):.3e}"
    )


CONTRASTS = (0.01, 0.25, 0.8, 1.0)


def check_reverse_step(null, inverse, pos, loss, r):
    """One unnormalized flag block. Use the Clifford average for the alternative."""
    assert np.linalg.eigvalsh(2*r*null - pos).min() >= -ATOL
    assert np.linalg.eigvalsh(3*null - loss).min() >= -ATOL
    mass, vectors = np.linalg.eigh(null)
    keep = mass > 1e-13
    root = vectors[:, keep] * np.sqrt(mass[keep])
    whitening = vectors[:, keep] / np.sqrt(mass[keep])
    close(root @ root.conj().T, null, "support restriction")
    values = []
    for lam in CONTRASTS:
        alt = (1-lam)*null + lam*inverse
        k, basis = np.linalg.eigh(whitening.conj().T @ alt @ whitening)
        assert k.min() >= -1e-8
        # Columns encode the common states multiplied by square roots of
        # their null weights. This includes the probability of this flag.
        columns = root @ basis
        close(columns @ columns.conj().T, null, "reverse null")
        close((columns*k) @ columns.conj().T, alt, "reverse alternative")
        q = np.linalg.norm(columns, axis=0)**2
        values.append(q @ np.sqrt(np.maximum(k, 0)))
    return np.array(values)


def return_law(d, r, lam):
    if r <= d:
        p0, p1 = 1/d, (r+1)/(d+1)
    else:
        p0, p1 = 1/(d*min(r//d, d)), 1.
    return p0, p0 + lam*(p1-p0)


def coefficient(p, q):
    return np.sqrt(p*q) + np.sqrt((1-p)*(1-q))


def check_affinities(d, r, affinities):
    alpha, m = min(1, r/d), min(r, d*d)
    for lam, f in zip(CONTRASTS, affinities):
        g = coefficient(*return_law(d, r, lam))
        x = min(lam*alpha, lam**2*alpha*m)
        assert 1-f <= 24*x + ATOL
        assert f >= max(np.sqrt(1-lam), 1/np.sqrt(m+1)) - ATOL
        assert 1-alpha <= 7*np.sqrt(f) + ATOL
        assert g <= 6*f**0.25 + ATOL


def check_confidence():
    from math import comb
    count = 0
    for d in (2, 3, 4, 16, 64, 1024):
        for r in sorted({1, d//2, d-1, d, d+1, d*d-1, d*d, d*d+1}):
            for lam in CONTRASTS:
                p, q = return_law(d, r, lam)
                g = coefficient(p, q)
                alpha, m = min(1, r/d), min(r, d*d)
                x = min(lam*alpha, lam**2*alpha*m)
                assert x/216 - ATOL <= 1-g <= x + ATOL
                for n in (1, 3, 12):
                    # Enumerate count likelihoods including zero-probability tails.
                    def probs(t):
                        return np.array([comb(n, j)*t**j*(1-t)**(n-j)
                                         for j in range(n+1)])
                    null, alt = probs(p), probs(q)
                    close(np.sqrt(null*alt).sum(), g**n, "product affinity")
                    assert np.minimum(null, alt).sum() <= g**n + ATOL
                    count += 1
    print(f"{count} return-count laws checked, including full and excess widths.")


def check_sequential(d, ensemble, rng):
    """General first pure input, a four-outcome instrument and flag-dependent
    second encoding with a fresh idler; compare complete unnormalized
    outcome blocks with the analytical identity.
    """
    maxerr = 0.
    fixtures = 0
    for r in range(1, d*d + 1):
        for _ in range(12 if r <= d else 3):
            # The idler can have dimension d after Schmidt compression.
            psi = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d,d))
            psi /= np.linalg.norm(psi)
            m = max(4, (d*d + r - 1) // r)
            k = isometry(m*r, d*d, rng).reshape(m, r, d, d)
            side = max(d + 1, (r + d - 1) // d)
            w_enc = [isometry(d*side, r, rng).reshape(d, side, r) for _ in range(m)]
            mass0 = mass1 = e_mass = tv = 0.
            affinities = np.zeros(len(CONTRASTS))
            for x in range(m):
                v = np.einsum("mic,jc->ijm", k[x], psi)
                w = np.einsum("bsm,ijm->ijbs", w_enc[x], v)
                s0 = np.einsum("ijbs,ijbt->st", w, w.conj())
                rho0 = np.kron(np.eye(d), s0) / d**2

                e = np.einsum("ijis->js", w).reshape(-1)
                a = sum(outer(w[i,:,b,:].reshape(-1)) for i in range(d) for b in range(d))
                eb = e.reshape(d, side)
                b = np.kron(np.eye(d), eb.T @ eb.conj())
                dif = (rho0 + outer(e) - (a+b)/d) / (d*d-1)

                # In the correlated ensemble the output amplitude is
                # sum U_ij conjugate(U_ba) |a> w_ij,b.
                actual = np.zeros_like(rho0)
                for u in ensemble:
                    out = np.einsum("ij,ba,ijbs->as", u, u.conj(), w).reshape(-1)
                    actual += outer(out) / len(ensemble)
                maxerr = max(maxerr, np.linalg.norm(actual-rho0-dif))
                close(actual-rho0, dif, "sequential fourth-moment identity")
                close(np.trace(actual), np.trace(rho0), "flag marginal")
                if r <= d:
                    budget = np.trace(rho0).real*float(optimum(d, r))
                    assert trace_norm(actual-rho0)/2 <= budget + ATOL
                assert np.linalg.eigvalsh(rho0).min() >= -ATOL
                assert np.linalg.eigvalsh(actual).min() >= -ATOL
                kappa = r + 1 - (r - 1) / (d*d - 1)
                assert np.linalg.eigvalsh(kappa*rho0 - actual).min() >= -ATOL

                pos = (rho0 + outer(e)) / (d*d-1)
                loss = (a+b) / (d*(d*d-1))
                affinities += check_reverse_step(rho0, actual, pos, loss, r)
                tv += trace_norm(dif)/2
                e_mass += np.vdot(e,e).real
                mass0 += np.trace(rho0).real
                mass1 += np.trace(actual).real
            close(mass0, 1., "independent total probability")
            close(mass1, 1., "inverse total probability")
            assert e_mass <= r*d + ATOL
            assert tv <= min(1., (1+r*d)/(d*d-1)) + ATOL
            if r <= d:
                assert tv <= float(optimum(d, r)) + ATOL
            check_affinities(d, r, affinities)
            fixtures += 1
    print(f"d={d}: {fixtures} seeded instrument fixtures (r through d²); max Frobenius error={maxerr:.3e}")


def check_cyclic(d, ensemble):
    """Actual projector instrument and output return test, including d=3,r=2."""
    head = np.eye(d)[:,0]
    for r in range(1, d+1):
        kraus = []
        for x in range(d):
            p = np.zeros((d,d))
            idx = (x + np.arange(r)) % d
            p[idx,idx] = 1.
            kraus.append(p / np.sqrt(r))
        close(sum(k.conj().T@k for k in kraus), np.eye(d), "Kraus completeness")
        p1 = np.mean([
            sum(abs(head.conj() @ u.conj().T @ k @ u @ head)**2 for k in kraus)
            for u in ensemble
        ])
        # Independently sampled second unitary, integrated via 1-design:
        # the second output is I/d multiplied by the branch probability.
        p0 = 1/d * np.mean([
            sum(np.linalg.norm(k@u@head)**2 for k in kraus) for u in ensemble
        ])
        close(p0, 1/d, "cyclic H0 return")
        close(p1, (r+1)/(d+1), "cyclic H1 return")


def check_dimension_arithmetic():
    """Exact rational consequences of the arbitrary-d symbolic expressions."""
    count = 0
    for d in range(2, 81):
        for r in range(1, d+1):
            p0 = Fraction(1,d)
            p1 = Fraction(r+1,d+1)
            delta = p1-p0
            lower = Fraction(d*r-1, d*(d+1))
            upper = min(Fraction(1), Fraction(d*r+1,d*d-1))
            assert delta == lower > 0 and lower <= upper
            assert lower <= optimum(d, r) <= min(upper, Fraction(r, d))
            assert (lower < optimum(d, r)) == ((d, r) == (2, 1))
            assert delta >= Fraction(r,3*d)
            assert max(p0,p1) <= Fraction(2*r,d)
            assert upper <= Fraction(2*r,d)
            # Dilute the inverse hypothesis; midpoint variance bound
            # contains both the background and correlated-event terms.
            for lam in (Fraction(1), Fraction(1,2), Fraction(1,10)):
                p_lam = p0 + lam*delta
                assert p_lam <= min(Fraction(1), Fraction(1+lam*r,d))
                # Required order via variance: (1/d + lam*r/d)/(lam*r/d)^2.
                variance_bound = (p0+lam*Fraction(r,d))/(lam*Fraction(r,d))**2
                assert variance_bound == Fraction(d,1)/(lam*lam*r*r) + Fraction(d,1)/(lam*r)
            count += 1
    print(f"{count} exact rational dimension pairs; signal and sampling inequalities checked.")


def check_bell_flag(clifford):
    """Bell exception. A qubit with classical gap record can beat
    the simple rank-one echo projection.
    """
    i = np.eye(2)
    x = np.array([[0,1],[1,0]])
    y = np.array([[0,-1j],[1j,0]])
    z = np.diag([1,-1])
    paul = [i,x,y,z]
    p1 = np.mean([
        sum(abs(np.trace(q.conj().T @ u)/2)**4 for q in paul)
        for u in clifford
    ])
    p0 = 1/4
    close(p1, 1/2, "Bell flag inverse acceptance")
    close(p1-p0, 1/4, "Bell flag TV")
    assert p1-p0 > 1/6
    print("d=2, r=1: Bell flag return 1/2 vs 1/4, TV=1/4 > projection TV=1/6.")


def main():
    rng = np.random.default_rng(SEED)
    for d in (2,3):
        ensemble = projective_clifford(d)
        print(f"d={d}: {len(ensemble)} projective Clifford elements.")
        check_parallel(d, ensemble)
        check_sequential(d, ensemble, rng)
        check_cyclic(d, ensemble)
        if d == 2:
            check_bell_flag(ensemble)
    check_dimension_arithmetic()
    check_exact()
    check_confidence()
    from verify_recurrence_sister import check as check_recurrence_sister
    check_recurrence_sister()
    print("All finite checks passed.")


if __name__ == "__main__":
    main()
