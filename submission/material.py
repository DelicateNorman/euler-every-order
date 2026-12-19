"""Independent transport recurrence for the sample; compare every spatial coefficient."""

from flint import fmpq_mpoly_ctx as ctx, fmpq as Q
from math import comb

ring = ctx.get(["z", "w"])
Z, W = ring.gens()
O = 0 * Z


def speed(f):
    # Dirichlet inverse on z^a w^b, with a harmonic correction on zw=1.
    h = O
    for (a, b), c in f.to_dict().items():
        l = min(a, b)
        h += (
            c
            * (Z ** (a + 1) * W ** (b + 1) - Z ** (a - l) * W ** (b - l))
            / (4 * (a + 1) * (b + 1))
        )
    assert 4 * h.derivative(0).derivative(1) == f
    trace = {}
    for (a, b), c in h.to_dict().items():
        trace[a - b] = trace.get(a - b, 0) + c
    assert not any(trace.values())
    return 2 * h.derivative(1), -2 * h.derivative(0)


def adv(v, f):
    return v[0] * f.derivative(0) + v[1] * f.derivative(1)


def material(n, sign=1):
    curl = [(Z + W) / 6]
    vel = []
    for k in range(n):
        vel.append(speed(curl[k]))
        if k < n - 1:
            curl.append(
                -sign * sum(adv(vel[j], curl[k - j]) for j in range(k + 1)) / (k + 1)
            )
    R = [Z] + [O] * n
    for k in range(1, n + 1):
        R = [
            ((j + 1) * R[j + 1] + sum(adv(vel[i], R[j - i]) for i in range(j + 1))) / k
            for j in range(n - k + 1)
        ]
        yield R[0]


def cartesian(k, f):
    # i^k z^a w^b with z=x+iy, w=x-iy.
    out = [{}, {}]
    for (a, b), c in f.to_dict().items():
        for i in range(a + 1):
            for j in range(b + 1):
                comp = (k + i + j) % 2
                key = a + b - i - j, i + j
                sign = (-1) ** ((k + i + j) // 2 + j)
                v = out[comp]
                v[key] = v.get(key, 0) + sign * comb(a, i) * comb(b, j) * c
    return [{k: v for k, v in u.items() if v} for u in out]


if __name__ == "__main__":
    import check

    N = 32
    uv = check.jets(check.x / 3, N)
    terms = 0
    for n, f in enumerate(material(N), 1):
        got = cartesian(n, f)
        direct = [z.to_dict() for z in uv[n]]
        assert got == direct, n
        terms += sum(map(len, got))
    wrong = list(material(3, sign=-1))
    assert cartesian(2, wrong[1]) != [z.to_dict() for z in uv[2]]
    print(
        "matched all spatial coefficients through",
        N,
        "nonzero",
        terms,
        "reversed advection rejected",
    )
