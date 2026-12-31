# Scientific account

[Project home](../README.md)

The problem is temporal inverse-correlation discrimination under a quantum-memory dimension cap. Both hypotheses have the same averaged marginal channel. The essential question is how much of the first call must survive coherently to detect the relation between the two calls.

| Route | Result |
|---|---|
| [Model](model.md) | Hidden ensembles, access, memory charge and statistical criteria |
| [Sequential frontier](sequential-frontier.md) | Projection and Bell protocols, arbitrary instruments and the fourth moment |
| [Exact converse](exact-converse.md) | Optimal one-pair score at every width $`1\le r\le d`$, including the qubit exception |
| [Sample complexity](sample-complexity.md) | Matching fixed-error hard pair bounds with arbitrary interpair carry subject to the next cut |
| [Parallel and full memory](parallel-and-full-memory.md) | Exact strictly parallel and unrestricted sequential benchmarks |
| [Rare inverse events](robustness.md) | Optimal return-count scaling at every contrast, width and confidence, plus separate hardware sensitivity bounds |
| [Coherent-carry converse](confidence.md) | Control of noncommuting output states and a reverse-test argument across adaptive trials |
| [Resources](resources.md) | Physical control implementation, memory, oracle and sample accounting |
| [Forward-only spectral recurrence](recurrence-sister.md) | Sister threshold law, explicit compression and likelihood-rank converse under a distinct fixed-unitary promise |

The converse treats the complete conditional state before final readout, not merely a prescribed measurement. The construction retains only the selected low-dimensional quantum register plus a classical flag. An independent-pair hybrid then transfers the one-pair bound to repeated adaptive experiments at unit contrast. With rare echoes the receiver must resolve a small change over chance returns. The confidence proof follows both parts of the moment identity through every trial.

See [related work](../references/RELATED_WORK.md) for inherited mathematical tools and the specific contribution relative to nearby work, and [verification](../verification/README.md) for finite checks.

## Exact echo advantage through partial dephasing

For any random subset of stored memory qubits dephased in a fixed product basis, the best single-pair echo advantage equals the average ideal advantage of the surviving dimensions, even when the subset is hidden. [Proof](pinched-memory.md) · [Calculation](../verification/check_pinched_memory.py)
