"""Exact checks of scale margins, prefix cuts and the affine grid lemma."""

from fractions import Fraction as Q
from itertools import product

# log(2) = 2 atanh(1/3); after the first term use a geometric majorant.
lo = Q(2, 3)
hi = lo + Q(2, 3**4) / (1 - Q(1, 9))
assert Q(1, 2) < lo < hi < Q(7, 10)


def margins(L=4096, T=4096, span=128, depth=12, step=28, dim=Q(1, 1024)):
    sep = Q(span, L) + hi / 4
    count = hi * L / (4 * (L - 1))
    slope = step + 1 + 25
    return dict(
        blocks=L <= T and T % 4 == 0,
        spacing=sep < Q(1, 4),
        population=count < Q(1, 5),
        frostman=span * dim < lo / 4,
        inner=span > depth and L > 2 * depth,
        exterior=1 - count - 2 * sep > Q(3, 10),
        extrapolation=depth - 1 - 4 > 6,
        radial=2 * depth <= 24,
        direction=slope <= 54,
        strip=Q(109, 2) - slope > Q(1, 4),
        remainder=2 * step - 1 >= 55,
        displacement=Q(3, 4) * span - 1 > 56,
        area=(1 - count) * L / 8 - 1 > 56,
    )


assert all(margins().values())
for p, reason in [
    (dict(L=512), "spacing"),
    (dict(T=4095), "blocks"),
    (dict(span=72), "displacement"),
    (dict(depth=10), "extrapolation"),
    (dict(step=27), "remainder"),
    (dict(step=29), "direction"),
    (dict(dim=Q(1, 256)), "frostman"),
]:
    assert not margins(**p)[reason]
print("strict and weak exponent comparisons", len(margins()), "mutations", 7)

L = 4096
cases = 0
for tau in (4096, 4100, 10**6):
    ends = [tau * L**k for k in range(10)]
    # Selected count minus the target is affine between changes of slope.
    cuts = {tau}
    for j in ends:
        for x in [j // 2, j]:
            cuts.update([x - 1, x, x + 1])
    for h in sorted(c for c in cuts if tau <= c <= ends[-1]):
        mass = sum(max(0, min(j, h) - j // 2 + 1) for j in ends)
        assert mass * 2 * L >= h
        cases += 1
    # Just before the new shells: the latest shell family alone gives nothing.
    assert sum(i // 2 + 1 for i in ends[:-1]) > 0 and ends[-2] < ends[-1] // 2 - 1
print("prefix extrema and neighbors", cases)


# Tiny grids with vector slopes and strong cross-coupling, including equality of centers.
def test(m, R):
    g = range(4 * m)
    nbad = 0
    for t in product(g, repeat=m):
        count = 0
        for j in range(m):
            a = t[j] - t[j - 1]
            b = t[j] - t[(j + 1) % m]
            count += a * a + b * b < R * R
        nbad += bool(count)
    return nbad, (4 * m) ** m


for m in [2, 3, 4]:
    a, b = test(m, Q(1, 2))
    assert 0 < a <= b // 4
a, b = test(3, 5)
assert a > b // 4
print("coupled grids 2,3,4; oversized slab exceeds union budget")
