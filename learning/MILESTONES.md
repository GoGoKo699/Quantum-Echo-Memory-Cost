# Educational milestones: exactly 30 questions

These are 30 project-defined milestones. The first 12 build standard mathematical and quantum-information background, and the remaining 18 follow the chain of reasoning through the original scientific result, benchmarks, and caveats. The dependency labels are cumulative prerequisites, not an assessment of familiarity. Page references are to Watrous (2018); the precise reading locations and official links are in the [textbook bridge](WATROUS_BRIDGE.md). Each milestone connects the background material to the project's science rather than treating it as a separate course.

## I. Acquire the language and toolkit

### M01 — Linear algebra in finite dimensions
- **Question:** What do dimension, basis, tensor product, adjoint, and unitary operator mean?
- **Understanding target:** Represent a joint system in a product basis; show that the adjoint of a unitary is its inverse.
- **Dependencies:** None; basic mathematical notation.
- **Role and source pointers:** Establish what the probe, reference, and memory dimensions mean. Watrous §§1.1.2–1.1.3; [model](../science/model.md).

### M02 — Positive operators and norms
- **Question:** How do positivity, trace, and eigenvalues distinguish density operators from arbitrary matrices?
- **Understanding target:** Diagonalize a Hermitian matrix; compute its trace norm and the trace of its positive part.
- **Dependencies:** M01.
- **Role and source pointers:** Supplies the spectral tool behind an upper bound on optimal distinguishability. Watrous §1.1.3; [sequential frontier](../science/sequential-frontier.md).

### M03 — Quantum states and reductions
- **Question:** What is a mixed state, and how can a system be correlated with an apparently invisible reference?
- **Understanding target:** Take a partial trace and construct a purification; recognize that tracing out is not the same as keeping a coherent idler.
- **Dependencies:** M01, M02.
- **Role and source pointers:** Prevents uncharged reference memory from bypassing the intended cut. Watrous §§2.1.2–2.1.3; [model](../science/model.md).

### M04 — Classical random variables
- **Question:** How do sample means, expectations, variance, and error events relate?
- **Understanding target:** Derive the mean and variance of a Bernoulli random variable, and use Chebyshev's inequality for a sample average.
- **Dependencies:** M02; elementary probability.
- **Role and source pointers:** Supplies the achievability argument for repeated pair complexity. Watrous §1.2.2; [sample complexity](../science/sample-complexity.md).

### M05 — Channels and ordinary oracle calls
- **Question:** What does it mean to supply a quantum operation as a black-box channel?
- **Understanding target:** Write the map for unitary conjugation; distinguish applying a supplied channel from requesting arbitrary controlled or inverse access.
- **Dependencies:** M01–M03.
- **Role and source pointers:** Defines precisely what the two hidden boxes do and what the tester cannot assume. Watrous §§2.2.1–2.2.3; [model](../science/model.md).

### M06 — Kraus operators and isometric representations
- **Question:** How can the same operation be represented by many Kraus maps or by a dilation?
- **Understanding target:** Verify a Kraus completeness relation and explain why discarding part of an isometry's output realizes a channel.
- **Dependencies:** M03, M05.
- **Role and source pointers:** Supports a general input and instrument in the upper-bound proof, not merely projective-measurement testers. Watrous §2.2.2; [sequential frontier](../science/sequential-frontier.md).

### M07 — Measurements and classical flags
- **Question:** What distinguishes a POVM probability rule from a measurement instrument with retained quantum output?
- **Understanding target:** Compute outcome probabilities using effects and use conditioned Kraus maps to describe residual states.
- **Dependencies:** M03, M06.
- **Role and source pointers:** Makes the allowed classical record and its conditioned coherent register explicit. Watrous §§2.3.1–2.3.2; [model](../science/model.md).

### M08 — Binary state discrimination
- **Question:** How much can any measurement distinguish two states?
- **Understanding target:** Recover the half-trace-norm expression for optimal total variation and the equal-prior optimal success rule.
- **Dependencies:** M02, M07.
- **Role and source pointers:** Defines the one-pair distinguishability that the theorem determines. Watrous §3.1.1; [sequential frontier](../science/sequential-frontier.md).

