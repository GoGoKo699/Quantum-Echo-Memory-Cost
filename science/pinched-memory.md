# Exact echo advantage through partial dephasing

[Overview](../README.md) · [Starting result](sequential-frontier.md) · [Finite check](../verification/check_pinched_memory.py)

Use the [fresh inverse-versus-independent experiment](model.md) at d ≥ 3. The retained register has r = 2^k ≤ d levels. After encoding it undergoes complete computational-basis dephasing on a random subset J of its qubits. The distribution is independent of the tester and hidden gates. It may correlate errors arbitrarily across qubits. Classical side records are free.

The largest difference in acceptance probabilities is

    E[(d r 2^(−|J|) − 1)/(d(d+1))].

No erasure flags are needed. In particular if each qubit is independently dephased with probability p, the effective dimension in this formula is (2−p)^k. A completely dephased qubit still carries a basis label. Replacing it by a maximally mixed state is a different experiment.

## A bound with a revealed subset

Supply J and the measured basis values to the receiver. The channel can then be simulated by measuring those positions before the gap, retaining their values classically and passing only r/2^|J| coherent levels. Restore the measured qubits after the gap. The [exact ideal converse](exact-converse.md) applies conditionally for every subset, allowing all possible input entanglement. Averaging proves the bound. The exceptional classical qubit case is excluded by d ≥ 3.

## A single tester for every subset

Prepare a fixed basis vector, apply the first gate, then use the [cyclic compression](sequential-frontier.md) onto a window of r consecutive basis positions. Label each offset in the window by its k-bit binary expansion. The Kraus map for each window is the relabelled projection divided by √r. Each coordinate occurs in r windows, so the instrument is normalized. Retain the window start classically and the offset coherently. After storage undo the relabelling, send the result through the second gate and test for the original basis vector.

For a fixed subset the pinching splits each window into 2^|J| coordinate projectors of rank a = r/2^|J|. No branch-dependent decoding is needed. If ψ is the first output and Q one such projector, its unconditional contribution to true return is the square of the mass of ψ in Q divided by r. Haar averaging gives a(a+1)/(d(d+1)r) by the symmetric two-copy moment. There are d r/a such projectors, giving (a+1)/(d+1). The independent return is 1/d. Subtracting proves equality for every J and hence for every mixture.

This resolves the one-pair decision with interrupted coherence. It does not optimize a repeated experiment with memory noise correlated between different pairs.
