# Verify the repeater results

From the repository root, install the verification dependencies in a Python environment and run the checks.

```bash
python -m pip install -r verification/requirements.txt
python verification/run_all.py
python verification/check_two_level.py
python verification/check_general.py
```

`run_all.py` uses a fixed random seed. It enumerates rectangular cuts directly and solves a separate linear program over all fixed-cardinality matchings. The checks cover dense, sparse and product tables, including support-restricted deterministic examples and the rank-two marginal formula.

The qutrit checks construct all 12 success effects for the `(0.8, 0.1, 0.1)` product example. They verify the positive failure effect, conditional Schmidt weights and exact rational mass accounting. They also reproduce the correlated examples with the same marginals and the cyclic Bell measurement followed by endpoint filtering.

An independent constrained numerical optimization checks the full qutrit fidelity frontier on both sides of each transition. The script instantiates the phase and tail-permutation helper measurement, checks its success and failure probabilities, and verifies the deterministic endpoint.

`check_two_level.py` evaluates the proposed block allocation and the weighted upper bound from the three tail constraints. It compares 600 sampled problems across dimensions 3–29 and checks exchange of the two links. If the constrained solver stops early, the script retries with less initial mass in the three tail blocks, keeping the same convergence and feasibility tests. It also recovers 217 points of the closed qutrit formula, constructs the helper effects for the asymmetric four-dimensional example, and checks a rank-deficient source. The [proof](../science/two-level-fidelity.md) establishes the general statement.

`check_general.py` checks the [rectangular example](../science/general-fidelity.md) with exact rational tail weights and all 24 assignments. It constructs the six success effects explicitly, verifies the failure effect and recovers the two branch scores and their weighted mean. It also tests nested projection bounds for 24 seeded examples with local channels and a helper measurement selected from the endpoint outcomes. These finite checks exercise the proof's ingredients on individual inputs.

The three scripts were run with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0.
