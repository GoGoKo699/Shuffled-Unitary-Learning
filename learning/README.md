# A learning route through shuffled unitary learning

## From the textbook to the model

John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018.

Use [§2.2.2 on channel representations](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), [§3.2 on fidelity](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) and [§§7.1–7.2 on permutation symmetry and Haar measure](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf). Divide the book's Choi operator by input dimension to obtain a state. Against a pure target our overlap is the square of the book's state fidelity. Averaging over permutations separates spin from multiplicity. The fixed-weight retrieval theorem and the spin gradient estimates require additional arguments listed in the science and references.

## The 30 milestones

Six preliminary steps define the gate task and explain why swapping the halves transposes a gate. The remaining twenty-four build the spin description, retain all label information in the converse and construct a receiver matching the bound.

Each step lists the preceding step it builds on. The linked section identifies where the connection enters the argument.

### Background and preliminaries

| Step and prerequisite | Question | Understanding target and connection |
|---|---|---|
| M01 · start | What is a stored gate example? | A normalized Choi pair records a gate action on one half of a Bell state. [Stored examples and the scaling law](../science/result.md) |
| M02 · M01 | Which labels are missing? | Two bags lose their pairings independently, while k extra pairs retain their correct partners. [Stored examples and the scaling law](../science/result.md) |
| M03 · M02 | What is the receiver asked to do? | After the program arrives, a deterministic channel must act on one new input. [Stored examples and the scaling law](../science/result.md) |
| M04 · M03 | Why is global phase irrelevant? | A common scalar phase does not affect the implemented unitary channel. [Stored examples and the scaling law](../science/result.md) |
| M05 · M04 | How is accuracy counted? | Overlap of the normalized output Choi state with the ideal Choi vector is process fidelity. [Stored examples and the scaling law](../science/result.md) |
| M06 · M05 | How does transposition change the program? | Exchanging the two halves transposes the matrix and inverts a uniform shuffle. [Stored examples and the scaling law](../science/result.md) |

### Narrative and innovation

| Step and prerequisite | Question | Understanding target and connection |
|---|---|---|
| M07 · M06 | How does total spin organize the register? | A spin-j representation carries the rotation and a multiplicity space carries permutations. [From permutations to spin gradients](../science/spin.md) |
| M08 · M07 | What survives uniform scrambling? | The spin label and representation Choi state survive, while the multiplicity pair is randomized. [From permutations to spin gradients](../science/spin.md) |
| M09 · M08 | Why may bag spins be measured? | Different spin labels have already decohered and their probabilities are gate-independent. [From permutations to spin gradients](../science/spin.md) |
| M10 · M09 | How do spin dimensions set probabilities? | Each sector carries its dimension times multiplicity divided by the full dimension. [From permutations to spin gradients](../science/spin.md) |
| M11 · M10 | What is the typical scale of a large spin? | Stirling bounds place constant probability on spins between √n and 2√n. [From permutations to spin gradients](../science/spin.md) |
| M12 · M11 | Why keep matched spin amplitudes coherent? | The extra labels allow interference between sectors which prior spin measurements would destroy. [From permutations to spin gradients](../science/spin.md) |
| M13 · M12 | Which reduction is imported? | The optimal fixed-weight retrieval theorem identifies a covariant measurement and rotation. [From permutations to spin gradients](../science/spin.md) |
| M14 · M13 | Why does average fidelity give a worst-case result? | Covariance makes the constructed channel's score independent of the true gate. [From permutations to spin gradients](../science/spin.md) |
| M15 · M14 | Where does the square-root gradient arise? | Neighboring spin amplitudes are added before squaring in the retrieval formula. [From permutations to spin gradients](../science/spin.md) |
| M16 · M15 | Why is spin zero special? | Coupling with spin one half has only one allowed output at the bottom. [From permutations to spin gradients](../science/spin.md) |
| M17 · M16 | How do two large spins combine? | Every spin between the absolute difference and the sum occurs exactly once. [The coherent matched-register converse](../science/converse.md) |
| M18 · M17 | What does adding k matched examples do? | The magnetic weight counts convolve with a centered binomial distribution. [The coherent matched-register converse](../science/converse.md) |
| M19 · M18 | How are spin multiplicities recovered? | Taking adjacent weight differences leaves two endpoint probabilities for each original spin. [The coherent matched-register converse](../science/converse.md) |
| M20 · M19 | Why look near the largest spin? | The matched register smooths the abrupt end of the two-spin law over order √(k+1) steps. [The coherent matched-register converse](../science/converse.md) |
| M21 · M20 | How is the resulting gradient bounded below? | The two endpoint amplitudes differ on scale $`n^{-1/4}`$, so Cauchy–Schwarz charges their transition. [The coherent matched-register converse](../science/converse.md) |
| M22 · M21 | What if k is comparable to n? | A second moment estimate keeps half the mass within O(√n) steps of the origin. [The coherent matched-register converse](../science/converse.md) |
| M23 · M22 | Why deliberately lose labels? | Two small shuffled groups give a physically allowed receiver whose four spins can be analyzed directly. [A four-bag receiver](../science/receiver.md) |
| M24 · M23 | What does a four-spin multiplicity count? | It counts pairs of intermediate spins satisfying the angular-momentum triangle rule. [A four-bag receiver](../science/receiver.md) |
| M25 · M24 | Where can the multiplicity change? | Outside the low-spin region only short intervals near two endpoints contribute nonzero slopes. [A four-bag receiver](../science/receiver.md) |
| M26 · M25 | Why are second differences bounded? | Three discrete differences turn three of four interval indicators into signed endpoints. [A four-bag receiver](../science/receiver.md) |
| M27 · M26 | How does positivity constrain the slope? | A sustained steep slope would force negative counts unless enough height or a boundary intervenes. [A four-bag receiver](../science/receiver.md) |
| M28 · M27 | What are the two terms in the energy estimate? | Changes in spin dimension and multiplicity are bounded separately before normalization. [A four-bag receiver](../science/receiver.md) |
| M29 · M28 | How does averaging recover the mixed scale? | The product of expected reciprocal spin dimensions supplies one inverse square root per bag size. [A four-bag receiver](../science/receiver.md) |
| M30 · M29 | What distinguishes this regime from exact transposition? | Pre-existing shuffled examples are the only resource, so fresh coherent calls and postselection are absent. [Stored examples and the scaling law](../science/result.md) |

[Scientific reading route](../science/README.md) · [Sources](../references/README.md) · [Overview](../README.md)
