"""Mutation controls and a solid-body rotation check."""

import json
from pathlib import Path
from math import factorial
from check import verify, Reject, x, y, jets, Q, zero

cert = json.loads(Path(__file__).with_name("sample.json").read_text())
bad = [
    ("orders", dict(orders=[0, 1])),
    ("orders", dict(orders=[2, 1])),
    ("orders", dict(orders=[True, 1])),
    ("orders", dict(orders=[1, 1.0])),
    ("radius", dict(radius=[-1, 8])),
    ("radius", dict(radius=[1, 0])),
    ("outside", dict(radius=[1, 3])),
    ("ratio", dict(ratio=[0, 1])),
    ("ratio", dict(ratio=[1, 0])),
    ("fields", dict(accept=True)),
    ("term", dict(terms=[[1, 0, 1, 0]])),
    ("term", dict(terms=[[1, -1, 1, 4]])),
    ("norm", dict(terms=[[1, 0, 1, 2]])),
    ("threshold 1", dict(terms=[[1, 0, 1, 3], [1, 0, -1, 3]], orders=[1, 1])),
    ("threshold 1", dict(radius=[1, 4], orders=[1, 1])),
    ("threshold 5", dict(ratio=[1, 130], orders=[1, 6])),
    ("threshold 10", dict(radius=[1, 40], orders=[1, 20])),
    ("threshold 20", dict(radius=[1, 40], orders=[20, 20])),
]
for msg, p in bad:
    try:
        verify(cert | p)
    except Reject as ex:
        assert str(ex) == msg, (msg, p, ex)
    else:
        raise AssertionError(p)
print("rejections by expected cause", len(bad))
assert verify(cert | dict(radius=[0, 1], orders=[5, 5]))["finite_orders"] == [5, 5]
for k, (u, v) in enumerate(jets(1 + zero, 12)):
    a, b = [(x, y), (-y, x), (-x, -y), (y, -x)][k % 4]
    d = 2**k * factorial(k)
    assert d * u == a and d * v == b
print("point accepted; exact unit-curl rotation through 12")
