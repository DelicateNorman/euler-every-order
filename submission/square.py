"""Second spatial bound for x/3: tensor Bernstein hull, from the transport jets."""

from math import comb
from flint import fmpq_mat as Mat
from material import material, cartesian, Q


def powers(d, lo, hi):
    # Each row i polarizes x^j over i right and d-i left endpoints.
    return Mat(
        [
            [
                sum(
                    comb(i, l) * comb(d - i, j - l) * hi**l * lo ** (j - l)
                    for l in range(j + 1)
                )
                / comb(d, j)
                for j in range(d + 1)
            ]
            for i in range(d + 1)
        ]
    )


def hull(pair, h):
    d = max(i + j for v in pair for i, j in v)
    a, b = Q(1, 2), Q(1, 4)
    L = powers(d, a - h, a + h)
    R = powers(d, b - h, b + h).transpose()
    ans = []
    for v in pair:
        A = Mat(d + 1, d + 1)
        for (i, j), c in v.items():
            A[i, j] = c
        M = L * A * R
        c = sum(z * a**i * b**j for (i, j), z in v.items())
        check = sum(
            comb(d, i) * comb(d, j) * M[i, j]
            for i in range(d + 1)
            for j in range(d + 1)
        )
        assert check == c * 4**d
        ans.append((c, M))
    (u, A), (v, B) = ans
    proj = u * A + v * B
    return min(proj.entries()), u * u + v * v


def failures(polys, h, q):
    failed = []
    for n, poly in enumerate(polys, 1):
        low, den = hull(poly, h)
        L = 1
        while 2 ** (L - 1) < n:
            L += 1
        if low <= 0 or low * low < den * (q * L) ** (2 * n):
            failed.append(n)
    return failed


if __name__ == "__main__":
    p = [cartesian(n, u) for n, u in enumerate(material(32), 1)]
    q = Q(3, 400)
    for h in [Q(1, 100), Q(1, 40)]:
        assert (Q(1, 2) + h) ** 2 + (Q(1, 4) + h) ** 2 < 1
        assert not failures(p, h, q)
        print(
            "certified by Bernstein projection: half-side", h, "orders 1..32 ratio", q
        )
    assert 1 in failures(p[:1], Q(1, 4), q)
    print("stationary point control excluded")
