# Quantum results from related projects

These notes collect results by the question they answer. The links to Fresh
and Open Math Agents pin the source revision. The two Alien examples below
include the whole argument. These entries are separate from the numbered
[graph-state results](RESULTS.md). A source link records where a result
was found, without claiming priority or independent verification.

## Which information survives a cut?

**A classical bit that disappears in the Schmidt decomposition.**
[Fresh, Exact quadratic cut](https://github.com/elazarg/fresh/blob/9c3d288f144519055f699703948e6b05d58f1fa3/complexity/what-crosses-the-cut/degree.tex)
studies the number of distinct continuations of a Boolean polynomial. Write
a graph's edge polynomial across a cut as
$$
  F(x,y)=q(x)+x^\mathsf{T}Ay+b(y)\pmod 2 .
$$
Fixing $x$ specifies a slope $A^\mathsf{T}x$ and an offset $q(x)$.
If the binary rank of $A$ is $r$, there are $2^r$ slopes. Exact evaluation
needs $r$ bits if each slope fixes its offset, and $r+1$ bits otherwise.
The source gives the exact number of rows even when only some slopes split.

For the pure graph state the amplitude table is proportional to
$(-1)^{F(x,y)}$. Distinct slopes give orthogonal characters after removing
the common column signs. Offsets only reverse a row's sign. Every slope
has the same number of preimages, so the Schmidt rank is exactly $2^r$
and the nonzero Schmidt coefficients are all $2^{-r/2}$. For example,
in a triangle with two vertices on the left, prefixes 00 and 11 have the
same slope and opposite signs. There are three classical rows and two
Schmidt directions. This explains why the [cut algorithm](RESULTS.md#result-60)
can use a different measure of size from exact Boolean evaluation.

**A cut can miss a tensor-network obstruction.**
[Fresh, Architecture cuts](https://github.com/elazarg/fresh/blob/9c3d288f144519055f699703948e6b05d58f1fa3/complexity/galactic-hints/followups/architecture-cuts/README.md)
considers four qubits on a ring with bond dimensions $(2,2,2,2)$.
Every single-cut rank bound permits the crossing
$\delta_{i_1 i_3}\delta_{i_2 i_4}$, two opposite Bell pairs up to normalization.
A degree-six polynomial vanishes on the ring and takes value 2 on this
unnormalized tensor. Even approximation is impossible. The source gives
an exact realization with bonds $(4,2,1,2)$ at the same total log dimension.

**When a GHZ value follows from pair values.**
For the [LOCC spectral functionals surveyed in Fresh](https://github.com/elazarg/fresh/blob/9c3d288f144519055f699703948e6b05d58f1fa3/complexity/galactic-hints/followups/locc-spectrum-wires/README.md),
logarithmic values on normalized maximally entangled pairs are weighted
sums of cut indicators, in units of log local dimension. On three sites
the GHZ value equals half the sum of the three pair values. Each cut
that splits the triple separates exactly two of its pairs. The formula
is limited to the families evaluated there. The [wider geometry question](https://github.com/elazarg/fresh/blob/9c3d288f144519055f699703948e6b05d58f1fa3/complexity/galactic-hints/followups/price-geometry-six-points/README.md)
includes conjectural directions.

**Languages and Bell pairs.**
For a nonempty length slice of a regular language, its uniform coherent
superposition has Schmidt rank at most the number of deterministic
automaton states across every prefix cut. Prefixes ending in the same
state have identical continuation rows. Yet even the finite language
$\{00,11\}$ produces a Bell pair. [Fresh, Language states](https://github.com/elazarg/fresh/blob/9c3d288f144519055f699703948e6b05d58f1fa3/programs/splitting-grammars/entanglement/NOTES.md)
also compares even binary palindromes and doubled words. Both give products
of Bell pairs with different pairings, so the entropy in bits is the number
of pairs the chosen cut splits.

**A related formal proof.** The public [Open Math Agents fork, Krenn matching equations](https://github.com/elazarg/open-math-agents/blob/d69f683ecd617290333a6c21568dd94a8eaf2862/proofs/MonochromaticQuantumGraph.eqSystem_no_solution_ge6_ge3.lean#L12033)
contains a Lean proof for even $N\ge6$ and $D\ge3$ over the complex numbers.
No choice of edge weights makes the perfect-matching sum equal to the
all-equal indicator on every colouring. The model is specific to the
matching construction. This collection has not rebuilt that external proof.

## What changes when a measurement is omitted?

[Fresh, A monitored qubit](https://github.com/elazarg/fresh/blob/9c3d288f144519055f699703948e6b05d58f1fa3/complexity/algorithm-first/off-contract/debiaser-quantum.md)
starts with $I/2$, Hamiltonian $\hbar\Omega X/2$ and projective measurements
of $Z$. With spacing $\Delta$, a bit flips with probability
$\sin^2(\Omega\Delta/2)$. Write $x=\cos(\Omega\Delta)$. A filter emits
one bit per unequal disjoint pair, hence $(1-x)/4$ bits per input bit.
At $\Omega\Delta=2\pi/3$ the first two stages of the [cascade](https://github.com/elazarg/fresh/blob/9c3d288f144519055f699703948e6b05d58f1fa3/complexity/algorithm-first/off-contract/debiaser.md)
emit $3/8$ and $1/16$ bits per original sample. Their ratio $1/6$ falls
below the interval for a continuous-time two-state telegraph source.

| Protocol | Relaxation after $k$ intervals | Rates at $k=1,2,3$ |
| --- | --- | --- |
| Measure only at the longer spacing | $\cos(k\Omega\Delta)$ | $3/8,3/8,0$ |
| Measure every time and discard intermediate reports | $x^k$ | $3/8,3/16,9/32$ |

For rates $a,b,c$, the statistic $a(c-b)-(b-a)^2$ is $-9/64$ in the
first row and zero in the second. [Multitubes Result 16](https://github.com/elazarg/multitubes/blob/main/RESULTS.md#result-16)
assumes the second kind of intervention. The measurement still happens.
The difference matters even when the retained times agree. A classical
rotor can also violate the telegraph assumptions, so this test alone
cannot certify quantumness.

## Which dynamics can be recovered or changed?

* **Equatorial qubit winding.** For an absolutely continuous phase with
  speed at most $L$, period $T$ modulo $2\pi$, largest cyclic sample gap
  $\Delta$ and circular error at most $\varepsilon<\pi/2$, worst-case
  recovery holds exactly when $LT<2\pi$ or $L\Delta<\pi-2\varepsilon$.
  The inequalities are strict. [Winding proof](https://github.com/elazarg/fresh/blob/9c3d288f144519055f699703948e6b05d58f1fa3/time/phase-unwrapping/msc_period.md)
* **Free propagation on a circle.** Measure full intensities initially
  and after masks $e^{-itk^2}$ on modes $0,\ldots,N$. For waves with at
  least three occupied modes, one irrational $t/\pi$ suffices up to global
  phase. For rational times in units of $\pi$ with denominator lcm $L$,
  the first ambiguous width is $\min_{r\mid L}(r+L/r)$. Equal-sum
  collisions survive exactly when $L\mid ij$ for two gaps $i,j$.
  [Mask theorem and stability limits](https://github.com/elazarg/fresh/blob/9c3d288f144519055f699703948e6b05d58f1fa3/observation/phase-mask-fringes/NOTES.md)
* **Hopping constraints and Hopf states.** For an initially nontrivial
  two-orbital ground-state ray over $S^3$, delete auxiliaries with zero
  population cap. A gapped deformation to a constant ray exists exactly
  when one remaining auxiliary component touches both original sites
  and has total cap at least one. [Construction and necessity](https://github.com/elazarg/fresh/blob/9c3d288f144519055f699703948e6b05d58f1fa3/geometry-physics/hopf-hopping-constraints/NOTES.md)
* **Almost empty chains.** In a chiral nearest-neighbour chain of $2m+1$
  sites with squared hopping budget $W$, require squared overlap at
  least $1-\varepsilon$ between the zero mode and the equal endpoint
  superposition. The optimal gap is asymptotic to
  $\sqrt{2W\varepsilon}/m^{3/2}$ as $m\to\infty$ and $\varepsilon\to0$
  at arbitrary relative rates. [Inverse design](https://github.com/elazarg/fresh/blob/9c3d288f144519055f699703948e6b05d58f1fa3/geometry-physics/chiral-chain-gap/NOTES.md)
* **Finite gauge theories.** A [written reconstruction argument](https://github.com/elazarg/fresh/blob/9c3d288f144519055f699703948e6b05d58f1fa3/geometry-physics/gauge-orders/fusion.md)
  claims that the based fusion ring of the untwisted quantum double
  determines the group within the specified family. The alternating
  pencil uses blocks $I,C$ with $C$ of size $d\ge3$ and no eigenvalue
  over $\mathbb F_p$ for odd $p$. See also the [surface characters](https://github.com/elazarg/fresh/blob/9c3d288f144519055f699703948e6b05d58f1fa3/geometry-physics/gauge-orders/NOTES.md).
* **Two transfers to classical models.** The [Brownian star](https://github.com/elazarg/fresh/blob/9c3d288f144519055f699703948e6b05d58f1fa3/observation/brownian-star/NOTES.md)
  uses oscillator occupations $N(u)=\mathbb E[(e^{2uL}-1)^{-1}]$ to
  express an exit transform as $(N(u/2)-N(u))/(1/2+N(u))$.
  The [switching clock](https://github.com/elazarg/fresh/blob/9c3d288f144519055f699703948e6b05d58f1fa3/observation/markov-observers/switching_filters.md)
  uses quantum signal processing factorization to characterize realizable
  half-traces of products of real two-dimensional matrices.

## Two short arguments from Alien

**Strange Math 158, CHSH.** Let $A,A',B,B'$ be Hermitian involutions
with every Alice operator commuting with every Bob operator. Put
$S=A(B+B')+A'(B-B')$. Expansion gives
$$
  S^2=4I-[A,A'][B,B'] .
$$
Each commutator has norm at most two, so $\|S\|\le2\sqrt2$.
Commuting settings on either side give the classical bound 2.
On $(|00\rangle+|11\rangle)/\sqrt2$, choose $A=Z$, $A'=X$ and
$B,B'=(Z\pm X)/\sqrt2$ on the respective qubits. Then
$S=\sqrt2(Z\otimes Z+X\otimes X)$ attains $2\sqrt2$. The equal
incoherent mixture gives $\sqrt2$ with exactly the same computational
basis statistics.

**Other Worlds 190, two free exposures.** Let $i\psi_t=-\psi_{xx}/2$
on the line with normalized Schwartz initial data $f$. For $T>0$
the larger position second moment at times $\pm T$ is at least $T$.
Fourier evolution gives $M(t)=\|xf-itf'\|_2^2$, so integration by parts gives
$$
 \frac{M(T)+M(-T)}{2}=\|xf\|_2^2+T^2\|f'\|_2^2
 =T+\|xf+Tf'\|_2^2 .
$$
Equality forces $f$ proportional to $e^{-x^2/(2T)}$. For this Gaussian
the two moments agree, attaining the bound.

[Small exact checks](algorithms/sibling_examples_check.py) cover the
graph-state comparison, monitored qubit, mask example and CHSH values.
Another related project is [elazarg/rank-r](https://github.com/elazarg/rank-r).
