# Finding a proof or a check

The [results index](../RESULTS.md) gives the hypotheses and proof status
for each result. Run commands in the notes from the repository root.

## How a two-qubit calculation grows into a graph algorithm

1. Start with [four display counts](forest-dephasing.md). Two choices of
   phase give opposite separability decisions. On a forest, eliminating
   leaves gives the exact answer for a specified phase choice.
2. A [ring](ring-dephasing.md) can stay separable beyond the limit of
   separate edge preparations. Treat it as a single block. The
   [shared-qubit formula](separator-budget.md) then lets us combine blocks.
   Sharing an edge requires a [different argument](fused-rings.md).
3. With several shared vertices the [terminal profile](ppt-boundary.md)
   records an entire table. Its logarithm has a [parity expansion](parity-profile.md).
   [Adaptive recovery](parity-recovery.md) exploits sparse tables of
   coefficients. [Precision bounds](parity-precision.md) address noisy input.
4. For a general graph distinguish [testing an individual cut](../RESULTS.md#result-60)
   from certifying full separability. The [integer certificates](squarefree.md)
   address the latter. The [compression theorem](../RESULTS.md#result-193)
   lets us keep a chosen set of qubits separate and treat the rest jointly.

## Other questions

* How can one sample a product decomposition on [parallel paths](../RESULTS.md#result-44)
  or [complete bipartite graphs](complete-bipartite.md)?
* How does the boundary respond to [arbitrary perturbations](local-separability.md)
  and [coherent phase errors](phase-response.md)?
* What can [equatorial measurements](equatorial-graph.md) certify when the
  noise model is unknown?
* Which arguments transfer to [stabilizer purity, graph-diagonal entropy
  and robustness](quantum-open-problems.md)?
