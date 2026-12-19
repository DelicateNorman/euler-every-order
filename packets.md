# The allowed fields

At every $a\in\mathcal A_k$, write polar coordinates about $a$. Put in the main shells
$$
       \sum_{j=J/2}^{J}\Omega(e^{-j})\phi(e^jr)\cos(2\theta),
$$
where $0\le\phi\le1$ is smooth, compactly supported in $(1,2)$ and not identically zero. Allow also **one packet** at this center, any linear combination of the probes on p. 10 for this block, with sum of absolute coefficients at most one. Its support lies between $d$ and $4d$.

All individual main shells and all packets have pairwise disjoint supports. Within one center use $2/e<1$ and $4d<e^{-J}$. The whole generation at that center lies within $2e^{-J/2}$, far smaller than the level spacing. Descendant supports lie within $\ell_k+2e^{-J_{k+1}/2}<d/2$ of the center. All supports lie in $D'$ by taking $\tau$ large.

Each individual main shell or packet at scale $\rho=e^{-j}$ or $\rho=d$ has bounds
$$
         \|\cdot\|_\infty\le C\Omega(\rho),\qquad
         \|\nabla(\cdot)\|_\infty\le C\Omega(\rho)/\rho .
$$
For a packet this uses $(2n-1)/n\le2$. At distance $s$ combine the two estimates using $\Omega(\rho)\min(1,s/\rho)\le\Omega(s)$. Only two disjoint pieces can contribute to a difference. Thus every such field, including partial sums, has norm at most $C_*$ independent of $\tau$ and the choices. Every term has zero integral by its angular frequency. Any infinite sum converges uniformly since $\Omega(\rho)\to0$.

Write $F_k$ for all main shells through level $k$ and previously chosen packets through level $k-1$. It is smooth, has holes of radius $e^{-J}$ at all level-$k$ centers, and satisfies p. 5 with a common $C_0$, since $12J_{k-1}<J$.