### M09 — Auxiliary-system channel discrimination
- **Question:** Why may an entangled reference improve a channel-discrimination task?
- **Understanding target:** Form the normalized maximally entangled input and see how a completely bounded trace norm accounts for extra systems.
- **Dependencies:** M03, M05, M08.
- **Role and source pointers:** Explains why a systematic upper bound must include references and why the parallel and full-memory benchmarks differ. Watrous §§3.3.1–3.3.4; [parallel and full-memory](../science/parallel-and-full-memory.md).

### M10 — Depolarization and unitary first moments
- **Question:** What remains after a hidden unitary is averaged over a 1-design?
- **Understanding target:** Obtain the completely depolarizing map and apply it to half of a joint state.
- **Dependencies:** M03, M05, M06.
- **Role and source pointers:** Shows that neither hypothesis can be distinguished from a single marginal box. Watrous §§4.1.1–4.1.2, 7.2.1; [model](../science/model.md).

### M11 — Swap and symmetric projection
- **Question:** How is the symmetric subspace of two copies represented?
- **Understanding target:** Define the swap, show that the symmetric projector is half of identity plus swap, and compute its dimension.
- **Dependencies:** M01, M02.
- **Role and source pointers:** Establishes the trace identity used in the constructive lower bound. Watrous §§7.1.1–7.1.2, especially Prop. 7.1; [worked example](WORKED_EXAMPLE.md).

### M12 — Haar averages and design moments
- **Question:** Why does Haar randomness admit useful low-order averages, and what would an exact design need to reproduce?
- **Understanding target:** Derive the symmetric pure-state second moment from invariance and normalization; distinguish equality of moments from equality of distributions.
- **Dependencies:** M03, M10, M11.
- **Role and source pointers:** Explains both the rank-compression expectation and the relevance of exact 2-designs to the upper-bound contraction. Watrous §§7.2.1–7.2.2; [textbook bridge](WATROUS_BRIDGE.md), [resources](../science/resources.md).

## II. Follow the scientific chain

### M13 — State the hypotheses without ambiguity
- **Question:** What exactly is the difference between a hidden inverse pair and a hidden independent pair?
- **Understanding target:** Specify the common first marginal, the second conditional law, the design, the independence of successive pairs, and the two supplied ordinary calls.
- **Dependencies:** M05, M10, M12.
- **Role and source pointers:** Isolate the correlation-detection problem; do not identify it with arbitrary channel learning. [Model](../science/model.md).

### M14 — Charge the entire coherent cut
- **Question:** What happens to a reference, a stored probe, and any interpair quantum register at the first-to-second gap?
- **Understanding target:** Account for the joint dimension of all accessible quantum systems at that cut; allow classical flags and newly prepared systems without hiding retained coherence.
- **Dependencies:** M03, M06, M07, M13.
- **Role and source pointers:** Defines the resource on which the theorem depends. [Model](../science/model.md), [resources](../science/resources.md).

### M15 — Design a feasible compression
- **Question:** How can one keep a rank-limited quantum part but remember a larger classical outcome?
- **Understanding target:** Construct the cyclic rank-r projectors and discover why their multiplicity makes the scaled Kraus maps complete, including when the dimension is not divisible by the retained rank.
- **Dependencies:** M06, M07, M14.
- **Role and source pointers:** Gives a dimension-general tester with a genuine memory certificate. [Sequential frontier](../science/sequential-frontier.md).

### M16 — Calculate the inverse return probability
- **Question:** Why is the return event not simply the probability of selecting one projector?
- **Understanding target:** Include both the measurement outcome probability and the conditional return probability; reduce their product to a squared overlap and average using the two-copy moment.
- **Dependencies:** M11, M12, M15.
- **Role and source pointers:** Derive the exact inverse-case return probability for the constructive protocol. [Sequential frontier](../science/sequential-frontier.md), [worked example](WORKED_EXAMPLE.md).

