# Quantum Echo Memory Cost

**How much quantum memory must survive between two unknown quantum gates to detect that the second reverses the first?**

Consider a fresh pair of ordinary $d$-dimensional unitary calls. Under the echo hypothesis, the boxes implement $(U,U^\dagger)$; under the independent hypothesis, they implement $(U,V)$. Each marginal is Haar-random (an exact unitary 2-design also suffices), and the gate labels are hidden. Unlimited classical records and arbitrary fresh local ancillas are allowed, but every accessible coherent system surviving the gap is charged to a joint dimension $r$.

## Exact result for one pair

For integers $`d\ge2`$ and $`1\le r\le d`$, the largest possible difference in acceptance probabilities between the two hypotheses is

```math
D_r(d)=
\begin{cases}
1/4 & (d,r)=(2,1),\\
(dr-1)/[d(d+1)] & \text{otherwise}.
\end{cases}
```

Measuring a subspace label, retaining the corresponding component and testing for a return attains the second line. The only exception occurs for a qubit gate with purely classical storage. Measuring a Bell pair at each call and comparing the two labels raises the gap from $`1/6`$ to $`1/4`$.

For example, for a two-qubit gate and one qubit of memory, measuring just the first qubit between calls gives [exactly 67.5% success](learning/WORKED_EXAMPLE.md) with equal priors. Even arbitrary entangled probes and unlimited classical records cannot do better.

## Repeated trials

With independent hidden draws for every pair, the optimal hard pair budget for false-alarm and missed-detection probabilities each at most one third is

```math
N_r^*(d)=\Theta(d/r).
```

This lower bound permits quantum carry between pairs, provided every within-pair cut includes that carry in its memory charge.

For $d=2^n$ and $r=2^k$, the experiment requires order $2^{n-k}$ pairs. Prepare the all-zero state, apply the first box, measure $n-k$ qubits, retain $k$ qubits coherently, reconstruct the measured qubits, and send the resulting register through the second box. Count every return and nonreturn. The exact return probabilities are $p_1=(r+1)/(d+1)$ and $p_0=1/d$. Every pair costs two box calls.

| Access model | One-pair optimal total variation |
|---|---|
| Strictly parallel, with arbitrary joint input and readout | $2(d^2-1)/d^4$ (exact) |
| Sequential, classical record only | $`1/4`$ for qubits, $`(d-1)/[d(d+1)]`$ for $`d\ge3`$ |
| Sequential, $`2\le r\le d`$ | $`(dr-1)/[d(d+1)]`$ |
| Sequential, retained dimension at least $d^2$ | $1-1/d^2$ (exact) |

For widths from $d$ to $d^2$, the optimal one-pair gap $1-D_r(d)$ has order $1/r$.

## When only a fraction of pairs are echoes

Suppose the alternative independently supplies a true inverse pair with probability $`0\lt\lambda\le1`$ on each trial and independent gates otherwise. The receiver never sees which trials are genuine. For $`1\le r\le d`$, the minimum number of pairs for both errors at most one third is

```math
\Theta\!\left(\frac{d}{\lambda r}+
\frac{d}{\lambda^2r^2}\right).
```

Doubling memory reduces the dominant term by a factor of four when both widths stay below the crossover $`\lambda r=1`$. Above it, doubling memory halves the dominant term while $`r\le d`$. The same independent return test achieves the optimal order even against receivers carrying quantum states across trials.

The [all-width theorem](science/robustness.md) also gives the cost of driving both errors down to $`\delta`$. Let $`G`$ be the Bhattacharyya coefficient of the two return-bit distributions. For every width and $`0\lt\delta\le1/3`$ the optimal hard pair budget is

```math
\Theta\!\left(1+\frac{\ln(1/\delta)}{-\ln G}\right).
```

The [converse](science/confidence.md) tracks the information in the entire retained state. At full probe width and unit contrast, a single return already has false-alarm probability $`1/d`$ and zero misses.

## Scientific account

- [Model and resource charge](science/model.md)
- [Projection and Bell protocols and the general fourth moment](science/sequential-frontier.md)
- [Proof of optimality for arbitrary instruments](science/exact-converse.md)
- [Optimal repeated-pair sample complexity](science/sample-complexity.md)
- [Parallel benchmark and full-memory endpoint](science/parallel-and-full-memory.md)
- [Robustness and imperfect inverse correlations](science/robustness.md)
- [Circuit resources and oracle accounting](science/resources.md)
- [Related work and attribution](references/RELATED_WORK.md)

**Open questions.** Determine the optimum for intermediate widths $`d\lt r\lt d^2`$ and the exact tradeoff between the two errors for a finite number of fresh pairs.

## Sister result: fixed spectral recurrence

A separate [forward-only recurrence promise](https://github.com/GoGoKo699/Quantum-Recurrence-Query-Depth) transfers the charged-cut and block compression approach to two calls of the **same** fixed hidden unitary with balanced second versus fourth roots. At worst-case success at least $`2/3`$, for $`d=2^n\ge4`$ the least coherent memory dimension obeys

```math
d/2-5\le r_{\min}(d)\le d/2.
```

The [sister analysis](science/recurrence-sister.md) constructs the protocols, explains the transfer of the arbitrary-instrument cut argument and gives exact finite checks. An entangled-first covariant compression achieves $`23/33`$ at $`(d,r)=(4,2)`$ and $`561/830`$ at $`(8,4)`$. The exact $`(8,3)`$ boundary remains open. This is a distinct oracle law; the inverse-versus-independent theorem above and its fresh-pair complexity do not change.

## Learning and verification

- [Learning route](learning/README.md) — mathematical background, derivations and connections to John Watrous's *The Theory of Quantum Information*.
- [Thirty milestones](learning/MILESTONES.md)
- [Worked example](learning/WORKED_EXAMPLE.md)
- [Reproducing the finite checks](verification/README.md)

```bash
python -m pip install -r verification/requirements.txt
python verification/run_all.py
```

The numerical checks independently enumerate exact low-dimensional unitary designs and test the fourth-moment identities, constructive protocols, and finite-dimensional distinctions. They complement, rather than replace, the general proofs.

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

## Exact echo advantage through partial dephasing

For any random subset of stored memory qubits dephased in a fixed product basis, the best single-pair echo advantage equals the average ideal advantage of the surviving dimensions, even when the subset is hidden.

[Proof and scope](science/pinched-memory.md) · [Reproduce the calculation](verification/README.md#pinched-memory)

