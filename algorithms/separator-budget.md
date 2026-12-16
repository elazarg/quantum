# Composing dephased states at one shared qubit

One scalar per shared qubit suffices for a forest of blocks.
The key step is to show why the partial transpose of the joined
state allows exactly the product of the two local capacities.

## A budget lemma

Give each vertex a nonnegative budget. A block accepts a set of
vectors of nonnegative expenditures, one coordinate per incident
vertex. Assume that increasing expenditures preserves acceptance
and that every nonempty one-coordinate section has a least element.
Accept globally if each block can be satisfied and no vertex overspends.

Root each incidence tree at a vertex. A vertex sends its parent
block the budget remaining after paying its child blocks. A block
gives its children their full remaining budgets and sends its parent
vertex the least payment still needed. Reject at an empty section
or an overdraft. The root need only pay its children.

**Lemma.** This decides feasibility. Indeed, a vertex can pay any
amount up to its residual to its parent, since child subtrees are
disjoint and the child minima are attained. At a block, using all
child residuals gives the lowest possible parent payment by
monotonicity, and the child witnesses can be used together. Induction
proves both statements. The [traversal](separator_budget.py) takes
linear overhead beyond the local calculations.

This is elementary tree dynamic programming. The substantive question
is whether the original problem really reduces to such expenditures.

## A one-qubit composition theorem

Take two sets of qubits meeting only at $p$. On each take arbitrary
nonvanishing complex amplitudes, multiply the amplitudes on consistent
bit strings, normalize and apply independent local Z dephasing.
Fix a bipartition of all sites, using its restriction on each piece.
Keep the coherences of the other sites fixed. The **capacity** of a
piece is the greatest coherence $x$ at $p$ for which its partial
transpose is positive semidefinite (PPT). Distinguish failure even
at zero from capacity zero.

**Theorem.** If either piece fails at zero the join is infeasible.
Otherwise its capacity is the product of the two capacities.
Consequently, if PPT suffices for separability across the cut in
each piece for all local coherences, the same holds in the join.
If it suffices for full separability in each, it does so in the join.

**Proof.** Ignore positive normalization constants. Order the partial
transpose by the bit at $p$, giving a matrix

$$
              M(x)=\begin{pmatrix}A&xB\\xB^*&C\end{pmatrix}.
$$

Its blocks are independent of $x$. At the join all three blocks
tensor separately, including when $p$ is transposed. This follows
entry by entry from the amplitude product and the independent noise.
The diagonal entries of $A,C$ are strictly positive, so a negative
eigenvalue in a diagonal block of a piece survives tensoring with a
positive eigenvalue in the other piece. This settles failure at zero.

Now $A,C$ are positive semidefinite. For $x>0$, positivity requires
$B$ to map into the support of $A$ and annihilate the kernel of $C$.
Indeed the quadratic form on a kernel vector and an arbitrary vector
in the opposite block cannot have a nonzero cross term. If either
condition fails, capacity is zero, and the violation persists in the
tensor product because the other $B$ is nonzero.

On the supports let $D=A^{-1/2}BC^{-1/2}$. Congruence reduces the
diagonal blocks to identities, so positivity is equivalent to
$x\|D\|_2\le1$, using the largest singular value. There is no hidden
truncation in this formula. For any fixed string $y$ on the other
sites, $|B_{yy}|^2=A_{yy}C_{yy}>0$ since those bits agree in the two
amplitudes and transposition can only exchange them. The bound
$|B_{yy}|\le\|D\|_2\sqrt{A_{yy}C_{yy}}$ gives $\|D\|_2\ge1$.
The capacities are therefore reciprocals of norms. Supports tensor
and largest singular values multiply, proving the product rule.

At any allowed coherence take both pieces at capacity. Project the
two copies of $p$ to one qubit by the local linear map
$|00\rangle\mapsto|0\rangle$, $|11\rangle\mapsto|1\rangle$,
$|01\rangle,|10\rangle\mapsto0$. The surviving entries multiply,
the new coherence is the product and normalization is possible
because the diagonal is positive. Apply additional local dephasing
as needed. At product zero the only allowed target is zero.
The map preserves separability across the cut, and it also preserves
full separability when both inputs have that property. $\square$

## Mixed blocks and the algorithm

The theorem applies repeatedly to a forest of blocks. In particular,
combine [arbitrary nonzero complex pair factors](forest-dephasing.md),
[controlled-Z even rings](ring-dephasing.md)
and [controlled-Z dominoes](domino-dephasing.md).
Use the consistent two-color cut, which exists by flipping the colors
of a newly attached block if needed. Nonvanishing single-site factors
are harmless invertible local filters commuting with dephasing.
Here PPT on that cut characterizes full separability. The general
product rule itself needs no graph structure inside a piece and makes
no unconditional separability assertion for an unknown piece.

In logarithms the budgets are $-\log t_i$, expenditures are minus
the logarithms of assigned coherences and the block conditions are
upward closed by local dephasing. The implementation stays in the
original coordinates. A positive target $t$ requires child capacity
product $c\ge t$ and sends $t/c$ to the parent block. A zero target
sends zero even if $c=0$. Each local maximum is attained by closedness.
The resulting test uses linearly many arithmetic operations in the
total sizes of these blocks.

There is a concrete limit to this correspondence. Four edges arranged
in a square do not form an incidence tree. Independent preparation
of those edges can fail even though the square itself is fully
separable, as at [uniform coherence one fifth](ring-dephasing.md).
The correct quantum block there is the whole square.

For more than one shared vertex the [token allocation profile](https://github.com/elazarg/multitubes/blob/main/Applications/Networks/algorithms/token-boundary.md)
and [partial-transpose profile](ppt-boundary.md)
use all nonempty subsets. Both can be recovered from boundary behavior.

## Formalization

These arguments are written proofs by Codex without Lean verification.
The matrix argument uses the standard [positive block matrix criterion](https://arxiv.org/pdf/quant-ph/0506196#page=21),
including the support reduction proved above. The composition result
requires a single shared qubit and multiplicatively compatible amplitudes.

## Checks

[The quantum solver](ring_dephasing.py)
uses exact rational arithmetic for controlled-Z blocks in `separable_cactus`.
`separable_mixed` also accepts complex pair interactions as triples
`(i,j,q)` with amplitude factor $q^{x_i x_j}$. It computes their
capacities in floating point. Its decisions close to a threshold
need independent verification. The dense check requires NumPy.

```sh
python3 -B algorithms/ring_dephasing_check.py
python3 -B algorithms/mixed_dephasing_check.py
```
