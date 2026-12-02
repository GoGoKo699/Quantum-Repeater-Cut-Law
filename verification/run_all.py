"""Finite-instance checks for the repeater cut and qutrit fidelity frontier."""

from fractions import Fraction
from itertools import combinations, permutations, product

import numpy as np
from scipy.optimize import brentq, linprog, minimize


ATOL = 1e-10


def subsets(size):
    """Yield the subsets of a finite set in order of cardinality."""
    for cardinality in range(size + 1):
        yield from combinations(range(size), cardinality)


def rectangle_probability(table, rank):
    """Evaluate the cut formula by direct rectangle enumeration."""
    rows, columns = table.shape
    bounds = []
    for left, right in product(subsets(rows), subsets(columns)):
        overlap = rank - (rows - len(left)) - (columns - len(right))
        if overlap > 0:
            weight = table[np.ix_(left, right)].sum()
            bounds.append(rank * weight / overlap)
    return min(bounds)


def matching_linear_program(table, rank):
    """Pack independently enumerated size-rank matchings into table capacities."""
    rows, columns = table.shape
    matchings = [
        tuple(zip(left, right))
        for left in combinations(range(rows), rank)
        for right in permutations(range(columns), rank)
    ]
    capacity_matrix = np.zeros((table.size, len(matchings)))
    for index, matching in enumerate(matchings):
        for row, column in matching:
            capacity_matrix[row * columns + column, index] = 1 / rank
    result = linprog(
        -np.ones(len(matchings)),
        A_ub=capacity_matrix,
        b_ub=table.ravel(),
        bounds=(0, None),
        method="highs",
    )
    if not result.success:
        raise RuntimeError(result.message)
    np.testing.assert_array_less(
        capacity_matrix @ result.x, table.ravel() + ATOL
    )
    return -result.fun, matchings, result.x


def rank_two_probability(table):
    largest_row = table.sum(axis=1).max()
    largest_column = table.sum(axis=0).max()
    return min(1, 2 * (1 - largest_row), 2 * (1 - largest_column))


def random_table(generator, rows, columns, model):
    if model == "product":
        table = np.outer(generator.random(rows), generator.random(columns))
    else:
        table = generator.random((rows, columns))
        if model == "sparse":
            table *= generator.random((rows, columns)) > 0.6
            table[0, 0] += 0.1
    return table / table.sum()


def check_cut_against_matching_lp():
    generator = np.random.default_rng(10991)
    dimensions = [(2, 2), (2, 4), (3, 3), (3, 5), (4, 4), (4, 5)]
    cases = 0
    for rows, columns in dimensions:
        for model in ("product", "dense", "sparse"):
            for _ in range(8):
                table = random_table(generator, rows, columns, model)
                for rank in range(1, min(rows, columns) + 1):
                    cut = rectangle_probability(table, rank)
                    packing, _, _ = matching_linear_program(table, rank)
                    np.testing.assert_allclose(cut, packing, rtol=1e-9, atol=ATOL)
                    if rank == 2:
                        np.testing.assert_allclose(cut, rank_two_probability(table), atol=ATOL)
                    cases += 1

    # These rectangular deterministic examples saturate the row caps. The zero
    # entries also exercise support-restricted instruments.
    for table, rank in [
        (np.array([[1, 1, 0], [0, 0, 2]]) / 4, 2),
        (np.array([[3, 0, 0, 0], [0, 1, 2, 0], [0, 0, 0, 3]]) / 9, 3),
    ]:
        cut = rectangle_probability(table, rank)
        packing, matchings, masses = matching_linear_program(table, rank)
        np.testing.assert_allclose([cut, packing], 1, atol=ATOL)
        ensemble = []
        for matching, mass in zip(matchings, masses):
            if mass <= 1e-13:
                continue
            for label in range(rank):
                coefficients = np.zeros(table.shape, dtype=complex)
                for position, edge in enumerate(matching):
                    coefficients[edge] = np.exp(2j * np.pi * label * position / rank) / np.sqrt(rank)
                ensemble.append((mass / rank, coefficients))
        success, probabilities = helper_effects(table, ensemble)
        np.testing.assert_allclose(probabilities.sum(), 1, atol=ATOL)
        np.testing.assert_allclose(np.diag(success)[table.ravel() > 0], 1, atol=ATOL)
        cases += 1
    return cases


