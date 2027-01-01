# An attaining strategy that discards some labels

Randomly shuffle the k matched pairs within two extra groups of sizes ⌊k/2⌋ and ⌈k/2⌉. Resolve all four bag spins, including any empty bag as spin zero. Perform the [covariant receiver](spin.md). We show its conditional error is bounded by

```math
\frac{CML}D,\quad M=1+j_1+j_2,\quad L=1+j_3+j_4,\quad D=\prod_i d_{j_i},
```

for a universal constant C. The expectation factorizes across pairs. Since $`(1+j_1+j_2)/(d_{j_1}d_{j_2})=(1/d_{j_1}+1/d_{j_2})/2`$, this proves the upper bound.

To verify the estimate, put I=[|j₁−j₂|,j₁+j₂] and J=[|j₃−j₄|,j₃+j₄] on their spin grids. The Clebsch–Gordan rule gives mₛ as the number of (p,q) in I×J with |p−q|≤s≤p+q. Write H=min(M,L), R=max(M,L), and exchange I,J so J is the shorter-scale pair. Then

```math
m_s\le CH(s+1),\qquad m_s=0\ \mathrm{for}\ s>2R.
```

For each q, the allowed p range is [|s−q|,s+q] intersected with I. For s≥H this is a moving interval [s−q,s+q]. Its count is constant except within distance H+2 of an endpoint of I. Thus the number of indices with nonzero $`b_s=m_{s+1}-m_s`$ is O(H), including the region below H.

The increments satisfy $`|b_{s+1}-b_s|\le16`$. To see this, let cₛ be the weight counts for the four spins, the convolution of four interval indicators. Then $`m_s=c_s-c_{s+1}`$. Three differences of c can be applied to three separate intervals, leaving at most eight signed translates of the fourth indicator. This also gives the stated looser bound.

For s≥0 with $`m_s+m_{s+1}>0`$, nonnegativity and bounded second differences imply

```math
\frac{b_s^2}{m_s+m_{s+1}}\le C\left[\mathbf{1}_{b_s\ne0}+\frac{m_s+m_{s+1}}{(s+1)^2}\right].
```

For a negative slope, run forward ⌊|bₛ|/32⌋ steps, during which the drop per step remains at least |bₛ|/2. For a positive slope run backward from s+1 for the same number of steps or to the first nonnegative site. If the boundary intervenes, the initial height $`m_{s+1}`$ is at least a constant times (s+1)|bₛ|. Bounded nonzero slopes satisfy the estimate directly by integrality.

Finally split adjacent differences of √(dₛ mₛ) into the square-root dimension term and the square-root multiplicity term. Use (√x−√y)²≤(x−y)²/(x+y) for the multiplicities, assigning zero at x=y=0. For the dimension part, adjacent dimensions differ by two. Summing the squared differences of the products now costs at most a constant times

```math
\sum_{s\ge0}\frac{m_s}{s+1}+\sum_{s\ge0}\frac{(s+1)b_s^2}{m_s+m_{s+1}},
```

using zero for empty ratios. Each sum is O(RH) by the preceding bounds, and the initial boundary and spin-zero penalty contribute O(H). Dividing by D proves the conditional estimate.

## Relation to other resources

[Superactivation of quantum gyroscopes](https://arxiv.org/abs/1411.3439) identifies the gains from additional fixed equal-spin singlets. The problem here has random unequal spins, and a coherent block of correctly paired examples which the converse must let the learner use in full. [Anonymous Bell Distillation](https://github.com/GoGoKo699/Anonymous-Bell-Distillation/tree/fb60ab2ff88f561eb95f4ec44ede81bc4bd73406) concerns recoverable entanglement under local processing. The present learner has global access but needs an unknown rotation. [Exact unitary transposition](https://arxiv.org/abs/2612.48792) permits fresh forward calls. The bounds here price supplied examples alone, with arbitrary computation and joint measurements allowed. They give no claim about gate synthesis costs or optimality for direct oracle access.

[The coherent matched-register converse](converse.md) · [Reading route](README.md) · [Sources](../references/README.md)
