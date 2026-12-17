# Rare inverse events and implementation sensitivity

The main [sequential frontier](sequential-frontier.md) concerns a fresh hidden inverse pair on every trial under the alternative. An experiment may instead contain a small, unknown-to-the-observer fraction of inverse events. This distinction matters: estimating a vanishing contrast can cost more than detecting a fixed nonzero contrast. The diluted experiment below fixes a known lower contrast parameter and makes every attempted pair count. A separate sensitivity analysis states what simple physical perturbations do to the constructive test.

## The diluted ensemble

Fix $`0<\lambda\le1`$. Under hypothesis 0, each fresh pair consists of independent draws $`(U,V)`$. Under hypothesis $`\lambda`$, independently on each pair, the source draws an inverse pair $`(U,U^\dagger)`$ with probability $`\lambda`$ and an independent pair otherwise. The source never announces which event occurred. The known input law is unchanged on either individual call. As before, an exact unitary 2-design may replace Haar draws. No extra source calls or retries are supplied.

For this section impose **classical-only retention between different pairs**: at the end of each pair, the tester has only its classical records, not a retained quantum state from previous pairs. Inside a pair it can use the arbitrary instruments and fresh ancillas of the [model](model.md), subject to the same coherent-width charge $`r`$ at the inner cut. Its choice of the next pair's full tester may depend on the whole classical history. This interpair restriction is needed for the two-sided result below.

For integer $`d\ge2`$ and $`1\le r\le d`$, the minimum hard budget of pairs giving both error probabilities at most $`1/3`$ is

```math
N_\lambda(d,r)
=\Theta\!\left(\frac{d}{\lambda r}
+\frac{d}{\lambda^2r^2}\right).
```

The constants are uniform in all three parameters. It describes a crossover at $`\lambda r`$ of order one: rare returns are dominant when the inverse contribution is larger than the independent return background; the small-contrast contribution instead requires detecting a small shift on top of the background.

### Universal per-pair information bounds

Fix any classical history available at the start of a pair and choose the tester prescribed at that history. Let $`p_0,p_1`$ be its complete record distributions for independent and exact inverse draws. The diluted distribution is

```math
p_\lambda=(1-\lambda)p_0+\lambda p_1.
```

The [sequential opposite-hypothesis trace-distance bound](sequential-frontier.md) holds for every final readout of this tester and implies

```math
\mathrm{TV}(p_1,p_0)\le u(d,r),\qquad
u(d,r)=\min\{1,(dr+1)/(d^2-1)\}.
```

