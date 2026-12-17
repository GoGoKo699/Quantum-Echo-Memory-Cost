# Parallel calls and the near-perfect coherent regime

The [model](model.md) specifies a sequential tester of two ordinary channels, with a charge on every coherent system that survives the gap. Two useful comparisons isolate the role of the temporal link. A truly parallel tester may use arbitrary joint inputs, a reference, and a joint final measurement, but cannot feed any first-call output or classical result into the second call. A sequential tester with a sufficiently large retained register can instead restore an entangled input.

All results on this page refer to one pair with integer $`d\ge2`$. For repeated independent pairs and bounded coherent storage, see the [sample-complexity theorem](sample-complexity.md).

## The strictly parallel optimum

Write $`\mathcal D(X)=\mathrm{Tr}(X)I/d`$ for the completely depolarizing channel, $`\mathcal I`$ for the identity channel, and $`\mathcal S`$ for the unitary channel that swaps the two outputs. The averaged parallel channels are

```math
\mathcal P_1=\mathbb E_U[\mathrm{Ad}_U\otimes\mathrm{Ad}_{U^\dagger}],
\qquad
\mathcal P_0=\mathcal D\otimes\mathcal D.
```

The two joint inputs must be prepared before either return is processed. The averaged channel difference, with ordinary channel uses and no coherent choice of order, is exactly

```math
\mathcal P_1-\mathcal P_0=
\frac{\mathcal S\circ
\big((\mathcal I-\mathcal D)\otimes(\mathcal I-\mathcal D)\big)}{d^2-1}.
```

**Theorem (parallel benchmark).** Its optimal total variation over all parallel testers, including arbitrary reference systems, is

```math
D_{\mathrm{par}}(d)
=\tfrac12\|\mathcal P_1-\mathcal P_0\|_\diamond
=\frac{2(d^2-1)}{d^4}.
```

This is an exact finite-dimensional result, not merely an upper bound. It applies to the single-forward/single-inverse nonadaptive setting; it does not determine the corresponding norm for multiple calls to each of the same two unitaries.

### Normalized Choi calculation

For a channel on one $`d`$-level system, use the normalized Choi operator obtained by applying the channel to the first half of

```math
|\Phi_d\rangle=d^{-1/2}\sum_j|j,j\rangle,
\qquad \Phi_d=|\Phi_d\rangle\langle\Phi_d|.
```

For the two-slot channel, label outputs $`A',B'`$ and the input-reference halves $`A,B`$. The crossed projectors are

```math
P=\Phi_{A'B}\otimes I_{B'A},
\qquad Q=\Phi_{B'A}\otimes I_{A'B}.
```

They commute because they act on disjoint register pairs. In the order indicated by the labels, the independent-pair and inverse-pair normalized Choi operators are

```math
J_0=\frac{I}{d^4},\qquad
J_1=\frac{I+d^2PQ-P-Q}{d^2(d^2-1)}.
```

To see the second formula, the Choi vector for the inverse pair has entries $`U_{ij}\overline{U_{ba}}/d`$ on basis labels $`(i,j,a,b)`$ in the order $`(A',A,B',B)`$. Its density operator involves the fourth moment

```math
\begin{aligned}
\mathbb E[U_{ij}U_{i'j'}\overline{U_{kl}}\overline{U_{k'l'}}]
={}&\frac{\delta_{ik}\delta_{i'k'}\delta_{jl}\delta_{j'l'}
+\delta_{ik'}\delta_{i'k}\delta_{jl'}\delta_{j'l}}{d^2-1}\\
&-\frac{\delta_{ik}\delta_{i'k'}\delta_{jl'}\delta_{j'l}
+\delta_{ik'}\delta_{i'k}\delta_{jl}\delta_{j'l'}}{d(d^2-1)}.
\end{aligned}
```

The two positive contractions yield $`I`$ and $`d^2PQ`$; the two crossed negative contractions yield $`P`$ and $`Q`$. Subtraction gives

```math
J_1-J_0=
\frac{PQ-(P+Q)/d^2+I/d^4}{d^2-1}.
```

