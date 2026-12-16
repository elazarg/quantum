"""Small exact checks for the examples in SIBLINGS.md."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import lcm


def binary_rank(rows):
    pivots = {}
    for row in rows:
        while row:
            bit = row.bit_length()
            if bit not in pivots:
                pivots[bit] = row
                break
            row ^= pivots[bit]
    return len(pivots)


def check_graphs():
    # All labelled graphs through five sites, all prefix cuts.
    # Relabelling makes every bipartition a prefix cut.
    total = 0
    for n in range(2, 6):
        pairs = list(combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            edges = [(i, j) for k, (i, j) in enumerate(pairs) if mask >> k & 1]
            signs = [(-1) ** sum((z >> i) & (z >> j) & 1 for i, j in edges)
                     for z in range(1 << n)]
            for k in range(1, n):
                r = binary_rank(sum(1 << j for i, j in edges if i == a and j >= k)
                                for a in range(k))
                rows = set()
                directions = Counter()
                for x in range(1 << k):
                    row = tuple(signs[x::1 << k])
                    rows.add(row)
                    directions[tuple(row[0] * v for v in row)] += 1
                assert len(directions) == 1 << r
                assert set(directions.values()) == {1 << (k - r)}
                assert all(sum(x * y for x, y in zip(a, b)) == 0
                           for a, b in combinations(directions, 2))
                assert (len(rows) - 1).bit_length() in {r, r + 1}
                if n == 3 and len(edges) == 3 and k == 2:
                    assert (len(rows), len(directions)) == (3, 2)
                total += 1
    print(f"Checked {total} graph cuts")


def check_cadences():
    x = Q(-1, 2)
    physical = [1, x]
    for _ in range(2):
        physical.append(2 * x * physical[-1] - physical[-2])
    for eigenvalues, expected in [(physical[1:], Q(-9, 64)), ([x, x*x, x**3], 0)]:
        a, b, c = [(1 - y) / 4 for y in eigenvalues]
        assert a * (c - b) - (b - a) ** 2 == expected
    assert (1 + x) / (2 * (2 + x)) == Q(1, 6)


def check_masks():
    denominators = [5, 7, 8, 9]
    period = lcm(*denominators)
    first = min(r + period // r for r in range(1, period + 1) if period % r == 0)
    assert first == 101
    assert first == min(i + j for i in range(1, first) for j in range(1, first)
                        if all(i * j % d == 0 for d in denominators))


def check_chsh():
    # S / sqrt(2) = ZZ + XX. Compare Bell and dephased expectations.
    def apply(v):
        return tuple(sign * v[i] + v[3 - i] for i, sign in enumerate((1, -1, -1, 1)))

    bell = (1, 0, 0, 1)
    assert apply(bell) == (2, 0, 0, 2)
    assert (apply((1, 0, 0, 0))[0] + apply((0, 0, 0, 1))[3]) == 2


if __name__ == "__main__":
    check_graphs()
    check_cadences()
    check_masks()
    check_chsh()
    print("Checked cadence, mask and CHSH examples")