### M17 — Calculate the independent baseline
- **Question:** Why is the false return probability unaffected by the rank or the classical flag?
- **Understanding target:** Average the independent second box, producing a uniform output for every conditional preparation, and recover the baseline return chance.
- **Dependencies:** M10, M13, M15.
- **Role and source pointers:** Derive the exact lower-bound mean gap, rather than assuming the protocol has no false positives. [Sequential frontier](../science/sequential-frontier.md), [worked example](WORKED_EXAMPLE.md).

### M18 — Convert the gap into a lower bound
- **Question:** What can one actually conclude from one binary event?
- **Understanding target:** Compute the variation of two Bernoulli laws. Compare the projected echo with fresh Bell probes and a classical record in dimension two.
- **Dependencies:** M08, M16, M17.
- **Role and source pointers:** Identify the exception that every general converse must accommodate. [Sequential frontier](../science/sequential-frontier.md).

### M19 — Specialize to qubits
- **Question:** How can the compression be done with ordinary computational-basis measurements?
- **Understanding target:** For powers of two, partition the computational basis by the measured bits, retain the unmeasured qubits, reprepare the measured bits, and use the all-zero return test.
- **Dependencies:** M14–M18.
- **Role and source pointers:** Translates a general rank construction into an explicit low-memory circuit. [Resources](../science/resources.md), [worked example](WORKED_EXAMPLE.md).

### M20 — Put an arbitrary tester into normal form
- **Question:** What representation is broad enough to cover all allowed sequential testers?
- **Understanding target:** Purify the prior-independent input without losing track of the budget, refine the middle instrument by Kraus labels, and represent the remaining controls by branch-dependent isometries.
- **Dependencies:** M03, M06, M07, M09, M14.
- **Role and source pointers:** Opens the converse proof without assuming the construction is the best possible tester. [Sequential frontier](../science/sequential-frontier.md).

### M21 — Average the arbitrary two-call output
- **Question:** Where does the inverse correlation appear in a four-entry unitary average?
- **Understanding target:** Expand the arbitrary tester's branch output in basis indices; contrast independence with the four-entry Haar/design contraction when the second box is the adjoint.
- **Dependencies:** M12, M13, M20.
- **Role and source pointers:** Derive the project's key operator identity for correlated and independent output differences. [Sequential frontier](../science/sequential-frontier.md).

### M22 — Bound the positive part
- **Question:** How can an exact but complicated output difference give a simple distinguishability bound?
- **Understanding target:** Identify positive and negative semidefinite contributions, remove the subtracted positive terms for a valid upper bound on the trace of the positive part, and sum over flags.
- **Dependencies:** M02, M08, M21.
- **Role and source pointers:** Isolate the one coherent contraction that needs to be bounded. [Sequential frontier](../science/sequential-frontier.md).

