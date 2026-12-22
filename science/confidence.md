# Why carrying a quantum state cannot improve the trial order

[Experiment and return test](robustness.md) · [Fourth moment](sequential-frontier.md) · [Likelihood bound](parallel-and-full-memory.md#larger-memories-before-the-unrestricted-endpoint)

The two hypotheses can give the receiver different quantum states at the start of a later pair, even after conditioning on the same classical history. A classical chain rule on that history alone misses this difference. Instead we represent the two states as mixtures of a common family of states with different weights.

## 1. A classical representation of one step

Start a pair with the **same** state and the same previous record in both experiments. Take the complete output of the [refined tester](sequential-frontier.md#converse-arbitrary-causal-instruments), including all flags, just after the second call. Subsequent processing can be included in the next step or the final decision. Let $`\sigma`$ be its independent state, $`\rho`$ its true inverse state and $`\tau=(1-\lambda)\sigma+\lambda\rho`$ its diluted state.

Write $`m=\min\{r,d^2\}`$. The likelihood lemma gives $`\rho\preceq(m+1)\sigma`$, using the unrestricted Choi bound beyond $`d^2`$. Work on the support of $`\sigma`$ with

```math
K=\sigma^{-1/2}\tau\sigma^{-1/2},\qquad
F=\mathrm{Tr}(\sigma\sqrt K).
```

Diagonalize $`K`$ within each flag, with eigenvectors $`|j\rangle`$ and eigenvalues $`k_j`$. Set

```math
q_j=\langle j|\sigma|j\rangle,\quad
p_j=k_j q_j,\quad
|v_j\rangle=\frac{\sqrt\sigma|j\rangle}{\sqrt{q_j}}.
```

Mixing $`|v_j\rangle`$ with weights $`q_j`$ gives $`\sigma`$, and with weights $`p_j`$ gives $`\tau`$. Each distribution sums to one. Their classical affinity is $`\sum_j\sqrt{p_{j}q_{j}}=F`$. This is [Matsumoto's reverse test](../references/RELATED_WORK.md#reverse-tests-and-adaptive-discrimination). The receiver never measures or receives the auxiliary label.

For a continuous flag, use branch densities relative to the instrument's scalar trace measure, take the spectral decomposition on each support, and integrate the sums. Finite-dimensional spectral bases can be chosen measurably by ordering eigenvalues and applying Gram–Schmidt to projections of the coordinate basis in each eigenspace. Apply operator inequalities branchwise. All total traces below sum or integrate over flags.

## 2. The two parts of the Haar moment

Use the notation $`E,A,B,T`$ of the [likelihood lemma](parallel-and-full-memory.md#larger-memories-before-the-unrestricted-endpoint). Suppress direct sums over flags. The fourth moment gives $`\rho-\sigma=P-L`$, where

```math
P=\frac{\sigma+|E\rangle\langle E|}{d^2-1},
\qquad L=\frac{A+B}{d(d^2-1)}.
```

Both parts are positive. They need not commute. From the [coherent contraction bound](sequential-frontier.md#the-charge-across-the-gap) and equality of total traces,

```math
\mathrm{Tr}P=\mathrm{Tr}L\le u,
\qquad u=\frac{1+rd}{d^2-1}.
```

Crucially the **subtracted** part is bounded by a constant times the null state regardless of memory. On each branch $`\sigma=I\otimes T/d^2`$ with $`T=\mathrm{Tr}_{\mathrm{out}} A`$. Any positive operator $`A`$ on a $`d`$-level output and side register satisfies $`A\preceq d I\otimes T`$. For a rank-one term this is Cauchy–Schwarz on its at most $`d`$ Schmidt components, and summing proves the general case. Also $`|E\rangle\langle E|\preceq d A`$ by Cauchy–Schwarz on the diagonal sum defining $`E`$. Taking the output trace yields $`B\preceq d I\otimes T`$. The likelihood lemma separately gives $`|E\rangle\langle E|\preceq r d^2\sigma`$.

Use primes for conjugation by $`\sigma^{-1/2}`$. The bounds become

```math
\begin{aligned}
0\preceq L'&\preceq\frac{2d^2}{d^2-1}I\preceq3I,\\
0\preceq P'&\preceq\frac{1+rd^2}{d^2-1}I\preceq2rI.
\end{aligned}
```

A trace-distance estimate alone would discard this control of the two parts relative to the background.

## 3. Small changes in the output law

Write $`Y=K-I=\lambda(P'-L')`$, $`\alpha=\min\{1,r/d\}`$ and $`x=\min\{\lambda\alpha,\lambda^2\alpha m\}`$. We prove

```math
1-F\le24x.
```

First let $`r\le d`$, so $`u\le2\alpha`$. Since $`\mathrm{Tr}(\sigma K)=1`$, scalar functional calculus gives

```math
\begin{aligned}
2(1-F)&=\mathrm{Tr}\bigl(\sigma(\sqrt K-I)^2\bigr)\\
&\le\mathrm{Tr}(\sigma Y^2)\\
&\le2\lambda^2(2r+3)u.
\end{aligned}
```

The last step uses $`(P'-L')^2\preceq2(P'^2+L'^2)`$ and the operator bounds of Section 2. This gives $`1-F\le10\lambda^2\alpha r`$.

For a bound linear in contrast use the scalar inequality

```math
(\sqrt{1+y}-1)^2\le\frac{6y^2}{6+y}
\quad(y\ge-1),
```

obtained by rationalizing the square root. Put $`H=6I+Y`$. Then $`H`$ dominates both $`\lambda P'`$ and $`\lambda L'`$ because $`L'\preceq3I`$. For either choice $`Z`$ of these two operators, $`ZH^{-1}Z\preceq Z`$ by squaring the positive contraction $`H^{-1/2}ZH^{-1/2}`$. Expanding the positive square of the sum with metric $`H^{-1}`$ gives

```math
YH^{-1}Y\preceq2\lambda(P'+L').
```

Taking the trace against $`\sigma`$ after the scalar inequality gives $`1-F\le12\lambda u\le24\lambda\alpha`$.

For $`r\ge d`$, $`K\succeq(1-\lambda)I`$ gives $`1-F\le\lambda`$. Put $`R=\sigma^{-1/2}\rho\sigma^{-1/2}`$. As $`R^2\preceq(m+1)R`$ and $`\mathrm{Tr}(\sigma R)=1`$, we have $`\mathrm{Tr}(\sigma Y^2)\le\lambda^2m`$. This proves the claim at all widths.

## 4. Nearly perfect echoes

To compare error exponents we also need control when $`F`$ is close to zero. The spectral bounds $`(1-\lambda)I\preceq K\preceq(m+1)I`$ imply

```math
F\ge\sqrt{1-\lambda},
\qquad F\ge1/\sqrt{m+1}.
```

For the second bound use $`\sqrt K\succeq K/\sqrt{m+1}`$. We also need to account for any deficit in the available width. For $`r\le d`$ let $`D=I-\lambda L'`$. Then $`D\preceq K`$ and $`\|D\|_\infty\le2`$. Take the spectral projection $`\Pi`$ of $`K`$ onto eigenvalues at most one. We have

```math
\mathrm{Tr}(\sigma(I-\Pi))\le F,\qquad
\mathrm{Tr}(\sigma\Pi D\Pi)\le F,
```

since $`\Pi K\Pi\preceq\sqrt K`$. The two remaining terms $`(I-\Pi)D`$ and $`\Pi D(I-\Pi)`$ each have trace against $`\sigma`$ of absolute value at most $`2\sqrt F`$ by Cauchy–Schwarz in the inner product $`\mathrm{Tr}(\sigma X^\dagger Z)`$. Therefore

```math
1-\lambda u\le\mathrm{Tr}(\sigma D)
\le F+4\sqrt F.
```

Since $`u-\alpha\le2/(d^2-1)\le2\sqrt F`$ here, $`1-\alpha\le7\sqrt F`$. The last claim holds trivially above this width as well.

Now use $`p_0\le2/m`$ and $`p_1\ge\alpha`$ for the [return test](robustness.md). Its affinity satisfies

```math
\begin{aligned}
G&\le\sqrt{2/m}+\sqrt{1-\lambda}+\sqrt{1-\alpha}\\
&\le6F^{1/4}.
\end{aligned}
```

Consequently there is a universal constant $`C`$ with $`F\ge G^C`$. Indeed, for $`G\le1/2`$, use $`-\ln F\le4\ln(6/G)`$. For $`G\ge1/2`$, $`F\ge12^{-4}`$, so $`-\ln F\le12^4(1-F)`$. Combine Section 3 with $`x\le216(1-G)`$ from the return test and $`1-G\le-\ln G`$.

## 5. From one pair to a coherent experiment

Expand the first pair's output using Section 1. At each node in the resulting tree the two hypotheses assign different path weights to the **same** state with the same physical record. Apply the receiver's prescribed continuation to this state and use the next fresh pair. The two outputs again admit the common-state expansion. The receiver may use every available system, subject to the next gap charge. No external reference bypasses that charge.

At a node of path probabilities $`p,q`$, the sum of the children's geometric mean weights is at least $`\sqrt{pq}\,G^C`$. Iterating gives path affinity at least $`G^{CN}`$ after $`N`$ pairs. This is the [unstabilized geometric chain rule](../references/RELATED_WORK.md#reverse-tests-and-adaptive-discrimination) in explicit form. A terminal decision is a common stochastic map from the paths, which can only increase the affinity by Cauchy–Schwarz. Early stops may be padded with ignored trials.

For both errors at most $`\delta`$, the decision probabilities of accepting the alternative are at most $`\delta`$ under the null and at least $`1-\delta`$ under the alternative. The affinity is largest at these closest endpoints, as seen by writing each probability as a squared sine of an angle in the first quadrant. Thus

```math
G^{CN}\le2\sqrt{\delta(1-\delta)}.
```

The negative logarithm of the right side is bounded below by a positive constant times $`\ln(1/\delta)`$ on $`0\lt\delta\le1/3`$. The ratio is continuous and positive there and tends to $`1/2`$ at zero. At least one pair is necessary. Together with [achievability](robustness.md#achievability), this proves the uniform order. The proof leaves the optimal constants and the exact one-pair receiver open.