def helper_effects(table, ensemble):
    """Recover physical helper effects from desired pure endpoint outcomes."""
    support = table > 0
    root_table = np.sqrt(table)
    success = np.zeros((table.size, table.size), dtype=complex)
    probabilities = []
    for mass, coefficients in ensemble:
        np.testing.assert_allclose(np.linalg.norm(coefficients), 1, atol=ATOL)
        np.testing.assert_allclose(coefficients[~support], 0, atol=ATOL)
        helper = np.zeros(table.shape, dtype=complex)
        helper[support] = np.sqrt(mass) * coefficients[support].conj() / root_table[support]
        success += np.outer(helper.ravel(), helper.ravel().conj())
        actual = root_table * helper.conj()
        probability = np.linalg.norm(actual) ** 2
        np.testing.assert_allclose(probability, mass, atol=ATOL)
        np.testing.assert_allclose(actual / np.sqrt(probability), coefficients, atol=ATOL)
        probabilities.append(probability)
    remainder = np.eye(table.size) - success
    if np.linalg.eigvalsh(remainder).min() < -ATOL:
        raise AssertionError("Success effects leave a negative failure effect")
    np.testing.assert_allclose(success, np.diag(np.diag(success)), atol=ATOL)
    return success, np.asarray(probabilities)


def spike_table(eta):
    populations = np.array([1 - 2 * eta, eta, eta])
    return np.outer(populations, populations)


def check_exact_qutrit_examples():
    alpha = np.array([0.8, 0.1, 0.1])
    table = np.outer(alpha, alpha)
    diagonal = np.diag(alpha)
    anticorrelated = np.array([[0.6, 0.1, 0.1], [0.1, 0, 0], [0.1, 0, 0]])
    for source, rank, expected in [
        (table, 3, 0.12),
        (table, 2, 0.40),
        (diagonal, 3, 0.30),
        (anticorrelated, 3, 0.00),
    ]:
        np.testing.assert_allclose(source.sum(axis=0), alpha, atol=ATOL)
        np.testing.assert_allclose(source.sum(axis=1), alpha, atol=ATOL)
        cut = rectangle_probability(source, rank)
        packing, _, _ = matching_linear_program(source, rank)
        np.testing.assert_allclose([cut, packing], expected, atol=ATOL)

    cyclic_bell_probability = 0
    for shift in range(3):
        weakest_cell = min(table[row, (row + shift) % 3] for row in range(3))
        cyclic_bell_probability += 3 * weakest_cell
    np.testing.assert_allclose(cyclic_bell_probability, 0.09, atol=ATOL)

    # Exact arithmetic for the weighted matching allocation and POVM diagonal.
    exact_populations = [Fraction(4, 5), Fraction(1, 10), Fraction(1, 10)]
    budgets = [[left * right for right in exact_populations] for left in exact_populations]
    used = [[Fraction(0) for _ in range(3)] for _ in range(3)]
    ensemble = []
    for permutation in permutations(range(3)):
        if permutation[0] == 0:
            continue
        for row, column in enumerate(permutation):
            used[row][column] += Fraction(1, 100)
        for label in range(3):
            coefficients = np.zeros((3, 3), dtype=complex)
            for row, column in enumerate(permutation):
                coefficients[row, column] = np.exp(2j * np.pi * label * row / 3) / np.sqrt(3)
            np.testing.assert_allclose(np.linalg.svd(coefficients, compute_uv=False), 1 / np.sqrt(3))
            ensemble.append((0.01, coefficients))

    expected_remainder = [
        [1, Fraction(3, 4), Fraction(3, 4)],
        [Fraction(3, 4), 0, 0],
        [Fraction(3, 4), 0, 0],
    ]
    for row, column in product(range(3), repeat=2):
        assert 1 - used[row][column] / budgets[row][column] == expected_remainder[row][column]
    assert sum((sum(row) for row in used), Fraction(0)) == Fraction(3, 25)
    success, probabilities = helper_effects(table, ensemble)
    np.testing.assert_allclose(probabilities, 0.01, atol=ATOL)
    np.testing.assert_allclose(np.diag(np.eye(9) - success).real,
                               np.array(expected_remainder, dtype=float).ravel(), atol=ATOL)