### M23 — Bound the return and its subtraction together
- **Question:** Why must a branch with a large coherent return also have a large subtraction along the same direction?
- **Understanding target:** Flatten its normalized amplitudes across the memory cut. Apply trace-norm duality to the contraction and the trace/rank inequality to its leading submatrix. Use the effect column estimate to pay for interference.
- **Dependencies:** M14, M20–M22.
- **Role and source pointers:** Prove projection optimality for quantum storage in dimension three and higher. [Exact converse](../science/exact-converse.md#quantum-storage-in-dimension-at-least-three).

### M24 — Resolve the exceptions and recover the asymptotic law
- **Question:** When does storing a classical Bell label beat a projected echo?
- **Understanding target:** Purify sign choices on the second side to diagonalize the classical branch. Verify the diagonal allowance for dimensions at least three and evaluate both qubit widths. Divide the resulting optimum by the memory-to-probe dimension ratio.
- **Dependencies:** M18, M23.
- **Role and source pointers:** Complete the one-pair theorem for every retained dimension through probe width. [Classical storage](../science/exact-converse.md#when-only-a-classical-flag-survives) and [the qubit with memory](../science/exact-converse.md#a-qubit-with-one-qubit-of-memory).

### M25 — Prove an adaptive repeated-pair obstruction
- **Question:** Could a tester that stores quantum information between pairs evade the one-pair obstruction?
- **Understanding target:** Build a hybrid over independently refreshed pairs, compare one pair with common prior and common suffix, enforce the inner memory cut on every pair, and use trace-distance contractivity.
- **Dependencies:** M08, M13, M14, M24.
- **Role and source pointers:** Gives the lower bound on the number of pairs even for adaptive interpair coherent carry subject to the cuts. [Sample complexity](../science/sample-complexity.md).

### M26 — Prove a matching repeated test
- **Question:** Why need not repetition cost the inverse square of the one-pair gap?
- **Understanding target:** Estimate the variance of the rare return event in both hypotheses; threshold the empirical count midway between the means to control each conditional error.
- **Dependencies:** M04, M16–M18, M25.
- **Role and source pointers:** Obtain the matching upper scaling, exploiting variance rather than worst-case additive error. [Sample complexity](../science/sample-complexity.md), [worked example](WORKED_EXAMPLE.md).

### M27 — Audit ordinary oracle and implementation costs
- **Question:** How many queries and qubits does the theorem really charge, and what do exact designs buy?
- **Understanding target:** Count every attempt as two calls, substitute powers of two, distinguish persistent coherence from fresh workspace, and identify why a supplied hidden exact unitary 2-design suffices.
- **Dependencies:** M12, M14, M19, M25, M26.
- **Role and source pointers:** Separates the query-memory theorem from a gate-synthesis or state-preparation claim. [Resources](../science/resources.md).

### M28 — Compare strictly parallel access and full coherent memory
- **Question:** What changes if the tester cannot feed the first output into the second call, or is allowed a full probe plus idler?
- **Understanding target:** Trace the parallel average-channel/optimized-input reasoning and the entangled echo return test; examine the larger-memory likelihood-ratio bound and compare results in the appropriate models without overclaiming a finite-dimension ordering for every tester.
- **Dependencies:** M09, M10, M12, M13, M24.
- **Role and source pointers:** Places the sequential memory frontier between structurally different experiments and exposes the unrestricted endpoint. [Parallel and full-memory](../science/parallel-and-full-memory.md).

### M29 — Detect rare echoes with high confidence
- **Question:** Can coherent storage across pairs help when most apparent returns happen by chance?
- **Understanding target:** Calculate the two return probabilities and the crossover. Explain why decomposing two outputs into common states with different weights preserves the gap charge. Use the two positive pieces of the Haar identity to bound the affinity, including the nearly perfect regime.
- **Dependencies:** M12, M21–M28.
- **Role and source pointers:** Connect the repeated decision to the full quantum output. [Return test](../science/robustness.md), [adaptive converse](../science/confidence.md), [Watrous bridge](WATROUS_BRIDGE.md).

### M30 — Audit the whole claim
- **Question:** Can the result be reconstructed and its limits explained without relying on unproved assumptions?
- **Understanding target:** State the model, constructive protocol, arbitrary-tester converse, pair-complexity argument, benchmarks, resource assumptions, and finite-size/open questions; reproduce the four-dimensional calculation and identify what would invalidate the result. Compare the sister recurrence promise: explain why the same rank charge can be used but the fourth moment is different, and why the three-dimensional cut at dimension eight is not settled.
- **Dependencies:** M01–M29.
- **Role and source pointers:** Integrates the textbook toolkit and the project's distinct research contribution. [Model](../science/model.md), [sequential frontier](../science/sequential-frontier.md), [sample complexity](../science/sample-complexity.md), [parallel and full-memory](../science/parallel-and-full-memory.md), [robustness](../science/robustness.md), [resources](../science/resources.md), [worked example](WORKED_EXAMPLE.md). [Forward-only spectral recurrence](../science/recurrence-sister.md).
