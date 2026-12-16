# Quantum

**When does a noisy graph state become a mixture of product states?**
Start every qubit in $|+\rangle$, apply a controlled-Z gate along every
edge and flip each qubit's phase independently with probability $p_i$.
For site $i$, each matrix element between strings differing there
acquires a factor $t_i=1-2p_i$.

For a **specified cut**, the answer is exact. The state is separable
across that cut if and only if its partial transpose there is positive
semidefinite (PPT). [Result 60](RESULTS.md#result-60) also gives an
algorithm in terms of the binary rank of the crossing edges.

For **full separability**, each qubit must be a separate factor in every
product in the mixture. On bipartite graphs, can we decide this by the
single partial transpose along the two colours? The unrestricted
question remains open. The decomposition for a cut can leave qubits on
one side entangled with each other.

## Where to start

* The [manuscript guide](RESEARCH.md#manuscripts) lists the
  fourteen Quantum papers in the shared Overleaf project. Start with
  `thermal-brief.tex` for the conjecture or `thermal-cut.tex` for the cut proof.
* [The results index](RESULTS.md) links individual claims to proofs and
  tests. It keeps the original result numbers. See also the
  [terminology](TERMINOLOGY.md) and [literature comparisons](PRIOR_ART.md).
* [Compression](RESULTS.md#result-193) explains how to replace a joint
  party of arbitrary size by at most one qubit per control.
* [Certification on trees](RESULTS.md#result-219) separates what one can
  infer with a trusted noise model from what the same measurements can
  establish against arbitrary separable sources.
* [Equatorial correlations](RESULTS.md#result-226) asks how closely a
  separable source orthogonal to a target can match its measurement data.
* [Three related open problems](algorithms/quantum-open-problems.md) concern
  stabilizer purity, entropy and white-noise robustness.
* [Results from related projects](SIBLINGS.md) connect measurement records,
  tensor networks, graph states and other quantum problems.

## Reproducing checks

See the [algorithm guide](algorithms/README.md) for a route through the proofs.
Run these examples from the repository root with Python 3.11 or later.
All three use the standard library.

```sh
python3 -B algorithms/equatorial_graph_check.py
python3 -B algorithms/equatorial_faces_check.py
python3 -B algorithms/sibling_examples_check.py
```

Each proof note gives the commands for its own checks. Some need NumPy,
SciPy, a C++20 compiler or graph enumeration tools such as nauty.
A finite check establishes only its stated range. The general arguments
are written proofs.

## Origin

The [original research tree](https://github.com/elazarg/multitubes/tree/c57bab0fc80779d6751ec22d3c1c5cc779f2ffb5/Applications/QuantumChannels/algorithms)
is preserved for citations. The imported commits record their original
revision under `Multitubes-revision`. The scalar [tree traversal](algorithms/separator_budget.py)
is a local copy of the [shared algorithm](https://github.com/elazarg/multitubes/blob/c57bab0fc80779d6751ec22d3c1c5cc779f2ffb5/Applications/Networks/algorithms/separator_budget.py).
The checks run independently of Multitubes. The [Lean channel transport
and detector work](https://github.com/elazarg/multitubes/tree/main/Applications/QuantumChannels)
continues there. See [LICENSE](LICENSE).
