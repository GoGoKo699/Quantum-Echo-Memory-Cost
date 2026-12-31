# Reproducing the finite checks

From the repository root, run the following commands (Python 3.11 or newer):

```bash
python -m pip install -r verification/requirements.txt
python verification/run_all.py
```

The numerical tolerance for the matrix identities is $`10^{-10}`$. For inverse square roots the tests omit null eigenvalues below $`10^{-13}`$ and allow $`10^{-8}`$ roundoff in the positivity check after rescaling. The
random fixture generator has a fixed seed, and no network service, hardware
quantum device, or random Haar approximation is required.

## What is checked

| Check | Scope and purpose |
|---|---|
| Finite oracle ensembles | Enumerate the 24 projective single-qubit and 216 projective single-qutrit Clifford elements by generators. Check unitarity and their one-call normalized Choi averages. These are exact unitary 2-design ensembles represented by floating-point matrices. |
| Parallel pair | Directly average the normalized two-slot Choi operator over each finite design and compare with the crossed Bell-factor formula, its trace norm, spectrum, and domination by the independent Choi operator. |
| Sequential testers | Seeded complex isometries generate first-input/idler states, complete instruments, classical flags, independently chosen, flag-dependent second encodings and fresh second ancillas. Compare each complete, unnormalized flag block with the fourth-moment formula, test positivity, normalization and the coherent echo-norm bound. Compare the directly averaged flag distance with its exact probability-weighted bound for every tested width through $`d`$. Check the finite positive-operator likelihood-ratio bound as well. |
| Coherent carry | On the seeded fixtures, bound both signed parts against the null state. Decompose each flag block at contrasts 0.01, 0.25, 0.8 and 1. Reconstruct the null and diluted output matrices from common columns and check the resulting affinity bounds. |
| Confidence | For selected widths up to and beyond full memory in dimensions 2, 3, 4, 16, 64 and 1024, enumerate the two count laws for 1, 3 and 12 trials. Verify the Hellinger scale, multiplicativity of the coefficient and the likelihood decision error bound. |
| Attaining cyclic instrument | Execute the dimension-$`r`$ projector instrument and averaged return-probability calculation in dimensions two and three, including the nondivisible $`d=3,r=2`$ case. The independent second average uses the verified one-design marginal. |
| Full-memory endpoint | Check the Bell-input return probabilities directly for the design ensembles and the unrestricted Choi domination. |
| Bell exception | At $`d=2,r=1`$, use fresh Bell probes and the retained classical Bell outcome only. The return probabilities are $`1/2`$ and $`1/4`$, attaining total variation $`1/4`$ compared with $`1/6`$ for the simple rank-one echo. |
| [Exact converse](../science/exact-converse.md) | [Check](verify_exact.py) the endpoint comparisons with fractions and both classical inequalities on all 546 denominator-12 probability vectors in dimensions three and four. Diagonalize the branch matrices for projectors, the Bell flag and 80 seeded complex perturbations across all widths through dimension six. |
| Spectral recurrence sister | Exact rational conjugacy-class moments reproduce the two-block values, exhaustive dimension-eight aligned three-dimensional block partitions, and the three covariant-compression constructions. This checks a distinct fixed-unitary law, not the inverse-pair ensemble. |
| Exact arithmetic | Use Python rational arithmetic to check every $`1\le r\le d`$ for $`2\le d\le80`$, the exact optimum against both elementary bounds, and the scaling of the midpoint-variance bound for representative dilution values. |

The tests are designed to detect incorrect normalizations, crossed versus
uncrossed Choi indices, omitted outcomes, mistaken phase conventions, incorrect
finite-dimensional endpoint claims, and incorrect resource-dependent
probability inequalities.

## Expected outputs

The run reports 24 and 216 group elements; 30 and 54 seeded instrument
fixtures, respectively; parallel total variation 0.375 and approximately
0.197530864198; full-memory total variation 0.75 and approximately
0.888888888889; 3239 exact rational dimension pairs, 528 return-count laws, the recurrence sister rational checks, and the line
`All finite checks passed.` Roundoff-sized residuals vary with the numerical
linear-algebra implementation.

The finite checks are consistency tests, not a proof for all dimensions,
all instruments, or arbitrary interpair adaptation. The general conclusions
follow from the [scientific account](../science/README.md), including the
[sequential frontier](../science/sequential-frontier.md) and
[parallel and full-memory benchmarks](../science/parallel-and-full-memory.md).
The [confidence argument](../science/confidence.md) proves the lower bound for arbitrary coherent adaptation. The matrix tests exercise its single-step inequalities.

## pinched-memory

[Proof](../science/pinched-memory.md) · [Script](check_pinched_memory.py)

Five-level system, four retained levels, physical dephasing masks on two stored bits, cyclic window encoding. Sum the return probability directly over six mutually unbiased bases, all five windows and each pinching mask. The bases supply an exact state two-design. Numerical phases permit 1e-12 absolute error.

Run with Python 3.11 or later at the repository root, keeping assertions enabled.

```bash
python3 verification/check_pinched_memory.py
```

Expected output follows.

```text
0 0.633333333
1 0.3
2 0.3
3 0.133333333
```

Finite example checks equality for each mask with an inverse gate. The ideal memory converse supplies optimality for arbitrary testers with d at least three.