def qutrit_frontier(eta, probability):
    """Return the proposed fidelity and the saturating block masses and tilt."""
    exact_probability = min(12 * eta**2, 3 * eta)
    support_probability = 4 * eta * (1 - eta)
    tail_mass = 4 * eta**2
    if probability <= exact_probability:
        return 1.0, None, None
    if probability <= support_probability:
        cross_mass = (probability - tail_mass) / 2
        masses = np.array([0.0, cross_mass, cross_mass, tail_mass])
        tilt = 0.0
    else:
        heavy_mass = probability - support_probability
        cross_mass = 2 * eta * (1 - 2 * eta)
        masses = np.array([heavy_mass, cross_mass, cross_mass, tail_mass])

        def derivative(tilt):
            return (
                np.sqrt(heavy_mass / tilt)
                - 2 * np.sqrt(cross_mass / (1 - tilt))
                + np.sqrt(tail_mass / (1 + tilt))
            )

        tilt = brentq(derivative, 1e-15, 1 - 1e-15)
        np.testing.assert_allclose(derivative(tilt), 0, atol=5e-10)
        # Supporting derivatives of the concave affinity. These are the
        # nonnegative multipliers for the row and tail capacity inequalities.
        grad_heavy = np.sqrt(tilt / heavy_mass)
        grad_cross = np.sqrt((1 - tilt) / cross_mass)
        grad_tail = np.sqrt((1 + tilt) / tail_mass)
        assert grad_cross >= grad_heavy - ATOL
        assert grad_tail + grad_heavy >= 2 * grad_cross - ATOL
    fidelity = (np.sqrt(masses * ideal_block_weights(tilt)).sum() ** 2) / probability
    return fidelity, masses, tilt


def ideal_block_weights(tilt):
    return np.array([tilt, 1 - tilt, 1 - tilt, 1 + tilt]) / 3


def relaxed_fidelity_program(eta, probability):
    """Numerically maximize classical block affinity over all relaxed cuts."""
    row_tail_cap = 2 * eta / probability
    corner_tail_cap = 4 * eta**2 / probability

    def feasibility(variables):
        heavy_heavy, heavy_tail, tail_heavy, tail_tail, tilt = variables[:5]
        squared_terms = variables[5:] ** 2
        actual = np.array([heavy_heavy, heavy_tail, tail_heavy, tail_tail])
        return np.concatenate((
            actual * ideal_block_weights(tilt) - squared_terms,
            [
                row_tail_cap - tail_heavy - tail_tail,
                row_tail_cap - heavy_tail - tail_tail,
                corner_tail_cap - tail_tail,
            ],
        ))

    def objective(variables):
        return -variables[5:].sum()

    def feasibility_derivative(variables):
        derivative = np.zeros((7, 9))
        indices = np.arange(4)
        derivative[indices, indices] = ideal_block_weights(variables[4])
        derivative[indices, 4] = variables[:4] * np.array([1, -1, -1, 1]) / 3
        derivative[indices, indices + 5] = -2 * variables[5:]
        derivative[4, [2, 3]] = -1
        derivative[5, [1, 3]] = -1
        derivative[6, 3] = -1
        return derivative

    small_mass = min(0.05, row_tail_cap / 4, corner_tail_cap / 2)
    starting_mass = np.array([1 - 3 * small_mass, small_mass, small_mass, small_mass])
    outcomes = []
    for tilt in (0.05, 0.5, 0.95):
        prior = np.sqrt(starting_mass * ideal_block_weights(tilt)) / 2
        initial = np.concatenate((starting_mass, [tilt], prior))
        result = minimize(
            objective,
            initial,
            jac=lambda _: np.array([0, 0, 0, 0, 0, -1, -1, -1, -1], dtype=float),
            bounds=[(0, 1)] * len(initial),
            constraints=[
                {
                    "type": "eq",
                    "fun": lambda variables: variables[:4].sum() - 1,
                    "jac": lambda _: np.array([1, 1, 1, 1, 0, 0, 0, 0, 0], dtype=float),
                },
                {"type": "ineq", "fun": feasibility, "jac": feasibility_derivative},
            ],
            method="SLSQP",
            options={"ftol": 1e-10, "maxiter": 500},
        )
        if (result.success and abs(result.x[:4].sum() - 1) < 1e-8
                and feasibility(result.x).min() > -1e-8):
            probabilities = result.x[:4]
            outcomes.append(np.sqrt(probabilities * ideal_block_weights(result.x[4])).sum())
    if not outcomes:
        raise AssertionError((eta, probability, "Numerical block optimization failed"))
    return max(outcomes) ** 2


