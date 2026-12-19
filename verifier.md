# Finite block and square certificate

This is a supplementary sufficient test, **not** an official checker. It checks one polynomial and a finite range of orders for the exact normalization of PC-90390. It never decides the limiting assertion. Use the [recorded commands](check_output.txt) with Python 3 and python-flint 0.9.0; run the diagnostics with assertions enabled. Use locally prepared, modest inputs: arbitrary orders and degrees can be costly.

### General test

[check.py](submission/check.py) takes one JSON file such as [sample.json](submission/sample.json). Integers only within the lists. The input object has these four fields:

- **terms:** nonempty list of rows $[i,j,a,b]$ representing $(a/b)x^iy^j$, nonnegative powers, positive denominator. Terms are added.
- **orders:** first and last positive order inclusive.
- **radius:** numerator and positive denominator of a nonnegative half-side $h$. The closed axis-parallel square centered on $(1/2,1/4)$ must be strictly inside the disk.
- **ratio:** positive numerator and denominator of $q$.

A success line reports the range, half-side, ratio and sufficient norm bound. It proves that norm at most one and $|P_n|\ge(q L_n)^n$ everywhere on this square for these orders. Failure to certify, including malformed data, is not a counterexample. The order check uses $L_n=1+\mathrm{bitlength}(n-1)$ including $n=1$.

Write $A$ for the sum of absolute polynomial coefficients and $B$ for the corresponding degree-weighted sum. The vorticity difference over distance $r$ is at most $\min(2A,Br)$ by convexity and the gradient bound. Since $r(1+\log(2/r))$ increases on $(0,2]$, the norm is at most $A+2B$ if $B\le A$. Otherwise split at $2A/B$ to get $A(3+2\log(B/A))$, at most $A(3+2k)$ when $2^k A\ge B$. The sample $x/3$ has norm exactly one by the endpoints of a horizontal diameter.

For (2), a polynomial Laplacian inverse integrates twice in $x$, then cancels the unwanted second derivative in $y$ by iteration, which terminates as the $y$ degree falls. Take a gradient plus a rotated gradient. To repair the remaining wall trace, reduce modulo $x^2+y^2-1$ with leading monomial $x^2$. The real and imaginary parts of $(y+ix)^k$ reduce to leading terms $2^{k-1}y^k,2^{k-1}xy^{k-1}$ respectively for $k\ge1$ by parity and the binomial formula. Remove them in descending order, adding these harmonics divided by $k$ with the matching coefficients to the Neumann potential. A remaining constant causes rejection. Recheck the full divergence, curl and wall identities. Uniqueness gives the actual jets. After centering, subtract the sum of absolute nonconstant terms at half-side $h$ from the absolute constant in each component, truncate below at zero, then compare sums of squares.

### Independent reconstruction and spatial bound

[material.py](submission/material.py) uses $z=x+iy,w=x-iy$, $s=it$, and transport in Eulerian coordinates. The inverse for a monomial $z^a w^b$ is
$$
  \frac{z^{a+1}w^{b+1}-z^{a-l}w^{b-l}}{4(a+1)(b+1)},\qquad l=\min(a,b).
$$
It vanishes on $zw=1$ and has the required $4\partial_z\partial_w$ derivative. The two velocities in $s$ are $(2\psi_w,-2\psi_z)$. Recursively solve for the transported curl, then apply $\partial_s+v\cdot\nabla$ successively to $z$, dividing by the step number. Multiplying the order-$n$ answer by $i^n$ and expanding back gives both Cartesian components. All spatial coefficients agree, whereas reversing the transport sign already changes the second order.

[square.py](submission/square.py) uses these transport jets without the Cartesian jet solver. In each coordinate use Bernstein basis of degree $d$ on the interval $[l,h']$, where $d$ is the maximum total degree in either component. The coefficient at index $i$ for the power $x^j$ is
$$
 \frac1{\binom d j}\sum_{k=0}^j\binom i k\binom{d-i}{j-k}(h')^k l^{j-k}.
$$
Indeed take $d$ independent two-point draws with probability $t$ of the right endpoint. The expected product of the first $j$ is $((1-t)l+th')^j$; conditioning on the number $i$ of right outcomes gives the formula. Use both coordinates, test the center identity, and take the dot product of every vector coefficient with the center vector $v=P_n(a_*)$. If the minimum is positive and its square is at least $|v|^2(qL_n)^{2n}$, nonnegativity and partition of unity give the claim by Cauchy–Schwarz.

Both methods certify $x/3$ through order 32 on the square of half-side $1/100$ at $q=3/400$. Bernstein projection also certifies $1/40$ where the first test misses orders 10 and 20, among others. The larger trial $1/32$ was inconclusive by projection at 17 and 18. At half-side $1/4$ there is an actual obstruction at order one: $\psi=x(x^2+y^2-1)/24$ has zero gradient at $(1/\sqrt3,0)$ in that square. [Controls](submission/controls.py) also test an exact solid rotation, a zero input by cancellation and bad fields, orders, ratios, norm and geometry. This smooth sample is not the datum of (1).
