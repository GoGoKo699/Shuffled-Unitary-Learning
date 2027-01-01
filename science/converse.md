# Converse with all k labels retained

Condition on the positive-probability event that both large spins j₁,j₂ lie in [√n,2√n]. Write a=|j₁−j₂|, b=j₁+j₂ and $`D_0=d_{j_1}d_{j_2}`$. Before adding the k matched qubits the multiplicity is one throughout [a,b]. Let Z be a centered binomial, the sum of k independent signs of size 1/2. Weight counting followed by taking adjacent differences gives

```math
p_s=\frac{2s+1}{D_0}\sum_{\ell=a}^b[\Pr(Z=s-\ell)-\Pr(Z=s+\ell+1)].
```

Indeed a spin l contributes every magnetic weight from −l to l once. Convolution with Z and subtraction at s+1 leave the two endpoints. This calculation keeps coherence across the matched qubits' spin sectors.

For k≤c₀ n with c₀=1/1024, take s₋ rounded down from b−5√(k+1) and s₊ rounded up from b+5√(k+1) on the allowed lattice. For large n the interval [s₋−b,s₋−a] contains all lattice values with |Z|≤4√(k+1). The reflected interval starts above that range. By Var Z=k/4 the bracket sum at s₋ is at least 1−2/64, whereas at s₊ it is at most 1/64. Both prefactors are comparable to 1/√n and their ratio can be bounded by two. The zero extension is used whenever s₊ lies above the available spins. Thus the difference between the two square roots is at least a constant times $`n^{-1/4}`$. Cauchy–Schwarz along the intervening O(√(k+1)) steps, followed by averaging over the event of probability bounded away from zero, proves the desired lower bound, including k=0.

For $`c_0 n\lt k\le n`$, $`\mathbb E_p[s(s+1)]`$=j₁(j₁+1)+j₂(j₂+1)+3k/4=O(n). At least half the mass lies below C√n. Some square root there is at least a constant times $`n^{-1/4}`$. Sum its differences from the zero just before the spin lattice and use Cauchy–Schwarz to get Ω(1/n), which suffices in this range.

[From permutations to spin gradients](spin.md) · [Reading route](README.md) · [A four-bag receiver](receiver.md)
