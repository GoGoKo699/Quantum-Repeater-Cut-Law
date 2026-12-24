"""Check the fidelity frontier for two-level pure repeater links."""

from itertools import product

import numpy as np
from scipy.optimize import brentq, minimize, minimize_scalar

from run_all import helper_effects, qutrit_frontier, rectangle_probability


def block_weights(u, v):
    return np.array([(1 - u) * (1 - v), (1 - u) * v, u * (1 - v), u * v])


def target_weights(d, r, s, c):
    return np.array([c, r - c, s - c, d - r - s + c])


def fixed_overlap_allocation(weights, target, probability):
    if probability == 1:
        return weights.copy()
    free = target > 0
    allocated = np.zeros(4)
    if probability >= weights[free].sum():
        allocated[free] = weights[free]
        remaining = probability - allocated.sum()
        for i in np.flatnonzero(~free):
            allocated[i] = min(remaining, weights[i])
            remaining -= allocated[i]
        return allocated
    while np.any(free):
        level = (probability - allocated.sum()) / target[free].sum()
        settled = free & (weights < level * target)
        if not settled.any():
            allocated[free] = level * target[free]
            break
        allocated[settled] = weights[settled]
        free[settled] = False
    return allocated


def boxed_frontier(d, r, s, u, v, probability):
    weights = block_weights(u, v)
    lower, upper = max(0, r + s - d), min(r, s)

    def negative_bracket(overlap):
        target = target_weights(d, r, s, overlap)
        x = fixed_overlap_allocation(weights, target, probability)
        return -np.sqrt(x * target).sum()

    opt = minimize_scalar(
        negative_bracket, bounds=(lower, upper), method="bounded", options={"xatol": 1e-13}
    )
    overlap = min((lower, opt.x, upper), key=negative_bracket)
    target = target_weights(d, r, s, overlap)
    x = fixed_overlap_allocation(weights, target, probability)
    fidelity = negative_bracket(overlap) ** 2 / (d * probability)
    return fidelity, overlap, x


def bell_baseline(a, b):
    d = len(a)
    return sum(np.sum(np.sqrt(a * np.roll(b, shift))) ** 2 / d for shift in range(d))


def overlap_unitary(d, r, s, overlap):
    low, high = max(0, r + s - d), min(r, s)
    rotation_count = high - low
    cosine = np.sqrt((overlap - low) / rotation_count)
    sine = np.sqrt(1 - cosine**2)
    unitary = np.eye(d)
    for index in range(rotation_count):
        partner = max(r, s) + index
        unitary[np.ix_([index, partner], [index, partner])] = [[cosine, -sine], [sine, cosine]]
    return unitary


def verify_measurement(d, r, s, u, v, probability):
    fidelity, overlap, x = boxed_frontier(d, r, s, u, v, probability)
    target = target_weights(d, r, s, overlap)
    unitary = overlap_unitary(d, r, s, overlap)
    left_groups = (slice(0, r), slice(r, d))
    right_groups = (slice(0, s), slice(s, d))
    matrix = unitary.copy()
    for i, (rows, cols) in enumerate(product(left_groups, right_groups)):
        assert abs(np.linalg.norm(unitary[rows, cols]) ** 2 - target[i]) < 1e-12
        matrix[rows, cols] *= np.sqrt(x[i] / target[i]) if target[i] else 0
    assert abs(np.linalg.norm(matrix) ** 2 - probability) < 1e-12
    assert abs(abs(np.vdot(unitary, matrix)) ** 2 / (d * probability) - fidelity) < 1e-12

    a = np.r_[np.full(r, (1 - u) / r), np.full(d - r, u / (d - r))]
    b = np.r_[np.full(s, (1 - v) / s), np.full(d - s, v / (d - s))]
    table = np.outer(a, b)
    left_permutations = [
        np.r_[np.roll(np.arange(r), i), np.roll(np.arange(r, d), j)]
        for i, j in product(range(r), range(d - r))
    ]
    right_permutations = [
        np.r_[np.roll(np.arange(s), i), np.roll(np.arange(s, d), j)]
        for i, j in product(range(s), range(d - s))
    ]
    phases = [np.exp(2j * np.pi * phase * np.arange(d) / d) for phase in range(d)]
    outcomes = list(product(left_permutations, right_permutations, phases, phases))
    ensemble = []
    for rows, cols, left_phase, right_phase in outcomes:
        multiplier = np.outer(left_phase, right_phase)
        branch = matrix[np.ix_(rows, cols)] * multiplier
        corrected_target = unitary[np.ix_(rows, cols)] * multiplier
        np.testing.assert_allclose(
            abs(np.vdot(corrected_target, branch)) ** 2 / (d * probability), fidelity, atol=1e-12
        )
        ensemble.append((probability / len(outcomes), branch / np.sqrt(probability)))
    success, probabilities = helper_effects(table, ensemble)
    np.testing.assert_allclose(probabilities.sum(), probability, atol=1e-12)
    if probability == 1:
        np.testing.assert_allclose(np.diag(success), (table.ravel() > 0).astype(float), atol=1e-12)


