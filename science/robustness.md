# Detecting rare inverse pairs

A return can signal a genuine echo or arise by chance under independent draws. Can a receiver resolve rare echoes faster by carrying a quantum state from one trial into the next?

## The diluted ensemble

Use the [sequential model](model.md) with integer dimension $`d\ge2`$ and integer gap memory $`r\ge1`$. Under the null every pair contains independent draws. Under the alternative each pair is an inverse pair with probability $`0\lt\lambda\le1`$ and an independent pair otherwise. Pair types are hidden. Draws and types are independent across trials. Between pairs arbitrary quantum processing and storage are allowed. Every accessible quantum system crossing each first-to-second gap counts jointly toward $`r`$, including anything carried from earlier pairs. Classical flags are free.

For one pair the optimal total variation is exactly $`\lambda D_r(d)`$. The alternative subtracts the same independent output and rescales the difference by $`\lambda`$ for every tester. The [one-pair optimum](exact-converse.md) therefore transfers directly at $`r\le d`$. The repeated protocol below can still use the projection test at $`d=2,r=1`$, because its smaller gap affects only constants in the trial count.

Let $`N_\delta`$ be the minimum hard pair budget for which **each** error is at most $`0\lt\delta\le1/3`$. There are two ordinary calls per pair. Define

```math
m=\min\{r,d^2\},\qquad
\alpha=\min\{1,r/d\}.
```

**Fixed error.** Uniformly in dimension, width and contrast,

```math
N_{1/3}=\Theta\!\left(
\frac{1}{\lambda\alpha}
+\frac{1}{\lambda^2\alpha m}
\right).
```

For $`r\le d`$ the terms are $`d/(\lambda r)`$ and $`d/(\lambda^2 r^2)`$. For $`r\ge d`$ they become $`1/\lambda`$ and $`1/(\lambda^2 m)`$. The crossover occurs at $`\lambda m=1`$. Below it the task is to resolve a small excess over the background. Above it the cost is set by waiting for enough genuine returns. Measuring one bit after each pair achieves both orders. Coherent adaptation across pairs cannot improve either scaling.

For example, with $`d=1024`$ and $`r=16`$, both terms are 1024 at contrast $`1/16`$. Reducing contrast to $`1/64`$ increases the first to 4096 and the second to 16384. These numbers give the scales in the bound. The theorem leaves the exact trial count open.

## A return test for any confidence

Let $`p_0`$ denote the independent return probability and $`p_1`$ the return probability on a true inverse pair.