The [likelihood-ratio lemma](parallel-and-full-memory.md#larger-memories-before-the-unrestricted-endpoint) gives domination $`p_1\le\kappa(d,r)p_0`$ as measures, with $`\kappa\le r+1`$. Thus $`p_1`$ is absolutely continuous with respect to $`p_0`$. Write $`z=dp_1/dp_0`$. For the positive and negative parts of $`z-1`$, their $`p_0`$ integrals are both $`\mathrm{TV}(p_1,p_0)`$. Since $`0\le z\le\kappa`$ almost surely, the chi-square divergence obeys

```math
\begin{aligned}
\chi^2(p_1\Vert p_0)&=\int (z-1)^2\,dp_0\\
&\le (\kappa-1)\int(z-1)_+\,dp_0
+\int(1-z)_+\,dp_0\\
&=\kappa\,\mathrm{TV}(p_1,p_0)\le\kappa u.
\end{aligned}
```

Dilution multiplies the centered likelihood ratio by $`\lambda`$. Consequently

```math
\mathrm{TV}(p_\lambda,p_0)\le\lambda u,\qquad
D_{\mathrm{KL}}(p_\lambda\Vert p_0)
\le\log(1+\chi^2(p_\lambda\Vert p_0))
\le\lambda^2\kappa u.
```

The logarithm here is natural. The first inequality for relative entropy follows by Jensen's inequality applied to the logarithm of the likelihood ratio under $`p_\lambda`$. For $`1\le r\le d`$, one has $`u\le 2r/d`$ and $`\kappa\le2r`$, so this bounds relative entropy by $`4\lambda^2 r^2/d`$. Crucially, these are bounds uniform over the tester selected at a given history; no assumption of independent measurement outcomes from an adaptive tester is required.

### Repeated testing converse

Let $`P_\lambda^{(N)},P_0^{(N)}`$ be complete classical history distributions under an adaptive protocol of hard budget $`N`$. The total-variation hybrid replacing pairs one at a time, and the relative-entropy chain rule along the classical histories, imply

```math
\begin{aligned}
\mathrm{TV}(P_\lambda^{(N)},P_0^{(N)})&\le 2N\lambda r/d,\\
D_{\mathrm{KL}}(P_\lambda^{(N)}\Vert P_0^{(N)})
&\le 4N\lambda^2 r^2/d.
\end{aligned}
```

The chain rule holds because at the same classical history the corresponding conditional experiment is identical except for the hidden source law. A prior-dependent quantum state from preceding pairs would not meet this condition; this is why that proof does not cover arbitrary quantum interpair carry.

The two individual error requirements imply a total variation of at least $`1/3`$. Pinsker's inequality therefore also requires a relative entropy of at least $`2/9`$. We obtain both bounds

```math
N\ge \frac{d}{6\lambda r},\qquad
N\ge \frac{d}{18\lambda^2r^2}.
```

A protocol stopping early can be padded with unused pairs and its stored decision kept unchanged, so the lower bound applies to a hard cap as stated.

Even **without** the classical interpair restriction, the trace-distance hybrid can still change one pair at a time, provided every changed pair charges all quantum systems that survive its inner gap. Its prefix is common when that hybrid step is compared, and the common suffix contracts trace distance. This proves the lower bound of order $`d/(\lambda r)`$, but the additional quadratic term in the general quantum-interpair case is not established here.

### Constructive protocol and matching order

Use the rank-$`r`$ echo construction independently on each pair, retain all of its trial scores, and count returns to the initial probe state. For powers of two this is just a partial computational-basis measurement after the first box and a return measurement after the second. Under hypothesis 0 the return probability is $`p_0=1/d`$. Under hypothesis $`\lambda`$ it is

```math
p_\lambda=\frac1d+\lambda\Delta,\qquad
\Delta=\frac{dr-1}{d(d+1)}.
```

In the stated range, $`r/(3d)\le\Delta\le r/d`$. Decide from whether the average return frequency exceeds the midpoint of its two known means. The variance of a single return bit is at most $`p_\lambda\le (1+\lambda r)/d`$ under either hypothesis. Chebyshev's inequality gives each error at most

```math
\frac{36d(1+\lambda r)}{N\lambda^2r^2}.
```

The hard cap

```math
N=\left\lceil108\!\left(\frac{d}{\lambda r}+
\frac{d}{\lambda^2r^2}\right)\right\rceil
```

is therefore sufficient. This proof requires no postselection. The maximum number of physical calls is $`2N`$ including nonreturns. The same test works if the alternative is an unknown *fixed* dilution probability at least the stated positive lower bound $`\lambda`$: the return-count distributions are monotonically increasing in the true probability. The converse still applies by choosing equality.

At $`\lambda=1`$ the quadratic term is never larger than the linear term in order, consistently with the [main pair-complexity result](sample-complexity.md).

The same mechanism has a simple extension to larger memory. For $`d\le r\le d^2`$, the [restricted-idler construction](parallel-and-full-memory.md#larger-memories-before-the-unrestricted-endpoint) has independent return probability $`1/(d\lfloor r/d\rfloor)`$, of order $`1/r`$, and unit return probability under a true inverse pair. The respective upper bounds $`u\le1`$ and $`\kappa\le r+1`$ in the same converse, and a midpoint test of the same type, yield the classical-interpair order $`\Theta(1/\lambda+1/(\lambda^2r))`$. At still larger width substitute $`d^2`$ for $`r`$, because the unrestricted Choi domination coefficient is $`d^2`$, achieved by the full Bell echo. These are repeated diluted tests, not finite-width exact one-pair optimizers.

## Calibration and retention sensitivity

The mathematical ensemble specifies a true inverse rather than an estimated approximation. The following observations allow a separate perturbation to be budgeted without changing the ideal theorem.

### Uniform inaccuracy of the supplied inverse

Suppose the correlated pair uses a second physical channel $`\widetilde{\mathcal U}^{-1}`$ satisfying, for every sampled unitary,

```math
\frac12\|\widetilde{\mathcal U}^{-1}
-\mathrm{Ad}_{U^\dagger}\|_\diamond\le\varepsilon.
```

All other operations and source draws remain ideal. Every one-pair tester, even one with a fresh reference, then changes its correlated-pair output state by trace distance at most $`\varepsilon`$: insert the diamond-norm bound at the second call, and contract through subsequent operations. Averaging over draws preserves the bound. For a diluted correlated pair, the corresponding bound is $`\lambda\varepsilon`$. Over a hard budget of $`N`$ independent pairs, replacing one physical second call at a time bounds the difference in final decision probabilities by $`N\lambda\varepsilon`$, irrespective of adaptive controls.

For the explicit independent-trial echo count, a more targeted argument uses its return probability. If $`\varepsilon`$ is below half the ideal return gap $`\Delta`$, the error reduces the return gap by at most half. A threshold chosen conservatively from the lower bound $`\Delta-\varepsilon`$ therefore still detects the diluted alternative in the same order of trials: the gap remains of order $`\lambda r/d`$ and the return probability remains bounded by a constant times $`(1+\lambda r)/d`$. This statement assumes the independent-pair null and each trial's hardware operation obey the supplied model; in particular the perturbation does not introduce hidden cross-pair correlations. If both hypotheses have faulty channels, one must also bound the null shift and maintain separation between their return probabilities.

A fixed diamond error does not in general preserve the small-width scaling uniformly as the dimension grows. These are quantified sensitivity bounds, not a fault-tolerance result.

### Replacement of the retained state

A simple exactly evaluable memory-noise model is an independent depolarizing replacement of the retained $`r`$-level memory, with a noiseless classical record. Replace the compressed state by its maximally mixed state with probability $`1-s`$, where $`0\le s\le1`$, without announcing a flag. Otherwise preserve it. Consider the cyclic rank-$`r`$ projection instrument of the main construction. Conditional on first output $`|\psi\rangle`$, let $`q_x=\langle\psi|P_x|\psi\rangle`$. Branch $`x`$ occurs with probability $`q_x/r`$. Its conditional inverse-echo return is $`q_x`$ for ideal retention, and $`q_x/r`$ for replacement followed by decompression to $`P_x/r`$. Haar-averaging gives

```math
p_1(s)=\frac{r+1}{d+1}\left(s+\frac{1-s}{r}\right),
\qquad p_0(s)=\frac1d .
```

Thus this particular compression-and-return test loses signal in an exactly known way. For a fixed positive $`s`$ and sufficiently large $`r`$ its return gap retains order $`r/d`$; for $`s=0,r=d`$ it has no signal. A deliberately classical rank-one projection is always available instead and does not depend on quantum survival. The formula is an achieved performance, not an optimized memory-noise frontier. A noise flag, adaptive encoding, other noise processes and error correction can change the optimum.

## Limits of the result

The original task assumes fresh independent hidden unitary draws, a common known pair distribution, ordinary channel access, ideal known tester operations, and a specified cut. The dilute extension changes only the pair law; it does not model an unknown fixed unitary, generic non-Markovian dynamics, or learning an arbitrary inverse channel from a single sample. The likelihood converse uses the exact second moment of the unitary ensemble. Approximate designs require a quantitative moment or tester-output error bound; a nominal description as random does not by itself supply one. Likewise, the explicit retention-noise benchmark does not imply universality across arbitrary noisy hardware.
