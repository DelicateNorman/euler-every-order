"""Sufficient finite block certificate for PC-90390. Python-flint, exact rationals.
Adapted from the authors' #3390 one-order SymPy verifier, now with spatial bounds.
"""

import json, sys
from pathlib import Path
from flint import fmpq_mpoly_ctx, fmpq as Q

ring = fmpq_mpoly_ctx.get(["x", "y"])
x, y = ring.gens()
zero = 0 * x
wall = x * x + y * y - 1


class Reject(ValueError):
    pass


def need(ok, s):
    if not ok:
        raise Reject(s)


def dx(f):
    return f.derivative(0)


def dy(f):
    return f.derivative(1)


def inverse(f):
    p = zero
    while not f.is_zero():
        g = f.integral(0).integral(0)
        p += g
        f = -dy(dy(g))
    return p


def lift(f):
    r = f % wall
    a, b = 1 + zero, zero
    modes = []
    for k in range(1, r.total_degree() + 1):
        a, b = y * a - x * b, x * a + y * b
        modes.append((k, a, b))
    ans = zero
    for k, a, b in reversed(modes):
        c = r.to_dict()
        d = (c.get((0, k), 0) * a + c.get((1, k - 1), 0) * b) / 2 ** (k - 1)
        ans += d / k
        r -= d % wall
    need(r.is_zero(), "incompatible trace")
    return ans


def jets(f, n):
    arr = [(x, y)]
    for k in range(1, n + 1):
        div, curl, g = zero, (f if k == 1 else zero), zero
        for j in range(1, k):
            u, v = arr[k - j]
            w, z = arr[j]
            div -= dx(u) * dy(z) - dx(v) * dy(w)
            curl -= Q(j, k) * (
                dy(u) * dx(w) - dx(u) * dy(w) + dy(v) * dx(z) - dx(v) * dy(z)
            )
            g -= (u * w + v * z) / 2
        p, q = inverse(div), inverse(curl)
        a, b = dx(p) - dy(q), dy(p) + dx(q)
        h = lift(g - x * a - y * b)
        a, b = a + dx(h), b + dy(h)
        need(dx(a) + dy(b) == div and dx(b) - dy(a) == curl, "div or curl")
        need(((x * a + y * b - g) % wall).is_zero(), "circle")
        arr.append((a, b))
    return arr


def size(f):
    coeff = f.to_dict()
    A = sum(map(abs, coeff.values()), Q(0))
    B = sum(((i + j) * abs(c) for (i, j), c in coeff.items()), Q(0))
    if B <= A:
        return A + 2 * B
    k = 0
    while 2**k * A < B:
        k += 1
    return A * (3 + 2 * k)


def component(f, h):
    c = f.compose(x + Q(1, 2), y + Q(1, 4)).to_dict()
    v = abs(c.pop((0, 0), Q(0)))
    return max(Q(0), v - sum(abs(u) * h ** (i + j) for (i, j), u in c.items()))


def verify(cert):
    need(
        type(cert) == dict and set(cert) == {"terms", "orders", "radius", "ratio"},
        "fields",
    )

    def row(q, n):
        return type(q) == list and len(q) == n and all(type(i) == int for i in q)

    for k in ["orders", "radius", "ratio"]:
        need(row(cert[k], 2), k)
    start, end = cert["orders"]
    need(1 <= start <= end, "orders")
    need(min(cert["ratio"]) > 0, "ratio")
    a, b = cert["radius"]
    need(a >= 0 and b > 0, "radius")
    h = Q(a, b)
    need((Q(1, 2) + h) ** 2 + (Q(1, 4) + h) ** 2 < 1, "outside")
    q = Q(*cert["ratio"])
    need(type(cert["terms"]) == list and cert["terms"], "terms")
    f = zero
    for v in cert["terms"]:
        need(row(v, 4) and min(v[:2]) >= 0 and v[-1] > 0, "term")
        i, j, a, b = v
        f += Q(a, b) * x**i * y**j
    need(size(f) <= 1, "norm")
    series = jets(f, end)
    for k in range(start, end + 1):
        sq = sum(component(u, h) ** 2 for u in series[k])
        need(sq >= (q * (1 + (k - 1).bit_length())) ** (2 * k), "threshold " + str(k))
    return dict(
        finite_orders=[start, end],
        half_side=str(h),
        ratio=str(q),
        norm_bound=str(size(f)),
    )


if __name__ == "__main__":
    try:
        need(len(sys.argv) == 2, "one input file")
        print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text()))))
    except (ValueError, OSError) as ex:
        print(json.dumps(dict(finite_orders=False, reason=str(ex))))
        sys.exit(1)
