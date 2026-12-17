# Independent pairs and sample complexity

[Model](model.md) · [Sequential frontier](sequential-frontier.md) · [Robustness](robustness.md)

The [one-pair theorem](sequential-frontier.md) gives a total-variation width law. It is not sufficient simply to square its inverse: the attaining measurement has a small return probability under the null, so the variance is correspondingly small. Here we show that the optimal number of pairs is

```math
N_r^*(d)=\Theta(d/r),\qquad d\ge2,\quad 1\le r\le d.
```

The implied constants are universal. The statement uses a hard pair budget, each of the two decision errors at most $`1/3`$, and independent new hidden gates in every pair. The lower bound allows arbitrary classical and quantum adaptation across pairs with the charged cut inside every pair specified in the [model](model.md). This is stronger than bounding a product of one-pair experiments.

## Lower bound: an adaptive hybrid

Call a pair *fresh* if its hidden unitary draws are distributed according to one of the two hypotheses independently of all others. For any fixed allowed strategy with $`N`$ such pairs, introduce the hybrids with the first $`j`$ pair laws chosen as $`H_1`$ and the rest as $`H_0`$, for $`j=0,\ldots,N`$.

The hybrids of indices $`j-1`$ and $`j`$ have the same law on the prefix, including the tester's classical flags and any accessible quantum state carried forward. At pair $`j`$, that common prefix is simply a prior-independent, possibly mixed input resource (including its quantum registers and classical flags). All the accessible quantum information that passes from the first call of that pair to its second call is still charged. Conditional on the prefix's classical record, the [arbitrary-instrument one-pair bound](sequential-frontier.md#converse-arbitrary-causal-instruments) bounds the trace distance on the *entire available output* of the changed pair; it does not require the tester to measure that output.

Because the distributions of all remaining pair draws are fresh and identical in the two hybrids, the strategy's continuation through those draws is a common CPTP processing of that output state and its classical flags. Trace distance cannot increase. Averaging the bound over the classical prefix, each adjacent hybrid has final distinguishability at most

```math
B_r(d)=\min\{1,(dr+1)/(d^2-1)\}.
```

The triangle inequality now gives the final total variation bound $`D(P_1^{(N)},P_0^{(N)})\le\min\{1,NB_r(d)\}`$. If the two decision errors are each at most $`1/3`$, the probability of a decision of $`H_1`$ is at least $`2/3`$ under $`H_1`$ and at most $`1/3`$ under $`H_0`$. The difference requires total variation at least $`1/3`$. As $`B_r(d)\le2r/d`$ for the entire stated integer range, a hard budget must satisfy

```math
N\ge\frac{d}{6r}.
```

A tester may discard data, stop, or process prior pairs coherently before the next. Neither operation bypasses the within-pair memory charge. If a strategy stops early, an equivalent padded experiment makes dummy calls for the remaining budget while preserving its decision classically. This argument does not assume a full quantum-memory reset at pair boundaries, nor does it apply to a model in which the same unknown random unitary can be queried again across pairs.

## Upper bound: count all returns

Independently run the rank-$`r`$ echo in every pair, with fresh input and the intermediate instrument constructed in the [one-pair proof](sequential-frontier.md#achieving-the-leading-coefficient). Count the number of returns to the initial state. Each return indicator is an independent Bernoulli variable with known means

```math
p_0=1/d,\qquad
p_1=(r+1)/(d+1).
```

Let $`\delta=p_1-p_0`$. For all $`d\ge2`$, $`1\le r\le d`$,

```math
\delta=\frac{dr-1}{d(d+1)}\ge\frac{r}{3d},
\qquad p_0,p_1\le\frac{2r}{d}.
```

Use the threshold $`(p_0+p_1)/2`$ on the empirical mean of the returns, classifying values at or above the threshold as $`H_1`$. Under either hypothesis, the probability of a wrong decision is at most the probability of a deviation from the true mean by $`\delta/2`$. Chebyshev's inequality gives

```math
\Pr_h(\mathrm{error})
 \le\frac{4p_h(1-p_h)}{N\delta^2}
 \le\frac{72d}{Nr},\qquad h\in\{0,1\}.
```

Thus a deterministic budget $`N=\lceil216d/r\rceil`$ guarantees each error is at most $`1/3`$; this convenient constant is not optimized. The lower and upper bounds establish the matching order.

All attempts produce a return/nonreturn indicator, including every outcome of the compression instrument. One pair consumes exactly two scheduled box invocations. For $`d=2^n`$ and $`r=2^k`$, the number of pairs is $`\Theta(2^{n-k})`$, also the order of the total number of box invocations. This is a query/sample statement under the hidden-pair supply promise; [resource details](resources.md) distinguish known controls, oracle execution, and classical processing.

## Why the exponent is linear in missing dimension

The return event has probability $`1/d`$ under the null and approximately $`r/d`$ under the alternative. Both are small for $`r\ll d`$: most samples show nonreturn. But the variance is proportional to the return rate, rather than order one. Consequently detecting the increase requires order $`d/r`$ attempts, not order $`(d/r)^2`$. The exact concentration calculation above includes the small-$`r`$ regime, and the lower bound shows that even coherent cross-pair processing cannot reduce the fixed-error order.

In contrast, an arbitrary parallel arrangement of one forward and one later box has no opportunity to route the first output into the second input. Even if both inputs and final measurements are fully entangled, the [parallel optimum](parallel-and-full-memory.md) for one pair has order $`d^{-2}`$. The comparison concerns these particular temporal ensembles and matched two-call access, rather than a universal advantage of sequential quantum processing.
