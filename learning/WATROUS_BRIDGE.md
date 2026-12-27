# Textbook-to-proof bridge: Watrous (2018)

**Anchor:** John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. [Author's official book page and chapter PDFs](https://cs.uwaterloo.ca/~watrous/TQI/); [publisher table of contents](https://assets.cambridge.org/97811071/80567/toc/9781107180567_toc.pdf). The page numbers below are printed book/manuscript page numbers, not PDF viewer indices. The author's page describes personal-use manuscript downloads; this repository links rather than reproduces the chapters.

## Reading map

Read selectively: the project's science requires the following standard results, not the whole textbook.

| Watrous section (start page) | What to take from it | Where it enters the project |
| --- | --- | --- |
| [Ch. 1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) §§1.1.2 (8), 1.1.3 (24) | Linear operators, positive semidefiniteness, spectral/SVD decompositions, operator and trace norms | Model; trace-positive-part argument in the sequential upper bound |
| Ch. 1 §1.2.2 (47) | Probability, expectations, random variables | Averaging over hidden draws; empirical trials and error probabilities |
| [Ch. 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) §§2.1.2 (61), 2.1.3 (67) | Density operators, joint states, reductions, purification | Account for an arbitrary input and arbitrary reference; do not discard a retained reference from the memory budget |
| Ch. 2 §§2.2.1 (72), 2.2.2 (77), 2.2.3 (91) | Channels, completely positive trace-preserving maps, Kraus operators, isometric representations, example maps | Interpret ordinary black-box channels, refine the gap operation by Kraus flags, represent subsequent controls isometrically |
| Ch. 2 §§2.3.1 (100), 2.3.2 (105) | POVMs and operational measurement probabilities | A classical transcript, the cyclic rank-reduction instrument, and the return test |
| [Ch. 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) §3.1.1 (125) | Binary state discrimination and the trace-norm characterization of the optimal measurement | Interpret averaged output trace distance as achievable total variation and equal-prior success |
| Ch. 3 §§3.3.1 (164), 3.3.2 (166), 3.3.3 (175), 3.3.4 (185) | Channel discrimination, completely bounded trace norm, distances, alternative norm characterizations | Why arbitrary reference systems are included in unrestricted discrimination; relation to the parallel experiment |
| [Ch. 4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.4.pdf) §§4.1.1 (202), 4.1.2 (212) | Mixed-unitary and Weyl-covariant channels | Independent 1-design marginal as the completely depolarizing channel; background for covariant-channel reasoning |
| [Ch. 7](https://cs.uwaterloo.ca/~watrous/TQI/TQI.7.pdf) §§7.1.1 (391), 7.1.2 (400) | Symmetric projections and permutation invariance | Two-copy swap and symmetric-subspace structure used by the lower-bound moment identity |
| Ch. 7 §§7.2.1 (408), 7.2.2 (420) | Uniform spherical and Haar measures; averaging applications | Understand why moment formulas depend only on symmetry and normalization |

In particular, Watrous's Proposition 7.1 (p. 392) describes the symmetric projection as a permutation average. At two tensor copies this gives the identity-plus-swap projector divided by two. His Definition 3.43 and equation (3.256) (p. 171) identify the completely bounded trace norm used in channel discrimination. The project's proofs use these standard ideas in a specific constrained experiment.

## Translate notation once

- A state is a positive semidefinite, trace-one operator; a pure state with vector $`|\psi\rangle`$ is $`|\psi\rangle\langle\psi|`$. Watrous often writes the adjoint with a star; here it is $`\dagger`$.
- A unitary channel is $`\mathcal U(X)=UXU^\dagger`$. Distinguish the operator $`U`$ from the channel $`\mathcal U`$, and the channel's inverse from an assumed ability to request an inverse oracle.
- The trace-distance convention here is $`D(\rho,\sigma)=\tfrac12\|\rho-\sigma\|_1`$; equal-prior optimal success is $`\tfrac12(1+D)`$. A state discrimination result is not automatically a sample-complexity result for simultaneous control of the two errors.
- Watrous's completely bounded trace norm (often called the diamond norm) optimizes over auxiliary systems. When using the unnormalized Choi operator $`J(\Phi)`$ for a channel with input dimension $`d`$, the normalized maximally entangled input gives $`J(\Phi)/d`$. Do not replace a diamond-norm optimization by evaluation on one input without a proof of optimality.
- The memory parameter $`r`$ is the **dimension** of all accessible coherent systems jointly crossing the inner gap, not a number of qubits. For $`r=2^k`$, the coherent cost is $`k`$ qubits. A classical flag is not a coherent system.

## Five essential transitions

### 1. A completely depolarizing marginal

A 1-design satisfies the first moment identity

```math
\mathbb E_U[UXU^\dagger]=\frac{\mathrm{Tr}X}{d}I_d.
```

Applying it to one part of a joint state replaces that part with $`I_d/d`$, tensor the unchanged reduced state on its reference. The model's hypotheses therefore have identical single-call marginal laws; the hidden **relation** between their two calls must supply the signal.

### 2. A symmetric two-copy moment

For a Haar random pure state $`|\psi\rangle`$, unitary invariance and support on the symmetric subspace give

```math
\mathbb E_\psi[(|\psi\rangle\langle\psi|)^{\otimes2}]
=\frac{I+F}{d(d+1)},
```

where $`F`$ swaps the two copies. The coefficient follows from trace one and the symmetric-subspace dimension $`d(d+1)/2`$. Applying $`P\otimes P`$ and taking the trace supplies the return probability in the constructive tester. See the [worked example](WORKED_EXAMPLE.md).

### 3. A refined quantum instrument

The general instrument can be described by Kraus maps $`K_x`$ after making hidden Kraus labels into explicit classical flags (a permissible strengthening for an upper bound). Their completeness relation is $`\sum_{x}K_{x}^\dagger K_x=I`$. Conditioned on a flag, all surviving coherent data factor through a space of dimension at most $`r`$. An isometry can represent later known controls, with fresh ancillary systems. That representation preserves the cut constraint; it does not give permission to carry an extra pre-cut purification around the budget.

### 4. Trace distance and repeated experiments

Trace distance contracts under a common channel. The binary state discrimination theorem translates an optimized output trace distance into a one-pair decision advantage; a hybrid over independent pairs bounds the total output distance under a hard pair budget. The constructive tester, by contrast, creates a classical Bernoulli record each pair. Its variance and mean gap determine a repeated decision test. The two arguments meet at the sample-complexity scale without assuming that the single-pair tester is the unique optimum.

### 5. From return probabilities to confidence

Watrous Section 3.2, equation (3.150) and Theorem 3.24 explain the Bhattacharyya coefficient for classical outcomes and its relation to ordinary quantum fidelity. For a certain echo at width four in dimension four, the return probabilities are one and one quarter. Their coefficient is one half. Two independent trials square it to one quarter. Accepting only two returns has zero misses and false-alarm probability one sixteenth.

For the [coherent-carry proof](../science/confidence.md), reverse the direction of the question. Which two classical weight distributions can prepare the two output states from a common list of pure states? Sections 1.1 and 2.1 supply the spectral decomposition and mixture language. [Matsumoto's reverse test](../references/RELATED_WORK.md#reverse-tests-and-adaptive-discrimination) supplies the construction. The auxiliary labels exist only in the proof. Ordinary quantum fidelity and this reverse-test affinity need not agree on noncommuting states.

## Why the negative terms matter

Start with Watrous ``1.1.3 and 3.1.1. Use trace-norm duality to test a matrix against an arbitrary contraction, then use a binary effect to test a difference of states. In the [exact proof](../science/exact-converse.md), the first step bounds the sum of Schmidt coefficients of the return vector. The second keeps the negative terms in the output difference. In the limit where the top Schmidt coefficient reaches one, the rank bound forces all branch weight onto its product direction. Dropping the negative contribution there would miss the exact optimum.

As a check, calculate both strategies for a qubit with no quantum carry. The projection returns with probabilities two thirds and one half. Bell labels match with probabilities one half and one quarter. A larger probability of return under the alternative alone can therefore be misleading.

## What is new work here?

The book supplies the background on states, channels, measurements and Haar averages. It does **not** supply the project's precise inverse-versus-independent oracle-pair model, a proof of the cut-constrained upper bound by expanding the fourth unitary moment of a general instrument, its cyclic compression construction, or the stated matching pair-complexity result under charged adaptive interpair carry. Read the project's [model](../science/model.md), [sequential frontier](../science/sequential-frontier.md), and [sample complexity](../science/sample-complexity.md) for the precise derived claims. [Parallel and full-memory benchmarks](../science/parallel-and-full-memory.md) and [robustness](../science/robustness.md) contain further project-specific analyses, with their own scopes and unresolved cases.

## Transfer to a distinct two-forward-call promise

For the [recurrence sister analysis](../science/recurrence-sister.md), use the same state, channel, instrument and discrimination toolkit (Watrous sections 1.1, 2.1–2.3, 3.1 and 3.3, and 7.1–7.2 for the permutation-invariance background). Refining the final measurement to rank-one effects turns each branch into an amplitude with an intermediate Schmidt rank limited by the retained dimension; the conjugacy-class moment then yields a likelihood bound. This is an application of the toolkit, not a theorem in the textbook nor a claim that the inverse-pair moment remains valid for a different oracle promise.
