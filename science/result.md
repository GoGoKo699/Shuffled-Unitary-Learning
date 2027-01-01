# What a few correct labels buy in quantum gate learning

Two batches each contain n normalized Choi pairs of the same unknown qubit gate U. In each batch the halves on one side have been independently and uniformly permuted, without a record. A further k pairs are correctly matched. After receiving the whole program, the learner must apply the transpose of U to one arbitrary input. The learner can act jointly on every register but has no further calls, no postselection and no performance credit for retaining the program.

Measure error by one minus process fidelity, the overlap of the delivered channel's normalized Choi state with the target Choi vector. Optimize worst-case error over U. Uniformly for 0≤k≤n the optimum is

```math
\Theta\!\left(1/\sqrt{n(k+1)}\right).
```

Thus a growing sublinear supply of matched examples can improve the error by an unbounded factor, even though it cannot reach order 1/n by itself. Ordinary gate learning has the same law. Swapping the two sides of every program changes U into its transpose, leaving the shuffle law unchanged since the inverse of a uniform permutation is uniform.

[Reading route](README.md) · [From permutations to spin gradients](spin.md)
