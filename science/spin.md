# From registers to a scalar cost

Ignore the global phase of U and use SU(2). All formulas below apply to the ordinary gate program obtained by swapping the sides for the transpose task. Spin labels run over nonnegative integers or half-integers with fixed parity. In a shuffled bag of size n, apply the Schur transform on one side and its conjugate on the other. The permutation average removes cross terms between spin labels j and replaces the multiplicity pair by independent maximally mixed factors, by Schur orthogonality. There remains a classical spin j, and conditional on it the normalized Choi state of the spin-j representation. With dⱼ=2j+1 its probability is

```math
\pi_n(j)=\frac{d_j^2}{2^n(n/2+j+1)}\binom n{n/2-j}.
```

Here j goes from 0 or 1/2 to n/2 in steps of one, and $`\pi_0`$ is concentrated at zero. The labels can be read without damage. They are independent of U and across bags. By the binomial formula or Stirling bounds, E[1/dⱼ] = O(1/√(n+1)), and E[j+1] = O(√(n+1)). For example the first expectation telescopes to the central binomial probability. For the second, E[j(j+1)]=3n/4 by summing spin variances at the maximally mixed state. The probability of √n ≤ j ≤ 2√n is bounded below by a positive constant for large n by the same formula and Stirling's bounds.

Given all measured labels, the remaining pure program is a normalized Choi vector of a direct product representation of dimension D, decomposing into spins s with multiplicities mₛ. Apply a known change of basis on each side. The multiplicity Bell states may now be removed by a controlled unitary preserving coherence across s. The resulting weights are pₛ=dₛ mₛ/D. From [Bisio et al., Theorem 1 and Eq. (24)](https://arxiv.org/abs/0903.0543), optimal retrieval for these fixed weights is achieved by a covariant estimate followed by the estimated rotation. Its average process fidelity is

```math
F=\frac14\sum_{t\ge0}\left(\sum_{s:\,t\in s\otimes1/2}\sqrt{p_s}\right)^2.
```

Here sums run on the applicable spin lattices. The theorem's bound holds before optimizing the weights. Missing spins have zero weight. For clarity, in the compressed spin basis the covariant measurement has density given by the outer product of the vector formed by summing the unnormalized spin-s Choi vectors of the candidate rotation, each weighted by √dₛ. Use normalized Haar measure and include precisely the occupied spins. Orthogonality of matrix elements normalizes the measurement. Apply the estimated gate to the new input. The covariant receiver has constant fidelity over U, so averaging these conditional optima gives the minimax value as well. In particular, if fₛ=√pₛ with zero extension along its unit-step lattice,

```math
1-F=\frac14\sum_s(f_{s+1}-f_s)^2+\frac14p_0,
```

with p₀=0 on the half-integer lattice. The extra term is necessary because spin zero has only one neighbor under coupling by 1/2.

[Stored examples and the scaling law](result.md) · [Reading route](README.md) · [The coherent matched-register converse](converse.md)
