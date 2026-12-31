# Sharp sequential memory frontier

[Model](model.md) · [Sample complexity](sample-complexity.md) · [Parallel and full memory](parallel-and-full-memory.md)

For $`d\ge2`$ and $`1\le r\le d`$, the optimal one-pair total variation in the [sequential model](model.md) is

```math
D_r(d)=
\begin{cases}
1/4 & (d,r)=(2,1),\\
(dr-1)/[d(d+1)] & \text{otherwise}.
\end{cases}
```

The [projection circuit](#achieving-the-leading-coefficient) attains the second value for every width, even when the width does not divide the dimension. The [Bell circuit](#a-finite-dimensional-counterexample) wins for a single qubit with only classical storage. The [exact converse](exact-converse.md) proves that these two protocols suffice. The leading behavior remains $`(r/d)(1+O(1/d))`$ uniformly in width.

This page derives the general branch formula and the bound obtained by keeping its positive terms. That bound helps with [repeated tests](confidence.md). For the exact optimum we also need the subtracted terms.

## Converse: arbitrary causal instruments

Any tester's first input can be taken pure by purification on the first-call side (or by conditioning on an extra classical description of a mixed-state decomposition). Include every accessible initial reference in that side. Write the normalized first input on the port and its reference as

```math
|\psi\rangle=\sum_{j=1}^d|j\rangle|\psi_j\rangle,
\qquad \sum_j\|\psi_j\|^2=1.
```

The instrument after the first call retains a quantum output of dimension at most $`r`$ and classical record $`x`$. Refining each outcome to one Kraus operator $`K_x`$ only reveals extra classical information, which the tester may ignore. Hence a bound for the refined case also bounds the unrefined case. With padding of smaller output supports if necessary,

```math
K_x:\mathbb C^d\otimes R\longrightarrow M_x,
\quad \dim M_x\le r,
\quad \sum_x K_x^\dagger K_x=I.
```

All adaptive preparation of the second input, including the supply of fresh states, can be dilated to an isometry

```math
W_x:M_x\longrightarrow B\otimes S_x.
```

Here $`B`$ is the second query port and $`S_x`$ collects fresh ancillary and retained systems on the second-call side. Granting the tester its purification on this side can only strengthen it; the isometry does not move any extra system through the charged cut. The final decision can be any measurement on the second output together with $`S_x`$ and the classical record.

Fix a branch $`x`$ and temporarily suppress $`x`$ on its vectors. Define

```math
\begin{aligned}
v_{ij}&=K_x(|i\rangle|\psi_j\rangle),\\
w_{ij}&=W_xv_{ij}
       =\sum_b|b\rangle|w_{ij,b}\rangle .
\end{aligned}
```

After the first call and second-input preparation the unnormalized conditional vector is $`\sum_{ij}U_{ij}w_{ij}`$. The second call under $`H_1`$ produces

```math
|f_1(U)\rangle=
\sum_{i,j,a,b} U_{ij}\overline{U}_{ba}\,
 |a\rangle|w_{ij,b}\rangle .
```

Under $`H_0`$, one instead has $`\sum_{ijab}U_{ij}V_{ab}|a\rangle|w_{ij,b}\rangle`$. Averaging independent first moments gives the unnormalized branch state under $`H_0`$,

```math
\rho_{0,x}=\frac{I}{d}\otimes
\frac{1}{d}\sum_{i,j,b}|w_{ij,b}\rangle\langle w_{ij,b}|.
```

### Haar fourth moment and positive part

For $`d\ge2`$ the mixed fourth moment identity of the Haar measure is

```math
\begin{aligned}
&\mathbb E\,[U_{i_1j_1}U_{i_2j_2}
 \overline{U}_{k_1l_1}\overline{U}_{k_2l_2}]\\
&=\frac{
 \delta_{i_1k_1}\delta_{i_2k_2}\delta_{j_1l_1}\delta_{j_2l_2}
 +\delta_{i_1k_2}\delta_{i_2k_1}\delta_{j_1l_2}\delta_{j_2l_1}
 }{d^2-1}\\
&\quad-\frac{
 \delta_{i_1k_1}\delta_{i_2k_2}\delta_{j_1l_2}\delta_{j_2l_1}
 +\delta_{i_1k_2}\delta_{i_2k_1}\delta_{j_1l_1}\delta_{j_2l_2}
 }{d(d^2-1)}.
\end{aligned}
```

It is the degree-two unitary Weingarten formula: the inverse permutation Gram matrix on the two permutations has entries $`1/(d^2-1)`$ on its diagonal and $`-1/[d(d^2-1)]`$ off diagonal. These are inherited Haar integration identities; see [related work](../references/RELATED_WORK.md).

Define the following vector and positive operators on the output of the second call and $`S_x`$:

```math
\begin{aligned}
E_x &= \sum_{i,j}|j\rangle|w_{ij,i}\rangle,\\
a_{ib}&=\sum_j|j\rangle|w_{ij,b}\rangle,\\
b_j&=\sum_i|w_{ij,i}\rangle,\\
A_x&=\sum_{i,b}|a_{ib}\rangle\langle a_{ib}|,\\
B_x&=I\otimes\sum_j|b_j\rangle\langle b_j|.
\end{aligned}
```

Apply the preceding moments to each term of $`|f_1(U)\rangle\langle f_1(U)|`$. The pairing that matches $`U_{ij}`$ with its own adjoint indices contributes $`d^2\rho_{0,x}`$; the other positive pairing contributes $`|E_x\rangle\langle E_x|`$. The two mixed pairings contribute $`-A_x/d`$ and $`-B_x/d`$. Thus

```math
\rho_{1,x}-\rho_{0,x}
=\frac{\rho_{0,x}+|E_x\rangle\langle E_x|-(A_x+B_x)/d}{d^2-1}.
```

This is an operator identity, not an assumption about the final measurement. In particular, the negative terms are positive operators with a minus sign. Assemble the flags in an orthogonal classical register; write $`\Delta=\bigoplus_x(\rho_{1,x}-\rho_{0,x})`$. The two flag-averaged states have trace one, so $`\mathrm{Tr}(\Delta)=0`$. By the variational characterization of trace distance, for every effect $`0\le F\le I`$ its distinguishing probability difference is bounded by the trace of the positive terms in the displayed identity:

```math
\frac12\|\Delta\|_1
=\max_{0\le F\le I}\mathrm{Tr}(F\Delta)
\le\frac{1+\sum_x\|E_x\|^2}{d^2-1}.
```

This bounds even the complete pre-readout quantum state; all subsequent processing can only decrease trace distance. A measurement or classical feedback after the second query is therefore included.

### The charge across the gap

To bound the coherent contraction $`E_x`$, choose an orthonormal basis $`\{|m\rangle\}`$ for $`M_x`$ and write

```math
\begin{aligned}
v_{ij}&=\sum_m v_{ij,m}|m\rangle,\\
W_x|m\rangle&=\sum_i|i\rangle|s_{im}\rangle,
\qquad \sum_i\|s_{im}\|^2=1 .
\end{aligned}
```

There are at most $`r`$ values of $`m`$. Therefore, by Cauchy--Schwarz across $`m`$ and then across $`i`$,

```math
\begin{aligned}
\|E_x\|^2
 &=\left\|\sum_m\sum_{i,j}
       v_{ij,m}|j\rangle|s_{im}\rangle\right\|^2\\
 &\le r\sum_{m,j}\left\|\sum_i v_{ij,m}|s_{im}\rangle\right\|^2\\
 &\le r\sum_{m,j,i}|v_{ij,m}|^2
  =r\sum_{i,j}\|K_x(|i\rangle|\psi_j\rangle)\|^2.
\end{aligned}
```

The second inequality uses the unit vector norm of $`W_x|m\rangle`$. Kraus completeness now gives

```math
\begin{aligned}
\sum_x\|E_x\|^2
&\le r\sum_{i,j}\langle i,\psi_j|
      \left(\sum_xK_x^\dagger K_x\right)|i,\psi_j\rangle\\
&=rd.
\end{aligned}
```

Substitution bounds the trace distance by $`\min\{1,(dr+1)/(d^2-1)\}`$. The [sharper bound](exact-converse.md) uses the rank of the entire branch amplitude and the correlation between the positive and negative terms. Completeness accounts for every flag. The argument is stated with a discrete refinement for readability. For a continuous instrument on finite-dimensional input/output spaces, its positive Choi-valued measure has a density relative to its scalar trace measure; apply the same Kraus refinement to that density and replace sums over flags by integrals. All positive-operator and completeness arguments are unchanged. There is no bound on the tester's chosen finite fresh ancillary dimensions.

## Achieving the leading coefficient

Use a fixed pure initial state $`|0\rangle`$, so after the first call the probe is $`|\eta\rangle=U|0\rangle`$. For arbitrary integer $`1\le r\le d`$, define $`d`$ rank-$`r`$ projectors $`P_x`$, each onto $`r`$ consecutive computational basis vectors starting at index $`x`$ modulo $`d`$. Every basis vector belongs to exactly $`r`$ of these subspaces, so

```math
\sum_{x=0}^{d-1}P_x=rI .
```

Choose a known isometry $`J_x:\mathbb C^r\longrightarrow\mathbb C^d`$ onto the range of $`P_x`$. Apply the complete instrument with Kraus operators $`J_x^\dagger/\sqrt r`$. Record $`x`$ classically and keep the resulting $`r`$-dimensional quantum register. At the second call, decode using $`J_x`$ and submit the resulting state to the second box. Measure whether its output is $`|0\rangle`$.

The instrument is normalized because $`J_xJ_x^\dagger=P_x`$. No ancilla associated with the instrument need survive the cut. In branch $`x`$, the unnormalized state provided to the second box is $`P_x|\eta\rangle/\sqrt r`$. Under $`H_1`$ the unnormalized amplitude for the final return is $`\langle\eta|P_x|\eta\rangle/\sqrt r`$. Consequently its unconditional probability, over all outcomes and draws, is

```math
p_1=\frac1r\sum_x\mathbb E_\eta\,
       \langle\eta|P_x|\eta\rangle^2 .
```

Using the Haar pure-state second moment with swap $`F`$,

```math
\mathbb E_\eta\,|\eta\rangle\langle\eta|^{\otimes2}
 =\frac{I+F}{d(d+1)},
```

one obtains

```math
\mathbb E_\eta\langle\eta|P_x|\eta\rangle^2
 =\frac{(\mathrm{Tr}P_x)^2+\mathrm{Tr}(P_x^2)}{d(d+1)}
 =\frac{r(r+1)}{d(d+1)} .
```

Thus $`p_1=(r+1)/(d+1)`$. Under $`H_0`$ the second call is an independent random unitary, so its average output is maximally mixed and $`p_0=1/d`$. The complete binary return/nonreturn outcome alone gives

```math
p_1-p_0=\frac{dr-1}{d(d+1)} .
```

If $`r`$ divides $`d`$, simpler disjoint rank-$`r`$ projectors partition the computational basis and attain the same formula. In the qubit family $`d=2^n`$, $`r=2^k`$, the partition means measuring $`n-k`$ output qubits in the computational basis, retaining the remaining $`k`$ coherently, and preparing the measured bits again just before routing the full probe through the second channel. The return measurement is the all-zero test. See [circuit resources](resources.md).

When $`r=d`$ this reduces to the ordinary direct echo: a pure input returns with probability one under $`H_1`$ and with probability $`1/d`$ under $`H_0`$. A completely classical record ($`r=1`$) still achieves distinguishability of order $`1/d`$, but cannot keep the entire unknown quantum state across the cut.

## A finite-dimensional counterexample

The only exception to projection optimality in the stated range occurs at $`d=2,r=1`$. Let $`\Phi=|\Phi_d\rangle\langle\Phi_d|`$ denote a normalized maximally entangled state on the query port and a fresh idler. On the first call, prepare $`|\Phi_d\rangle`$, act with $`U`$ on the port, and measure the output and idler jointly in a maximally entangled basis associated with an orthogonal unitary basis $`\{Q_a\}`$. Retain only the label $`a`$. On the second call, prepare a fresh maximally entangled pair, apply the second box, and test the basis projector associated with $`Q_a^\dagger`$.

For qubits an orthogonal unitary basis is given by the four Pauli matrices (global phases are immaterial). More generally normalized Choi overlaps give

```math
p(a\mid U)=|\mathrm{Tr}(Q_a^\dagger U)|^2/d^2.
```

The conditional probability that the matching inverse label appears under $`H_1`$ equals $`p(a\mid U)`$. The Haar moment above implies $`\mathbb E|\mathrm{Tr} U|^4=2`$ for $`d\ge2`$: the two diagonal contributions each sum to $`d^2/(d^2-1)`$ after the indices of the traces are contracted, and the two off-diagonal contributions each subtract $`1/(d^2-1)`$. Haar invariance gives the same fourth moment for $`Q_a^\dagger U`$. Thus the average label-match probability under $`H_1`$ is $`2/d^2`$, and under $`H_0`$ it is $`1/d^2`$, because the two labels are independent and uniform under the null. For $`d=2`$ these are $`1/2`$ and $`1/4`$.

Both query ancillas are fresh and consumed locally, and no quantum system crosses the cut. The binary event therefore gives $`D_1(2)\ge 1/4`$, strictly exceeding the rank-one projected echo's value of $`1/6`$. The [classical-record bound](exact-converse.md#when-only-a-classical-flag-survives) proves equality.

All calculations here only require the mixed moment of degree two in entries of $`U`$ and two in their complex conjugates, or the corresponding first moment for independent boxes. They therefore remain exact for an exact unitary 2-design, rather than relying on ideal Haar random gate synthesis in an experimental setting.

## Exact echo advantage through partial dephasing

For any random subset of stored memory qubits dephased in a fixed product basis, the best single-pair echo advantage equals the average ideal advantage of the surviving dimensions, even when the subset is hidden. See the [derivation and assumptions](pinched-memory.md).