Equivalently, this is the Choi operator of the stated swap-composed channel difference: after the output swap, the Choi operators of the two identities are the crossed Bell projectors, and a depolarizing factor contributes $`I/d^2`$ in place of its Bell projector.

### Attaining the diamond norm

In any integer dimension, the $`d^2`$ generalized Weyl unitaries $`W_{ab}=X^aZ^b`$ form an orthogonal operator basis. Here $`X|j\rangle=|j+1\bmod d\rangle`$ and $`Z|j\rangle=e^{2\pi i j/d}|j\rangle`$. The depolarizing channel is their uniform conjugation mixture. Consequently

```math
\mathcal I-\mathcal D
=\left(1-\frac1{d^2}\right)\mathcal I
-\frac1{d^2}\sum_{(a,b)\ne(0,0)}\mathrm{Ad}_{W_{ab}}.
```

Unitary channels have diamond norm one, so the absolute sum of these coefficients bounds the diamond norm by $`2(1-1/d^2)`$. A Bell probe attains this bound because the $`d^2`$ Weyl-transformed Bell states are orthogonal. For the tensor product of the two differences, the absolute sum of the products of their coefficients is the square of that bound, and two independent Bell probes attain it by the same orthogonality argument. The output swap is a known reversible channel and leaves the norm unchanged. Dividing by $`2(d^2-1)`$ proves the theorem.

An experiment can therefore prepare two Bell pairs, send one half of each to its assigned box, and perform the crossed Bell measurements after the two boxes return. Decide from the signs of the products of the displayed Weyl coefficients. The result counts every pair, including all Bell-test outcomes.

## Endpoint with two full retained registers

A different optimum appears when the first box can feed the second while an untouched idler survives.

**Theorem (unrestricted endpoint).** The optimal total variation for arbitrary sequential testers of one pair is

```math
D_{d^2}(d)=1-\frac1{d^2}.
```

No larger inter-call memory improves it.

For the upper bound, the eigenvalues of $`J_1`$ in the simultaneous eigenspaces of $`P,Q`$ are given below.

| Bell-projector sector | Eigenvalue of inverse-pair Choi operator |
| --- | --- |
| Both | $`1/d^2`$ |
| Exactly one | $`0`$ |
| Neither | $`1/[d^2(d^2-1)]`$ |

Thus $`J_1\preceq d^2 J_0`$. Here and below, this inequality is in the positive-semidefinite (Loewner) order. Every outcome of a sequential tester has nonnegative dependence on positive joint Choi operators: represent each queried channel by its normalized Choi operator, connect its inputs to the tester by Bell-projection teleportation, and multiply the resulting event probability by the fixed dimension factors. All remaining operations, including conditioning on earlier outcomes, are completely positive, so this event functional is positive even on an arbitrary positive joint Choi operator. Equivalently it is a positive process-tester effect. Applying it to the Choi inequality gives

```math
p_1(E)\le d^2p_0(E)
```

for every outcome event $`E`$. In general, probability domination $`p_1\le c p_0`$ implies total variation at most $`1-1/c`$: for the event favoring hypothesis 1, $`p_1(E)-p_0(E)\le (1-1/c)p_1(E)`$. This proves the upper bound.

For attainment, prepare $`|\Phi_d\rangle`$ on the probe and untouched reference, feed the first return directly into the second box, and project the final pair onto the original Bell ket. Under hypothesis 1 the return is certain; under hypothesis 0 the output and reference are both independently maximally mixed, so the same outcome has probability $`1/d^2`$. At the gap the probe and reference jointly occupy $`d^2`$ levels, as charged in the theorem.

## Larger memories before the unrestricted endpoint

For $`d\le r\le d^2`$, the sequential problem has a different meaningful scale: the remaining distance from perfect discrimination. We can bound that scale uniformly by

```math
1-\frac1{d\lfloor r/d\rfloor}
\ \le\ D_r(d)\ \le\
1-\frac1{\kappa(d,r)},\qquad
\kappa(d,r)=r+1-\frac{r-1}{d^2-1}.
```

In particular, $`1-D_r(d)=\Theta(1/r)`$ on this range. The theorem gives exact equality at $`r=d^2`$, but it does not give an exact finite-width optimum at every smaller value of $`r`$.

