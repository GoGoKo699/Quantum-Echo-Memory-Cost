# Learning the quantum echo memory-cost result

This route makes the project independently readable, from linear algebra to the memory-constrained two-call theorem. It is designed for a reader who knows basic undergraduate mathematics but may not yet know quantum information theory.

## Start here

1. Read [the problem and model](../science/model.md), paying particular attention to which systems are charged to the memory cut.
2. Use [the Watrous bridge](WATROUS_BRIDGE.md) to learn the necessary standard quantum-information language.
3. Work through [the 30 milestones](MILESTONES.md) in order; each identifies the question, understanding target, dependencies, and place in the scientific story.
4. Calculate [the worked four-dimensional example](WORKED_EXAMPLE.md) before reading the full upper-bound proof.

## The single textbook anchor

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. The author's [official book page](https://cs.uwaterloo.ca/~watrous/TQI/) supplies the author manuscript in individual chapters for personal use.

The textbook is the conceptual and mathematical foundation, not the source of the project's memory-cut theorem. The chapter-to-proof correspondence is made explicit in the bridge. The project papers and novelty discussion are separate from the textbook route.

## The research story

- [Model](../science/model.md): distinguish a hidden inverse pair from an independent pair, and define the memory cut precisely.
- [Sequential frontier](../science/sequential-frontier.md): derive two feasible protocols, then use the [exact converse](../science/exact-converse.md) to decide which one wins at each width.
- [Sample complexity](../science/sample-complexity.md): translate distinguishability into a charged number of pairs; account for adaptations across independent pairs.
- [Parallel and full-memory benchmarks](../science/parallel-and-full-memory.md): separate simultaneous access, cut-limited sequential access, and unrestricted coherent storage.
- [Rare inverse events](../science/robustness.md) and [coherent carry](../science/confidence.md) explain when background returns dominate and how to follow the state across trials.
- [Resources](../science/resources.md): understand what physical operations and oracle access actually cost.
- [Forward-only spectral recurrence](../science/recurrence-sister.md): apply the same coherent cut and block instruments to balanced second versus fourth roots of a single fixed hidden unitary; distinguish the new threshold proof from the original echo law.

The 30 milestones are project-defined, not a syllabus attributed to Watrous. They culminate in auditing exactly what the project proves, which larger memory widths remain open, and what its assumptions rule out.

## Exact echo advantage through partial dephasing

Write down the four possible pinching masks for two stored bits. How many coherent basis labels remain in each block? Average the return score only after optimizing for a fixed mask.

[Starting result](../science/sequential-frontier.md) · [Solution](../science/pinched-memory.md) · [Finite example](../verification/check_pinched_memory.py)
