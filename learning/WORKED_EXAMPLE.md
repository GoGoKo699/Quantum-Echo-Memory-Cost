# Worked example: a two-qubit probe with one qubit of coherent memory

Take probe dimension $`d=4=2^2`$ and memory dimension $`r=2=2^1`$. The goal is to distinguish the inverse pair $`H_1=(U,U^\dagger)`$ from the independent pair $`H_0=(U,V)`$ under the [model assumptions](../science/model.md). Each pair uses a fresh hidden draw, and the two possible experiments use the same known tester.

## 1. Perform the experiment

1. Prepare the two-qubit input $`|00\rangle`$ and call the first box. Write the output as $`|\psi\rangle=U|00\rangle`$.
2. Measure the first qubit in the computational basis, save the classical bit $`x\in\{0,1\}`$, and retain only the second qubit coherently.
3. Prepare a fresh first qubit in state $`|x\rangle`$ using the stored bit. Join it with the retained qubit, then apply the second box.
4. Measure the two-qubit output and record whether it is $`|00\rangle`$. Call this binary event a *return*.

Only one qubit crosses the inner gap coherently; one classical bit is retained. The freshly prepared first qubit is created after the cut and supplies no additional hidden coherence across it. Each attempt costs two ordinary oracle calls and is counted, whether or not a return occurs.

For calculation, use the two rank-2 projectors

```math
P_0=|0\rangle\langle0|\otimes I_2,
\qquad P_1=|1\rangle\langle1|\otimes I_2.
```

They are orthogonal and sum to identity. Let $`q_x=\langle\psi|P_x|\psi\rangle`$. The probability of the first bit being $`x`$ is $`q_x`$, and conditioned on a nonzero-probability outcome the reconstructed input to the second box is

```math
\frac{P_x|\psi\rangle}{\sqrt{q_x}}.
```

## 2. Calculate the inverse-case return probability

If the second box is the inverse, the amplitude of returning to the original input, conditioned on the first outcome, is

```math
\langle 00|U^\dagger\frac{P_x|\psi\rangle}{\sqrt{q_x}}
=\frac{\langle\psi|P_x|\psi\rangle}{\sqrt{q_x}}
=\sqrt{q_x}.
```

The corresponding probability is $`q_x`$, multiplied by the first outcome's probability $`q_x`$. Thus the unconditional return probability for any particular $`U`$ is $`q_0^2+q_1^2`$. The hidden-draw average uses

```math
\mathbb E\left[(|\psi\rangle\langle\psi|)^{\otimes 2}\right]
=\frac{I+F}{d(d+1)},
```

where $`F`$ swaps the two factors. For either projector,

```math
\mathbb E[q_x^2]
=\frac{(\operatorname{Tr}P_x)^2+\operatorname{Tr}(P_x^2)}
{d(d+1)}
=\frac{2^2+2}{4\cdot5}=\frac{3}{10}.
```

Sum the two possibilities:

```math
p_1=\Pr(\text{return}\mid H_1)
=\frac{3}{10}+\frac{3}{10}=\frac35=0.60.
```

The same calculation holds under an exact unitary 2-design, which matches the required moment.

## 3. Calculate the independent-case return probability

In the independent case, conditional on the first box and outcome, the second box is an independent 1-design draw. Its average output is maximally mixed, $`I_4/4`$. Therefore

```math
p_0=\Pr(\text{return}\mid H_0)=\operatorname{Tr}
\left(|00\rangle\langle00|\frac{I_4}{4}\right)
=\frac14=0.25.
```

This routes through an average channel, not an assumption that each individual random output has exactly uniform computational-basis probabilities.

## 4. Interpret one pair correctly

The observed binary distributions are

| Hypothesis | Return | No return |
| --- | ---: | ---: |
| Inverse pair | 0.60 | 0.40 |
| Independent pair | 0.25 | 0.75 |

Their total variation is the probability gap:

```math
D_{\mathrm{test}}=p_1-p_0=\frac35-\frac14=\frac7{20}=0.35.
```

Guessing inverse on a return and independent otherwise attains equal-prior average success

```math
\frac{p_1+(1-p_0)}2=\frac{27}{40}=0.675.
```

This is an achieved value, not the exact optimal value over all allowed testers. Indeed the [one-pair theorem](../science/sequential-frontier.md) supplies

```math
\frac{dr-1}{d(d+1)}=\frac7{20}
\;\le D_{\mathrm{opt}}\le\;
\frac{dr+1}{d^2-1}=\frac35.
```

Also, the single-pair decision has type-I error $`p_0=0.25`$ and type-II error $`1-p_1=0.40`$: average success alone does not ensure both errors are at most one third.

## 5. Meet both error requirements by repetition

Use $`N=100`$ independent fresh pairs and record the mean return count $`\bar Y`$. Guess inverse precisely when $`\bar Y\ge (0.25+0.60)/2=0.425`$ (43 or more returns).

Both conditional errors are bounded using Chebyshev's inequality with threshold distance $`0.175`$. Under independent pairs, the return-variable variance is $`p_i(1-p_i)`$, so

```math
\Pr_{H_0}(\bar Y\ge0.425)
\le\frac{0.25\cdot0.75}{100(0.175)^2}
<0.062,
```

```math
\Pr_{H_1}(\bar Y<0.425)
\le\frac{0.60\cdot0.40}{100(0.175)^2}
<0.079.
```

Both error guarantees are below one third. This is an illustrative sufficient budget of 200 ordinary oracle calls with one coherent qubit retained at each gap, not the minimum number of calls. The general [sample-complexity theorem](../science/sample-complexity.md) exploits the small variance of the return event to establish the scaling in probe and memory dimensions.

## 6. Compare the experiment with different access

With the full two-qubit probe retained (memory dimension 4), one may omit compression and achieve exact inverse return probability one, independent return probability one quarter, and gap three quarters. Retaining a full maximally entangled probe plus reference requires coherent dimension 16; the entangled echo test achieves gap $`1-1/16=15/16`$. Strictly parallel access is different: the output of the first box cannot become a second-box input, and the project's optimized strictly parallel gap is $`2(4^2-1)/4^4=15/128`$.

These are distinct access models; do not compare a particular achievable sequential tester against the parallel optimum as if both were optimized over identical sets. See [parallel and full-memory benchmarks](../science/parallel-and-full-memory.md) and [resource accounting](../science/resources.md).

## 7. Check what the example does and does not establish

It demonstrates an exact lower-bound construction, the physical meaning of one qubit of memory, and a fully quantified repeated test. A single four-dimensional calculation cannot establish a universal upper bound, an asymptotic sample lower bound, or a theorem about arbitrary noise. Those require the separate general proofs and scope in [the scientific account](../science/sequential-frontier.md).
