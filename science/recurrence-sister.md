# Retained memory for a forward-only spectral recurrence

[Project home](../README.md) · [Sequential frontier](sequential-frontier.md) · [Resources](resources.md)

## A sister problem, not a new assumption about the echo law

The charged-cut technique and the block projection construction also apply to the separate promise in [Quantum Recurrence Query Depth](https://github.com/GoGoKo699/Quantum-Recurrence-Query-Depth). In that problem $`d=2^n`$ with $`n\ge2`$, the eigenvalues of a single unknown unitary $`U`$ are balanced second roots or balanced fourth roots of unity, up to one common phase. The same hidden eigenbasis is used for both calls. The two available queries are ordinary **forward** calls to $`U`$, not access to an inverse or an independent fresh unitary.

All accessible coherent systems crossing the intermediate cut have joint dimension at most $`r`$. Every branch is counted; classical flags, classical randomization and local ancillas on either side are allowed. There is no inverse oracle, controlled access or postselection. The target is conditional success at least $`2/3`$ for either promise and every fixed hidden basis. Applying known conjugations to both calls in a common Haar-random frame makes the performance of a tester independent of the hidden basis. This known randomization does not replace the oracle by an independent draw between calls.

The result is a threshold theorem in this distinct two-forward-call law. If $`r_{\min}(d)`$ is the least dimension at the cut sufficient for this target, then

```math
\boxed{\frac d2-5\ \le\ r_{\min}(d)\ \le\ \frac d2.}
```

Thus $`r_{\min}(d)=d/2+O(1)`$. For small dimensions the lower bound can be vacuous, and the exact integer boundary at $`d=8,r=3`$ is open. The [shared retained-memory theorem and proof](https://github.com/GoGoKo699/Quantum-Recurrence-Query-Depth/blob/a1abb641f8b3e275989e167c298c924a1e893def/science/retained-memory.md) are maintained in the spectral-recurrence project. This result does not change the inverse-versus-independent Haar distribution, the sharp leading-order frontier, or the fresh-pair sample complexity in the present repository.

## Constructive transfer: retain a block

Prepare $`|0\rangle`$, make one forward call in a known randomized frame, project the output onto computational-basis blocks, retain only the state in the selected block, and record the block label classically. Decode the retained state into the selected block on the second-call side, make the second forward call in the **same** frame and measure the complete basis output. For a block projector $`P_B`$ and final basis index $`j`$, the unconditional joint probability is

```math
p_k(B,j)=\mathbb E\left|\langle j|U P_B U|0\rangle\right|^2,
\qquad k\in\{2,4\}.
```

The completeness relation for the block instrument ensures that the joint distribution sums to one under either promise. With two blocks of equal size $`d/2`$, this supplies a dimension-$`d/2`$ protocol with a balanced decision rule exceeding the target at every permitted dimension.

For $`d=4`$, call the block containing $`0`$ the first block. Guess second roots on any return, or with probability $`43/165`$ on first-block nonreturn; otherwise guess fourth roots. The worst-case success is exactly $`331/495`$. For $`d=8`$, guess second roots on return and on first-block inside nonreturn, and with probability $`185/1328`$ on first-block outside nonreturn; otherwise guess fourth roots. The worst-case success is $`17501/26145`$. Both rules use the whole classical flag and final outcome; neither conditions on the successful selection of a block.

These finite probabilities are not the inverse-echo return probabilities in the [original frontier](sequential-frontier.md). Even a pure-state first probe has a different conjugacy-class distribution, and discriminating two nontrivial spectral promises needs a balanced decision rather than merely optimizing an equal-prior gap.

## Covariant compression with an entangled first probe

The first-call side can do better at finite dimensions by using a maximally entangled probe. Write normalized vectorized unitaries as $`|U\rangle\!\rangle/\sqrt d`$. Both spectral promises have $`\mathrm{tr}U=0`$. Let $`K`$ select the $`r`$ matrix entries $`U_{i0}`$ for $`1\le i\le r\le d-1`$, and let $`R_g`$ be conjugation by the known unitary $`g`$ on vectorized matrices. Use the continuously flagged Kraus density

```math
K_g=\sqrt{\frac{d^2-1}{r}}\,K R_g^\dagger .
```

The conjugation representation on traceless matrices is irreducible, so Haar averaging gives

```math
\int K_g^\dagger K_g\,dg=\Pi_0,
```

where $`\Pi_0`$ projects onto traceless matrices. Complete the instrument by adding the trace-vector outcome on its orthogonal complement. This omitted-from-the-signal outcome has exactly zero probability under both promises; it may be assigned any final answer. The instrument is a trace-preserving physical operation on the full first-call space, not a postselection filter on the promised state. A finite convex combination can also realize the same completeness relation by compactness and Carathéodory's theorem, with a shared outer Haar randomization for basis-independent performance.

For each flag, decode the memory to basis vectors $`|i\rangle`$ and rotate into and out of the associated known frame for the second forward call. Only the decoded memory's precursor of dimension $`r`$ crosses the cut. No idler survives the gap. Write $`P=\sum_{i=1}^r|i\rangle\langle i|`$. The unconditional readout distribution, when expressed in the flag frame, equals

```math
p_k(j)=\frac{d^2-1}{dr}
\mathbb E\left|\langle j|UPU|0\rangle\right|^2.
```

The normalization factor is a consequence of the complete covariant instrument, rather than a decision to discard the other blocks. In particular the two return probabilities are

```math
a=\frac{(r+1)(d+2)}{d(d+3)},\qquad
b=\frac{d^2-2-2r}{d(d^2-4)}
```

under second and fourth roots, respectively. The formulas follow from fourth moments of the hidden conjugacy classes. For the second-root promise, $`\langle0|U|0\rangle`$ is a real variable with second moment $`1/(d+1)`$ and fourth moment $`3/[(d+1)(d+3)]`$; the off-axis direction is uniform. For the fourth-root promise, put $`X=U_{00}`$ and $`Y=(U^2)_{00}`$. Dirichlet eigenvector weights give

```math
\mathbb E|X|^2=\mathbb E|Y|^2=\frac1{d+1},\qquad
\mathbb E|X|^4=\mathbb E[Y\overline X^2]
=\frac2{(d+1)(d+2)}.
```

Averaging the rank-$`r`$ projector in the orthogonal complement of $`|0\rangle`$ then gives the stated probabilities. The companion note derives the joint probabilities using exact fourth-order Weingarten moments.

For $`r=d/2`$, the identity

```math
2a-b-1=\frac{2d+5}{d(d+2)(d+3)}\gt0
```

implies a worst-case success greater than $`2/3`$ even if only return/nonreturn is used (guess second roots on return; randomize on nonreturn to equalize conditional successes). Using the selected block outcomes gives the following stronger finite-size points.

| Dimension | Retained dimension | Worst-case success | Scope |
|---|---|---|---|
| 4 | 1 | At most 275/448 | Arbitrary classical cut, upper bound (not an exact optimum) |
| 4 | 2 | 331/495 | Two-block projection |
| 4 | 2 | 23/33 | Covariant entangled-first compression |
| 8 | 3 | 12937/20895 | Exact optimum over aligned disjoint block partitions with basis readout |
| 8 | 3 | 1239/1990 | Achievable by covariant compression, not the full optimum |
| 8 | 4 | 17501/26145 | Two-block projection |
| 8 | 4 | 561/830 | Covariant entangled-first compression |

For the three covariant examples the decision is second roots on return or, with a fixed probability on a selected-block basis outcome, second roots; otherwise fourth roots. The randomization probabilities are respectively $`25/132`$ for dimension four with retained dimension two, $`283/398`$ for dimension eight with retained dimension three, and $`281/664`$ for dimension eight with retained dimension four. The [exact arithmetic check](../verification/verify_recurrence_sister.py) reproduces all these construction values without sampling.

## Converse transfer: the coherent cut bounds amplitude rank

The same purified-input, Kraus-refined, flag-conditioned representation used in the [echo converse](sequential-frontier.md) reduces the spectral-recurrence problem to a different fourth moment. After refining the final measurement to rank-one effects, a refined outcome amplitude is a sum of at most $`r`$ products of two linear forms in the entries of $`U`$. Its coefficient matrix across the two query slots therefore has rank at most $`r`$. Projecting onto the two traceless matrix spaces and symmetrizing preserves the amplitude and leaves rank at most $`2r`$. Free flags do not increase this rank for any refined outcome.

For clarity, write $`M_k`$ for the second tensor-power moment of unnormalized vectorized balanced-root unitaries. Its symmetric traceless-slot space splits into scalar, adjoint and two remaining irreducible sectors. The moment for second roots vanishes in the adjoint sector, while the moment for fourth roots vanishes in the scalar sector. In the remaining sectors the smallest second-root eigenvalue divided by the largest fourth-root eigenvalue is

```math
\eta=\frac{d^2-4}{(d-1)(d+3)}.
```

The adjoint projection bound for a coefficient of rank at most $`2r`$ is

```math
\|P_A z\|^2\le
\frac{d(r+4)}{d^2-4}\,\|z\|^2 .
```

It follows from bounding the top singular-value energy of a reshuffled anticommutator, not from the Haar-inverse echo moment identity. These inequalities give the pointwise likelihood bound

```math
p_2\ \ge\ \eta\left(1-\frac{d(r+4)}{d^2-4}\right)p_4.
```

Sum over the complete refined events declaring fourth roots. Their probabilities must be at most $`1/3`$ for second roots and at least $`2/3`$ for fourth roots. The likelihood coefficient must consequently be at most one half; rearrangement gives $`r\ge d/2-5-5/(2d)`$ and hence the integer lower bound for even dimensions. This argument charges every coherent system at the cut, including initial reference systems retained for later use. It does not constrain the fresh workspace available on either side.

The exact sector eigenvalues, singular-energy argument, and dimension-four classical certificate are given in the [shared theorem](https://github.com/GoGoKo699/Quantum-Recurrence-Query-Depth/blob/a1abb641f8b3e275989e167c298c924a1e893def/science/retained-memory.md). In particular, the dimension-four bound of 275/448 is an upper bound even on equal-prior success and therefore also bounds the worst-case criterion; it is not asserted tight.

## Scope and remaining questions

The threshold requires linear retained **dimension** in the large-dimension limit; for the equal-block construction its logarithm is $`n-1`$ qubits. The covariant measurement is a known operation on a finite-dimensional first-call space; we bound its carried dimension, not its known-gate synthesis or classical sampling cost. Every strategy uses exactly two ordinary forward queries and makes a decision on every trial.

The restricted dimension-eight, three-dimensional block-partition maximum is below the target, as is the displayed covariant strategy. Neither statement excludes every arbitrary instrument with a three-dimensional coherent memory. Nonconvex numerical optimization is not a certificate, so that full-model finite question remains open. The original echo project's own exact finite-dimensional frontier and noisy coherent-carry questions likewise remain open under its distinct oracle law.

[Quantum Recurrence Query Depth](https://github.com/GoGoKo699/Quantum-Recurrence-Query-Depth) owns the detailed spectral analysis; the present repository supplies the operational memory-cut and compression perspective. The linked companion proofs and separate verification checks distinguish the shared threshold result from the original inverse-pair result. The same [Watrous learning bridge](../learning/WATROUS_BRIDGE.md) provides the channel, instrument and state-discrimination background in both settings.
