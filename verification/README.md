# Verify the repeater results

From the repository root, install the verification dependencies in a Python environment and run the checks.

```bash
python -m pip install -r verification/requirements.txt
python verification/run_all.py
```

The script uses a fixed random seed. It enumerates rectangular cuts directly and solves a separate linear program over all fixed-cardinality matchings. The checks cover dense, sparse and product tables, including support-restricted deterministic examples and the rank-two marginal formula.

The qutrit checks construct all 12 success effects for the `(0.8, 0.1, 0.1)` product example. They verify the positive failure effect, conditional Schmidt weights and exact rational mass accounting. They also reproduce the correlated examples with the same marginals and the cyclic Bell measurement followed by endpoint filtering.

An independent constrained numerical optimization checks the full qutrit fidelity frontier on both sides of each transition. The script instantiates the phase and tail-permutation helper measurement, checks its success and failure probabilities, and verifies the deterministic endpoint. The checks compare finite instances. The proofs establish the general statements.

The suite was run with Python 3.12, NumPy 2.3.5 and SciPy 1.17.0.
