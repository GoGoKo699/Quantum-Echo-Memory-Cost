# Model and results

[Science guide](README.md) · [Sequential frontier](sequential-frontier.md) · [Sample complexity](sample-complexity.md)

## A temporal question

Two successive black-box operations act on a $`d`$-level quantum register. Does the second undo the first, or is it independently random?

In a single two-call block, also called a *pair*, the alternatives are

```math
H_1:(\mathcal U,\mathcal U^{-1}),
\qquad
H_0:(\mathcal U,\mathcal V).
```

Here $`\mathcal U`$ is the ordinary channel $`X\mapsto UXU^\dagger`$, and $`\mathcal V`$ is defined by $`V`$ in the same way. Under $`H_1`$, $`U`$ is drawn from Haar measure on $`U(d)`$ and the second box physically implements $`U^\dagger`$. Under $`H_0`$, $`U,V`$ are independent Haar draws.

Both hypotheses give the completely depolarizing marginal channel if only one call is examined, because

```math
\mathbb E_U\,UXU^\dagger=\mathrm{Tr}(X)I/d.
```

The difference lies entirely in the *joint* law of the two black boxes. The tester gets no classical record or purification of the hidden draw, no controlled implementation of either box, and no additional forward or inverse calls to it. In particular, under $`H_1`$ the inverse is provided by the second box; the tester is not constructing or estimating an arbitrary inverse from the first box. All known operations, initial states and private randomness of the tester are independent of the hidden draws and are subject to the same resource rules under both hypotheses.

All results also hold if $`U,V`$ are independently sampled from the same exact unitary 2-design, or if $`V`$ alone is sampled from an independent exact 1-design under $`H_0`$. No claim is made for a single hidden $`U`$ held fixed over multiple pairs.

## Causal tester and quantum-memory charge

For the sequential experiment, the tester can do the following within one pair:

1. Prepare any state on the first input port and arbitrary fresh ancillary systems, apply the first box, and perform an arbitrary quantum instrument.
2. Keep a classical outcome $`x`$, with unrestricted alphabet, and a quantum register $`M_x`$ of dimension at most $`r`$ conditional on that outcome.
3. Use the record and surviving register, with fresh ancillas and arbitrary known control, to prepare the second input port. Apply the second box and perform arbitrary processing, measurement, or retention of the resulting state.

The gap between steps 1 and 3 is the *charged cut*. Every accessible coherent system crossing that cut counts jointly against the dimension $`r`$. In particular, a probe that waits to be returned to the second box, a retained idler, any purifying system the tester still controls, and coherent control of classical flags all count. A genuinely classical record can be arbitrarily large, and no inaccessible discarded environment is charged. Pre-existing quantum systems cannot be brought around the cut for free. There is no restriction on fresh workspace created and discarded on either side.

The regime of the main theorem is every integer $`d\ge 2`$, $`1\le r\le d`$; $`r=1`$ is exactly the classical-record comparison. The wider-memory comparison is developed in [parallel and full memory](parallel-and-full-memory.md).

A hard budget of $`N`$ pairs gives exactly $`2N`$ scheduled calls; an early stop can be padded by unused dummy attempts with the decision preserved. Every used pair counts, including unsuccessful return measurements. All pairs have independent hidden draws under either hypothesis. Across pairs the tester may adapt and carry quantum information, provided the next within-pair cut includes every accessible coherent system it carries.

## Performance criteria

For a fixed tester and a final classical record $`Y`$, let $`P_1,P_0`$ denote its two outcome laws, averaged over the hidden draws. We use total variation distance

```math
D(P_1,P_0)=\frac12\sum_y|P_1(y)-P_0(y)|.
```

For two density operators the analogous quantity is trace distance, $`\tfrac12\|\rho_1-\rho_0\|_1`$. The optimal equal-prior success probability is $`(1+D)/2`$. Thus $`D`$ is twice the excess success probability above a fair guess. We denote by $`D_r(d)`$ the supremum of the one-pair total variation over all allowed sequential testers.

Our goal with repeated pairs is a decision whose false-alarm and missed-detection probabilities are each at most $`1/3`$. No postselection or conditioning away failures is permitted. The sampling complexity is the least hard pair budget at which this is possible.

## Established results

### Sequential width frontier

For $`1\le r\le d`$,

```math
\frac{dr-1}{d(d+1)}\le D_r(d)\le
\min\left\{1,\frac{dr+1}{d^2-1}\right\}.
```

The leading behavior is $`D_r(d)=(r/d)(1+O(1/d))`$ uniformly in this range. The converse includes arbitrary within-call ancillas and a fully adaptive classical record. The lower bound is realized by an explicit rank-$`r`$ compression instrument, for every integer $`r`$ including values not dividing $`d`$. See the [proof and protocol](sequential-frontier.md).

### Repeated independent pairs

For $`1\le r\le d`$ the optimal hard pair count at fixed error is $`\Theta(d/r)`$, even if coherent state is carried between pairs, with every within-pair cut charged. For $`d=2^n`$, $`r=2^k`$, the scale is $`2^{n-k}`$. See [sample complexity](sample-complexity.md).

The [diluted experiment](robustness.md) allows the alternative to mix independent and true inverse pairs with fixed hidden inverse probability $`\lambda`$. It also treats every width and both errors bounded by $`0\lt\delta\le1/3`$. The [adaptive bound](confidence.md) imposes the same within-pair charge throughout.

### Access timing

In the strictly parallel, nonadaptive two-call experiment (preparing both inputs jointly before either output), the exact optimal total variation is $`2(d^2-1)/d^4`$. Arbitrary parallel entanglement does not provide the same capability as a causal link. Retaining both the full $`d`$-level probe and a $`d`$-level idler across the sequential cut gives the unrestricted optimum $`1-1/d^2`$, as shown in [parallel and full memory](parallel-and-full-memory.md).

These are statements about the stated pair ensembles and access, not general tests for every possible memory process. In particular, the marginal channels are depolarizing only after averaging the hidden random gate. Conditional on a draw, each is unitary. Showing the predicted coherent-memory resource law does not establish a memory witness for arbitrary open-system dynamics, an inversion algorithm for an unknown gate, or an unconditional complexity advantage for simulations supplied with classical gate descriptions.

The lower and upper bounds of the sequential frontier need not coincide at finite dimension. A [qubit counterexample](sequential-frontier.md#a-finite-dimensional-counterexample) rules out treating the rank-one version of the compression protocol as an exact finite-dimensional optimizer.

See [robustness](robustness.md) for changes of the exact inverse promise and the distinct scope of noisy-correlation results, and [resources](resources.md) for implementation and accounting.
