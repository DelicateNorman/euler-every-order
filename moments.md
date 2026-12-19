# Summing the scales

The preimage of a disk ball of radius $r$ fits in a square inside the original square with side comparable to $r$, by the Lipschitz inverse. Its image lies in an enlarged concentric ball. Each dyadic descendant of side $h$ maps into a disk ball about any of its image points of radius at most $Ch$ and comparable area. Comparison with that ball mean bounds $v^\#$ on the initial square by $C\mu(r)\mathcal S_2f$ in corresponding coordinates. Here we use the doubling bound on $\mu$, with all radii capped at 2.

Apply p. 15 at $b=4$ on the initial square and compare to the given ball by area ratios. This gives
$$
 \mathcal S_4f\le C\{\mathcal M[(\mathcal S_2 f)^4]\}^{1/4}
$$
with the disk maximal operator. Its norm on $L^{p/4}$ is uniformly bounded since $p/4\ge2$ (equivalently extend by zero and use comparable areas). This proves the first part of (11).

For the second, descend on the whole square to depth $k=\lceil p\rceil$. The jump in means from depth $j$ to $j+1$ is bounded pointwise on each child by $C\mu(2^{-j})\mathcal S_2 f$, by the same comparison. At depth $k$, p. 15 with $b=p$ bounds the remaining $L^p$ error on summing over final cells by
$$
                 C p\,\mu(2^{-k})\|\mathcal S_2f\|_p .
$$
This costs at most $C B(p)\|\mathcal S_2 f\|_p$ since $\mu$ is nondecreasing and $k\ge p$. Add the jumps and the initial mean to obtain (11). Applying the argument at exponent 8 also gives
$$
       \|f\|_8\le C N_p(f)/B(p)
$$
because $B(8)$ is bounded and the measure is normalized.