- For $`r\le d`$, use the [cyclic rank projection](sequential-frontier.md#achieving-the-leading-coefficient). Then $`p_0=1/d`$ and $`p_1=(r+1)/(d+1)`$.
- For $`r\ge d`$, use the [restricted idler](parallel-and-full-memory.md#larger-memories-before-the-unrestricted-endpoint) of dimension $`s=\lfloor m/d\rfloor`$. This costs $`ds\le r`$ levels. Then $`p_0=1/(ds)`$ and $`p_1=1`$. The formulas agree at $`r=d`$.

The diluted return probability and the Bhattacharyya coefficient of the two binary laws are

```math
\begin{aligned}
p_\lambda&=p_0+\lambda(p_1-p_0),\\
G&=\sqrt{p_0p_\lambda}
+\sqrt{(1-p_0)(1-p_\lambda)}.
\end{aligned}
```

**Confidence theorem.** For all parameters above, with universal implicit constants and natural logarithms,

```math
\boxed{
N_\delta=\Theta\!\left(
1+\frac{\ln(1/\delta)}{-\ln G}
\right).
}
```

Here $`0\lt G\lt1`$. The denominator uses the **achievable** return probabilities, even though the return test need not maximize one-pair distinguishability. Repeating a fixed-error decision can waste information. At $`r=d`$ and $`\lambda=1`$, for instance, $`G=1/\sqrt d`$. Accepting an echo only if every trial returns gives zero misses and false-alarm probability $`d^{-N}`$ in $`N`$ trials.

### Achievability

Repeat independently. Choose the more likely hypothesis for the observed return count, breaking ties in favor of the alternative. The sum of the two errors is the sum of the smaller likelihoods over all bit strings. Bound each minimum by the geometric mean. The resulting sum factors as $`G^N`$, so

```math
N=\left\lceil\frac{\ln(1/\delta)}{-\ln G}\right\rceil
```

suffices. The decision is monotone in the count, so the same guarantee holds if $`\lambda`$ is only a known positive lower bound on a fixed contrast. Choosing equality gives the corresponding worst-case converse. The protocol uses a classical count and no quantum storage between pairs.

### Why these scales appear

Set $`x=\min\{\lambda\alpha,\lambda^2\alpha m\}`$. The formulas give $`p_0\le2\alpha/m`$ and $`\alpha/3\le p_1-p_0\le\alpha`$. The first term of the squared Hellinger distance alone gives

```math
\begin{aligned}
1-G&\ge\tfrac12(\sqrt{p_\lambda}-\sqrt{p_0})^2\\
&\ge\frac{\lambda^2\alpha}{72(2/m+\lambda)}
\ge\frac{x}{216}.
\end{aligned}
```

In the other direction the squared root differences sum to at most twice the total variation, giving $`1-G\le\lambda\alpha`$. Bounding each squared difference by the squared probability change divided by the null probability of that outcome also gives $`1-G\le\lambda^2\alpha m`$, since $`p_0\ge\alpha/m`$ and $`p_0\le1/2`$. Thus $`1-G=\Theta(x)`$. If $`G\ge1/2`$, then $`-\ln G=\Theta(x)`$. Otherwise $`x\ge1/2`$ and one needs only constant order at fixed error. This recovers the fixed-error formula because $`1/x`$ is the maximum of its two terms.

The [coherent-carry converse](confidence.md) proves the matching lower bound. It accounts for noncommuting states entering later pairs under different hypotheses, including the regime where the return test is nearly perfect.

## Calibration and retention sensitivity

The mathematical ensemble specifies a true inverse rather than an estimated approximation. The following observations allow a separate perturbation to be budgeted without changing the ideal theorem.

### Uniform inaccuracy of the supplied inverse

Suppose the correlated pair uses a second physical channel $`\widetilde{\mathcal U}^{-1}`$ satisfying, for every sampled unitary,

```math
\frac12\|\widetilde{\mathcal U}^{-1}
-\mathrm{Ad}_{U^\dagger}\|_\diamond\le\varepsilon.
```

All other operations and source draws remain ideal. Every one-pair tester, even one with a fresh reference, then changes its correlated-pair output state by trace distance at most $`\varepsilon`$: insert the diamond-norm bound at the second call, and contract through subsequent operations. Averaging over draws preserves the bound. For a diluted correlated pair, the corresponding bound is $`\lambda\varepsilon`$. Over a hard budget of $`N`$ independent pairs, replacing one physical second call at a time bounds the difference in final decision probabilities by $`N\lambda\varepsilon`$, irrespective of adaptive controls.

For the cyclic return count at $`r\le d`$ and fixed target error $`1/3`$, write $`\Delta=p_1-p_0`$. If $`\varepsilon`$ is below half the ideal return gap $`\Delta`$, the error reduces the return gap by at most half. A threshold chosen conservatively from the lower bound $`\Delta-\varepsilon`$ therefore still detects the diluted alternative in the same order of trials: the gap remains of order $`\lambda r/d`$ and the return probability remains bounded by a constant times $`(1+\lambda r)/d`$. This statement assumes the independent-pair null and each trial's hardware operation obey the supplied model; in particular the perturbation does not introduce hidden cross-pair correlations. If both hypotheses have faulty channels, one must also bound the null shift and maintain separation between their return probabilities.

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
