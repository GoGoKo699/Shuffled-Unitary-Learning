# Verifying the finite examples

Use Python 3.10 or later with its standard library. Run the following command from the repository root, with assertions enabled.

```sh
python3 verification/check.py
```

Expected output

```text
1,210 matched-spin and 6,561 four-spin checks passed.
Largest conditional ratio in test 0.9
```

The test compares direct angular momentum addition with the centered-binomial multiplicity law over 1,210 cases. It checks the spin-zero penalty independently by expanding the retrieval fidelity, then examines second differences and the conditional error ratio on 6,561 four-spin inputs. The sampled maximum is not claimed to be a universal optimum.

[Scientific reading route](../science/README.md) · [Test source](check.py) · [Overview](../README.md)
