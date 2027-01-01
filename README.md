# Learning a gate from two shuffled bags

**How much does a correctly labeled example help when most pairings have been lost?** A learner receives two independently scrambled bags of n qubit Choi pairs and k extra matched pairs of the same unknown gate. After the examples arrive, it must apply the transposed gate to new data.

The best deterministic worst-case process infidelity scales uniformly for 0≤k≤n as

```math
1-F_{\mathrm{opt}}=\Theta\!\left(\frac{1}{\sqrt{n(k+1)}}\right).
```

With no extra labels, the error is of order 1/√n. A matched supply of size √n brings it to order $`n^{-3/4}`$. With k=n it reaches order 1/n. An attaining receiver deliberately shuffles the matched examples into two smaller groups and resolves their spins before estimating and applying the rotation. A converse allows full coherent use of every correct label.

The bags contain maximally entangled gate examples with one side uniformly permuted. The learner has unrestricted joint operations, no further calls and no postselection. The metric is normalized Choi overlap. Circuit size and worst-case diamond error are separate questions.

## Read and reproduce

- [Stored examples and the scaling law](science/result.md)
- [From permutations to spin gradients](science/spin.md)
- [The coherent matched-register converse](science/converse.md)
- [A four-bag receiver](science/receiver.md)
- [30 milestones](learning/README.md) · [Related work](references/README.md) · [Reading guide](llms.txt)

Run `python3 verification/check.py` from the repository root using Python 3.10 or later with its standard library. The [verification guide](verification/README.md) gives the expected output and the limits of the checks.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