**Construction.** Let $`q=\lfloor r/d\rfloor`$. Prepare a maximally entangled state of Schmidt rank $`q`$ between a selected $`q`$-dimensional probe subspace and an idler. Retain the first $`d`$-dimensional output and the $`q`$-dimensional idler, which cost $`dq\le r`$ levels, and feed the output directly into the second box. Test the original entangled state at the end. Its success probabilities are respectively 1 and $`1/(dq)`$ under the two hypotheses.

**Converse.** The following likelihood-ratio lemma also supplies a useful bound for a [diluted inverse ensemble](robustness.md).

Use the branch notation of the [sequential converse](sequential-frontier.md): $`v_{ij}`$ are the retained vectors after a refined first-instrument Kraus outcome, and an isometry $`W`$ maps the memory to the second-box input and side reference. Let $`S_i=(\langle i|\otimes I)W`$, $`H=\sum_{ij}|v_{ij}\rangle\langle v_{ij}|`$, and $`T=\sum_i S_i H S_i^\dagger`$. The branch's two output operators obey

```math
\rho_0=I\otimes T/d^2,\qquad
\rho_1-\rho_0=\frac{\rho_0+|E\rangle\langle E|-(A+B)/d}{d^2-1},
\qquad
|E\rangle=\sum_j |j\rangle\otimes\sum_i S_i v_{ij}.
```

Here $`A=\sum_{i,b}|a_{ib}\rangle\langle a_{ib}|`$ with $`a_{ib}=\sum_j|j\rangle\otimes S_b v_{ij}`$, and $`B=I\otimes\mathrm{Tr}_{\mathrm{out}}|E\rangle\langle E|`$. These are the two negative positive-semidefinite terms of the Haar expansion.

On the supports of $`H,T`$, use inverse square roots (zero on their kernels). Set $`t_{ij}=H^{-1/2}v_{ij}`$ and $`D_i=T^{-1/2}S_iH^{1/2}`$. The row operator with blocks $`D_i`$ is a contraction, since

```math
\sum_i D_iD_i^\dagger=\Pi_{\mathrm{supp}(T)}.
```

Also $`\sum_{ij}\|t_{ij}\|^2=\mathrm{rank}(H)\le r`$. It follows that

```math
\|(I\otimes T^{-1/2})E\|^2
=\sum_j\left\|\sum_i D_i t_{ij}\right\|^2
\le r,\qquad
|E\rangle\langle E|\preceq r I\otimes T.
```

The relation $`E=\sum_i a_{ii}`$ implies $`A\succeq |E\rangle\langle E|/d`$ by Cauchy--Schwarz. The inequality $`|E\rangle\langle E|\preceq d I\otimes\mathrm{Tr}_{\mathrm{out}}|E\rangle\langle E|`$ follows from its Schmidt decomposition, because its output dimension is $`d`$. It gives the same lower bound for $`B`$. Inserting both inequalities into the Haar expansion yields

```math
\rho_1\preceq
\left(1+\frac{1+(d^2-2)r}{d^2-1}\right)\rho_0
=\kappa(d,r)\rho_0.
```

This holds on every refined branch, including zero-probability branches, and survives averaging mixed inputs, forgetting flags and applying arbitrary final instruments. Thus every classical event satisfies the analogous domination bound and the total variation is at most $`1-1/\kappa(d,r)`$. The same lemma is applicable to $`1\le r\le d`$; in that range the [sequential frontier](sequential-frontier.md) gives the stronger useful small-signal order. For $`r>d^2`$, use the unrestricted Choi bound instead.

## What the comparison means

For strictly parallel calls the optimal signal is of order $`d^{-2}`$. Classical feed-forward through the temporal gap already permits order $`d^{-1}`$, and progressively larger coherent storage gives order $`r/d`$ for $`1\le r\le d`$. Above that range, retained idler entanglement reduces the remaining one-pair discrimination error to order $`1/r`$.

The exact parallel benchmark is for one use of each box. It is neither a restriction of the sequential tester nor a new bound for arbitrary nonadaptive query counts. All these conclusions concern the supplied hidden random inverse-pair ensemble, not generic time reversal or an unknown fixed repeated unitary.