def cut_certificate(d, r, s, u, v, probability):
    """Evaluate the analytic upper bound, rounding away from singular endpoints."""
    lower, upper = max(0, r + s - d), min(r, s)
    epsilon = 1e-10 * (upper - lower)
    left, right = lower + epsilon, upper - epsilon
    weights = block_weights(u, v)

    def ratios(c):
        target = target_weights(d, r, s, c)
        return np.sqrt(fixed_overlap_allocation(weights, target, probability) / target)

    def slope(c):
        return ratios(c) @ np.array([1, -1, -1, 1])

    if slope(left) <= 0:
        overlap = left
    elif slope(right) >= 0:
        overlap = right
    else:
        overlap = brentq(slope, left, right, xtol=1e-13)
    R = ratios(overlap)
    r00, r01, r10, r11 = 1 / R
    multipliers = np.array([r10 - r00, r01 - r00, r00 + r11 - r10 - r01])
    first = probability * r00 + np.maximum(multipliers, 0) @ np.array([u, v, u * v])
    second = max(R @ target_weights(d, r, s, endpoint) for endpoint in (lower, upper))
    return first * second / (d * probability)


def compare_cut_relaxation():
    rng = np.random.default_rng(382964)
    worst = 0.0
    boundaries = 0
    for _ in range(600):
        d = int(rng.integers(3, 30))
        r, s = map(int, rng.integers(1, d, size=2))
        u, v = rng.uniform(0.01, 0.999, 2) * np.array([(d - r) / d, (d - s) / d])
        probability = rng.uniform(0.01, 0.999)
        lower, upper = max(0, r + s - d), min(r, s)
        fidelity, overlap, x = boxed_frontier(d, r, s, u, v, probability)
        swapped_fidelity, _, _ = boxed_frontier(d, s, r, v, u, probability)
        assert abs(fidelity - swapped_fidelity) < 2e-10
        boundaries += int(overlap == lower or overlap == upper)

        def negative_bracket(z):
            return -np.sqrt(np.maximum(z[:4] * target_weights(d, r, s, z[4]), 0)).sum()

        def have_mass(z):
            return z[:4].sum() - probability

        def satisfy_cuts(z):
            return np.array([u * v - z[3], u - z[2] - z[3], v - z[1] - z[3]])

        constraints = [
            {"type": "eq", "fun": have_mass},
            {"type": "ineq", "fun": satisfy_cuts},
        ]
        start = np.r_[0.91 * x + 0.09 * np.array([probability, 0, 0, 0]), overlap]
        # Near a thin tail SLSQP can stop its line search before convergence.
        # Retry from a point further inside the cut constraints. Moving mass
        # into 00 preserves normalization and can only relax the three cuts.
        for fraction in (1.0, 0.96, 0.8):
            initial = start.copy()
            initial[1:4] *= fraction
            initial[0] += (1 - fraction) * start[1:4].sum()
            cut_opt = minimize(
                negative_bracket,
                initial,
                method="SLSQP",
                constraints=constraints,
                bounds=[(0, probability)] * 4 + [(lower, upper)],
                options={"ftol": 1e-11, "maxiter": 1000},
            )
            if cut_opt.success:
                break
        assert cut_opt.success, cut_opt.message
        assert abs(have_mass(cut_opt.x)) < 1e-8 and min(satisfy_cuts(cut_opt.x)) > -1e-8
        assert cut_opt.fun**2 / (d * probability) - fidelity < 2e-7
        bound = cut_certificate(d, r, s, u, v, probability)
        assert bound >= fidelity - 1e-11
        gap = bound - fidelity
        worst = max(worst, gap)
    assert worst < 2e-7, worst
    return worst, boundaries


def main():
    a = np.array([0.7, 0.1, 0.1, 0.1])
    b = np.array([0.4, 0.4, 0.1, 0.1])
    assert abs(rectangle_probability(np.outer(a, b), 4) - 0.24) < 1e-12
    assert boxed_frontier(4, 1, 2, 0.3, 0.2, 0.24)[0] > 1 - 1e-12
    cases = [(0.3, 0.99641016151375), (0.6, 0.87904622538197), (1.0, 0.73025550794004)]
    for probability, expected in cases:
        fidelity, _, _ = boxed_frontier(4, 1, 2, 0.3, 0.2, probability)
        assert abs(fidelity - expected) < 1e-10
        verify_measurement(4, 1, 2, 0.3, 0.2, probability)
    assert abs(bell_baseline(a, b) - 0.72394767043840) < 1e-12

    for eta in [0.05, 0.1, 0.2, 0.25, 0.28, 0.32, 1 / 3]:
        points = np.r_[np.linspace(0.01, 1, 30), min(3 * (2 * eta)**2, 3 * eta)]
        for p in points:
            actual, _, _ = boxed_frontier(3, 1, 1, 2 * eta, 2 * eta, float(p))
            expected, _, _ = qutrit_frontier(eta, float(p))
            assert abs(actual - expected) < 3e-8

    # A link supported on two of four modes gives the target at most rank-two overlap.
    for probability in (0.24, 1.0):
        deficient, _, _ = boxed_frontier(4, 2, 2, 0.0, 0.0, probability)
        np.testing.assert_allclose(deficient, 0.5, atol=1e-12)
        verify_measurement(4, 2, 2, 0.0, 0.0, probability)

    worst, boundaries = compare_cut_relaxation()
    print(f"Full-rank and rank-deficient measurements and 217 identical-qutrit values pass.")
    print(f"600 random cut/box and label-swap checks pass, {boundaries} boundary optima, max gap {worst:.3e}.")


if __name__ == "__main__":
    main()
