# Gate-model implementation and resource accounting

Here is an explicit tester and a realizable source ensemble for $`d=2^n`$, $`r=2^k`$, $`0\le k\le n`$. The block circuit attains the [one-pair optimum](exact-converse.md) except at $`n=1,k=0`$. There the [Bell test](sequential-frontier.md#a-finite-dimensional-counterexample) uses one fresh idler qubit on each side of the cut and carries just two classical bits between calls. Each Bell preparation or readout uses one Hadamard and one controlled NOT in the appropriate order. Oracle access is a physical interface carrying out the two promised actions. The tester does not receive their gate descriptions or the randomness used to prepare them.

## Circuit for one pair

Use $`n-k`$ measured qubits $`M`$ and $`k`$ retained qubits $`R`$. A vertical cut separates all allowed within-pair persistent quantum information.

```text
 first slot                    CUT       second slot
                                 |
M: |0> ----+ U +--- M_Z --- discard       |0> -- X^x ---+ W +--- M_Z
R: |0> ----+   +----------------|----------------------+   +--- M_Z
                      x ========|==============^
                      classical |  k coherent qubits cross (R)
                                 |

W = U† in H1, or independent V in H0.
Success iff all n Z bits are zero.
```

1. Initialize an $`n`$-qubit query register to zero and submit it to the first oracle.
2. Measure the first $`n-k`$ qubits in the computational basis, yielding a classical bit string $`x`$. Dispose of (or reset) those measured qubits. Keep the remaining $`k`$ qubits coherently. There are no unmeasured reference systems outside this count.
3. On the far side of the cut, prepare $`n-k`$ fresh zero qubits and use classical feedforward (an $`X`$ gate on each position where $`x`$ is one) to reconstruct the measured part as $`|x\rangle`$. Join it with $`R`$ and submit the register to the *second supplied slot*, not an independently available inverse oracle.
4. Measure all $`n`$ output qubits in the computational basis and record a single echo-return bit. No coherent quantum memory is needed between different pairs for this construction.

As a map on the original query register, Steps 2–3 are computational block dephasing: discard coherences between the orthogonal rank-$`r`$ subspaces having distinct measured labels. The Kraus operators are $`P_x=|x\rangle\langle x|\otimes I_r`$. Haar or exact unitary 2-design averaging yields

```math
p_1=\frac{r+1}{d+1},\qquad p_0=\frac1d,\qquad
p_1-p_0=\frac{dr-1}{d(d+1)}.
```

In particular, the zero-qubit memory case $`k=0`$ is measure-and-reprepare, and the full query-register memory case $`k=n`$ simply passes the first output to the second supplied unitary. This latter construction is not the same resource as retaining extra coherent references.

For arbitrary integers $`1\le r\le d`$, the abstract instrument can use cyclic rank-$`r`$ projectors $`P_x`$ over $`d`$ coordinate positions, with Kraus operators $`P_x/\sqrt r`$. The completeness relation follows because each basis vector belongs to exactly $`r`$ windows. Compress each flagged window into a register of dimension $`r`$, retain the classical label and decode after the cut. This realizes the claimed return statistic; the simple qubit gate counts below specifically concern the binary block construction.

## Resource table for the qubit realization

| Resource | Cost for one pair |
|---|---|
| Ordinary black-box queries | 2 (one first-slot and one second-slot call) |
| Peak active query width | $`n`$ qubits; no coherent reference qubits needed |
| Persistent coherent memory across the specified cut | Exactly $`k`$ qubits (dimension $`r=2^k`$) |
| Intermediate computational-basis measurements | $`n-k`$ |
| Fresh/reinitialized measured positions | $`n-k`$ after measurement, or reuse of reset wires |
| Persistent intermediate classical flags | $`n-k`$ bits, not charged to the coherent memory cap |
| Local feedforward | At most $`n-k`$ classically controlled $`X`$ gates |
| Final readout | $`n`$ computational-basis measurements and an all-zero check |
| Local tester work, excluding both black-box implementations | $`O(n)`$ elementary preparations, measurements, classical operations and one-qubit gates |
| Between-pair storage in this tester | No quantum memory; return count and trial index can be stored in $`O(\log N)`$ classical bits for $`N`$ pairs |

The $`n-k`$ classical flags and the $`k`$ coherent qubits are different resources; the latter are not classical bits. Counting only the probe register and silently keeping quantum references would change the model. Physical detector environments must be inaccessible to the tester once measured/discarded. The model permits new scratch space on either side of the cut and imposes the cap only on accessible coherent information that actually crosses it.

For fixed error, the count-threshold test uses $`N=O(d/r)=O(2^{n-k})`$ fresh independent pairs. The converse in the repository gives $`\Omega(d/r)`$ pairs under a hard pair-count bound. Thus this tester uses $`2N=\Theta(2^{n-k})`$ ordinary oracle calls and $`O(n N)`$ local work. This is an oracle-query result; the gate runtime of the physical queried channels is additional. A counter-based implementation need not store the history of all observations.

## A hidden, efficiently sampled exact-design device

An ideal Haar-random $`n`$-qubit unitary need not admit an efficient general gate circuit, so the Haar oracle alone would not establish an efficient gate-model instantiation. An explicit alternative is a **uniform hidden projective Clifford** drawn independently each pair:

- The source samples a uniformly random $`n`$-qubit Clifford $`C`$ modulo global phase. The Clifford group in this dimension is an exact unitary 2-design (see [Dankert et al.](https://arxiv.org/abs/quant-ph/0606161)). Consequently the two-call averaged process has the required Haar moments; global phases cancel at channel level.
- The source can sample a uniform integer in the correct group-size range (with rejection rather than modulo bias) and map it to a Clifford using [König and Smolin's classical algorithm](https://arxiv.org/abs/1406.2170), whose group indexing uses $`O(n^3)`$ operations. Their symplectic decomposition uses at most $`4n`$ transvections. A transvection indexed by a nonidentity Pauli word can be lifted to a Clifford by a quarter-turn about that word. Local Clifford basis changes map its supported factors to Z operators; a CNOT network collects the product onto one qubit, a single-qubit phase gate performs the turn, and the network and basis changes are then undone. This costs $`O(n)`$ one- and two-qubit Clifford gates per transvection given arbitrary pairwise connectivity. A final Pauli correction adjusts the signs. The resulting conservative source-side circuit size is $`O(n^2)`$ gates per sampled Clifford (and the same for its inverse), without a claim about optimized depth or hardware routing.
- For $`H_1`$, the device delivers that compiled $`C`$ first and its inverse second, implemented by reversing the source's gate list and inverting each gate. For $`H_0`$, the device independently samples the second Clifford and delivers it instead. Both slots individually average to the completely depolarizing channel. More generally, the independent second unitary need only be an exact 1-design to obtain that marginal.
- The gate lists, classical random draws, compilation workspace and decision of hypothesis belong to the **source**, not the tester. They must remain hidden; a source that publishes the labels or permits replaying the hidden pair is a different experiment. Source-side work per pair is polynomial in $`n`$ for the Clifford realization; the tester's two queries do not amount to free synthesis of arbitrary Haar gates.

The implementation needs neither a controlled oracle nor QRAM, postselected successes, indefinite causal order, or an independent inverse operation. No state is forcibly preserved outside the cut budget; all measurement outcomes are classical. The echo bit can be collected by ordinary initialization, measurement and classical feedforward.

## What the resource result establishes

This is a constructive experiment with a tunable tradeoff between persistent quantum memory and the number of queries to a hidden device. It establishes neither an end-to-end runtime separation for a conventional computational problem nor hardware superiority over classical systems. In particular, a known-label Clifford circuit has an efficient stabilizer simulation; the task's difficulty is the device-interface access restriction. The analysis does not price noise, readout error, geometry, quantum error correction, or storage coherence time in physical units. Any claim about realistic hardware performance would require additional assumptions and experiments.

For the literature context, see [related work](../references/RELATED_WORK.md).