def block_scaled_qutrit(masses, tilt):
    """Align each of four coefficient blocks with a rotated target."""
    cosine, sine = np.sqrt(tilt), np.sqrt(1 - tilt)
    unitary = np.array([[cosine, sine, 0], [-sine, cosine, 0], [0, 0, 1]])
    target = unitary / np.sqrt(3)
    blocks = [
        np.s_[0:1, 0:1],
        np.s_[0:1, 1:3],
        np.s_[1:3, 0:1],
        np.s_[1:3, 1:3],
    ]
    state = np.zeros((3, 3), dtype=complex)
    probability = masses.sum()
    for block, mass in zip(blocks, masses):
        if mass > 0:
            pattern = target[block]
            state[block] = np.sqrt(mass / probability) * pattern / np.linalg.norm(pattern)
    return state, target


def twirled_qutrit_ensemble(state, probability):
    tails = [[0, 1, 2], [0, 2, 1]]
    signs = [np.array([1, first, second]) for first, second in product((-1, 1), repeat=2)]
    variants = list(product(tails, tails, signs, signs))
    return [
        (
            probability / len(variants),
            state[np.ix_(left, right)] * left_sign[:, None] * right_sign[None, :],
        )
        for left, right, left_sign, right_sign in variants
    ]


def check_qutrit_fidelity_frontier():
    max_optimizer_disagreement = 0.0
    count = 0
    for eta in (0.025, 0.1, 0.249, 0.25, 0.26, 0.3, 0.33, 1 / 3):
        exact_probability = min(12 * eta**2, 3 * eta)
        switch_probability = 4 * eta * (1 - eta)
        thresholds = sorted({0.0, exact_probability, switch_probability, 1.0})
        sample_probabilities = set(thresholds[1:])
        sample_probabilities.update(
            (low + high) / 2 for low, high in zip(thresholds, thresholds[1:])
        )
        table = spike_table(eta)
        np.testing.assert_allclose(rectangle_probability(table, 3), exact_probability, atol=ATOL)
        for probability in sorted(sample_probabilities):
            value, masses, tilt = qutrit_frontier(eta, probability)
            numerical = relaxed_fidelity_program(eta, probability)
            max_optimizer_disagreement = max(max_optimizer_disagreement, abs(value - numerical))
            np.testing.assert_allclose(value, numerical, atol=5e-8, rtol=0)
            if masses is not None:
                state, target = block_scaled_qutrit(masses, tilt)
                np.testing.assert_allclose(abs(np.vdot(target, state)) ** 2, value, atol=ATOL)
                singular_values = np.linalg.svd(state, compute_uv=False)
                np.testing.assert_allclose(singular_values.sum() ** 2 / 3, value, atol=ATOL)
                ensemble = twirled_qutrit_ensemble(state, probability)
                success, probabilities = helper_effects(table, ensemble)
                np.testing.assert_allclose(probabilities.sum(), probability, atol=ATOL)
                heavy, cross_upper, cross_lower, tail = masses
                intended = np.array([
                    [heavy, cross_upper / 2, cross_upper / 2],
                    [cross_lower / 2, tail / 4, tail / 4],
                    [cross_lower / 2, tail / 4, tail / 4],
                ])
                np.testing.assert_allclose(
                    np.diag(success).reshape(3, 3) * table, intended, atol=ATOL
                )
                if probability == 1:
                    np.testing.assert_allclose(success, np.eye(9), atol=ATOL)
            count += 1

    # Near-exact formula as a function of the chosen target infidelity.
    eta = 0.1
    for infidelity in (0.0, 0.005, 0.02, 0.04):
        gamma = (
            np.sqrt((1 - infidelity) / 3) - np.sqrt(2 * infidelity / 3)
        ) ** 2
        assert gamma >= eta / (1 - eta)
        probability = 4 * eta**2 / gamma
        value, _, _ = qutrit_frontier(eta, probability)
        np.testing.assert_allclose(value, 1 - infidelity, atol=ATOL)

    deterministic, _, _ = qutrit_frontier(eta, 1.0)
    return count, max_optimizer_disagreement, deterministic


def main():
    cut_cases = check_cut_against_matching_lp()
    check_exact_qutrit_examples()
    frontier_cases, disagreement, deterministic_fidelity = check_qutrit_fidelity_frontier()
    print(f"Rectangle formula and matching LP agree in {cut_cases} instances.")
    print("Qutrit checks reproduce 12% success and a positive failure effect.")
    print(f"Full qutrit frontier checked at {frontier_cases} parameter points.")
    print(f"Largest frontier versus independent optimizer difference {disagreement:.2e}.")
    print(f"Deterministic qutrit fidelity at eta = 0.1: {deterministic_fidelity:.12f}.")


if __name__ == "__main__":
    main()
