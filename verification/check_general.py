"""Check a rectangular fidelity certificate and test the nested rectangle bounds."""

from fractions import Fraction as Q
from itertools import permutations

import numpy as np


COUNTS = np.array([[41, 16, 0, 0], [0, 9, 0, 4], [9, 0, 1, 0]])
MATCHINGS = [(0, 1, 2), (1, 3, 0)]


def check_upper():
    """Bound the fidelity by enumerating all assignments and pricing each tail."""
    r = np.array([[5, 4, 3, 3], [4, 3, 2, 2], [3, 2, 1, 1]])
    b = max(sum(int(r[i, c]) for i, c in enumerate(perm))
            for perm in permutations(range(4), 3))
    assert b == 9
    mu = Q(1, 5)

    def price(i, j):
        return Q(1, int(r[i, j])) - mu if min(i, j) >= 0 else Q(0)

    a = Q(4, 5) * mu
    for i, j in np.ndindex(COUNTS.shape):
        delta = price(i, j) - price(i-1, j) - price(i, j-1) + price(i-1, j-1)
        assert delta >= 0
        a += delta * Q(int(COUNTS[i:, j:].sum()), 80)
    assert a == Q(9, 40)
    assert a * b / (3 * Q(4, 5)) == Q(27, 32)
    # The last two columns form a joint capacity of 5/80.
    allocation = np.zeros_like(COUNTS)
    for matching, units in zip(MATCHINGS, [1, 4]):
        allocation[np.arange(3), matching] += units
    assert np.all(allocation <= COUNTS)
    assert allocation.sum() == 3 * COUNTS[:, 2:].sum() == 15


def check_instrument():
    """Construct all six effects directly on the source and correct their phases."""
    source = np.sqrt(COUNTS / 80)
    success = np.zeros((12, 12), complex)
    probs, scores = [], []
    for matching in MATCHINGS:
        p, score = 0.0, 0.0
        for outcome in range(3):
            phases = np.exp(2j * np.pi * outcome * np.arange(3) / 3)
            ket = np.zeros_like(source, complex)
            ket[np.arange(3), matching] = phases / np.sqrt(3)
            ket[0, 0] *= 5 / np.sqrt(41)
            success += np.outer(ket, ket.conj())
            output = source * ket.conj()
            p += np.vdot(output, output).real
            corrected = output[:, matching] * phases[:, None]
            score += abs(np.trace(corrected))**2 / 3
        probs.append(p)
        scores.append(score)
    expected = (COUNTS > 0).astype(float)
    expected[0, 0] = 25 / 41
    np.testing.assert_allclose(success, np.diag(expected.ravel()), atol=1e-13, rtol=0)
    assert np.linalg.eigvalsh(np.eye(12) - success).min() >= -1e-13
    np.testing.assert_allclose(probs, [35/80, 29/80], atol=1e-13, rtol=0)
    np.testing.assert_allclose(np.divide(scores, probs), [27/35, 27/29],
                               atol=1e-13, rtol=0)
    assert abs(sum(scores) / sum(probs) - 27/32) < 1e-13


def check_nested_tails():
    """Use local channels followed by a conditional helper measurement."""
    rng = np.random.default_rng(321)

    def iso(rows, cols):
        matrix = rng.normal(size=(rows, cols)) + 1j*rng.normal(size=(rows, cols))
        return np.linalg.qr(matrix)[0]

    for m, n, k in [(4, 5, 3), (4, 4, 4), (3, 4, 2)]:
        for _ in range(8):
            p = rng.dirichlet(np.ones(m*n)).reshape(m, n)
            x = np.zeros_like(p)
            alpha = np.sort(rng.uniform(size=m))[::-1]
            beta = np.sort(rng.uniform(size=n))[::-1]
            reciprocal = 1 / (0.2 + alpha[:, None] + beta)
            for a in iso(3*k, m).reshape(3, k, m):
                left = np.linalg.qr(a)[0]
                for b in iso(3*k, n).reshape(3, k, n):
                    right = np.linalg.qr(b)[0]
                    # Accept half the outcomes in this branch's own helper basis.
                    for v in iso(m*n, m*n)[:m*n//2]:
                        z = a @ (np.sqrt(p)*v.reshape(m, n)) @ b.T
                        x[:k, :k] += abs(left.conj().T @ z @ right.conj())**2
            for i, j in np.ndindex(p.shape):
                assert x[i:, j:].sum() <= p[i:, j:].sum() + 1e-12
            # Greedily fill the same total mass using the largest reciprocals.
            remaining, weighted = x.sum(), 0.
            for idx in np.argsort(-reciprocal.ravel()):
                used = min(remaining, p.flat[idx])
                weighted += used * reciprocal.flat[idx]
                remaining -= used
            assert (x * reciprocal).sum() <= weighted + 1e-12


if __name__ == "__main__":
    check_upper()
    check_instrument()
    check_nested_tails()
    print("General frontier checks passed: exact 27/32, six effects, 24 channel tests.")
