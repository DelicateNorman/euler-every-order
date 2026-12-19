# Strain accumulates along every chain

At $a\in\mathcal A_k$ the direct part of (4) from its own main shells is
$$
             -i c_\phi\sum_{j=J/2}^{J}\Omega(e^{-j}),\qquad
             c_\phi=\tfrac12\int_1^2\phi(s)\,ds/s>0 .
$$
This follows by differentiating the conjugate of (3): the direct derivative has angular factor $-i e^{2i\theta}/(2\pi r^2)$. Each ancestor center has the same formula for its own main shells at that center, and the odd-frequency packet contributes zero there.

At level $i<k$, moving the evaluation from this ancestor to $a$ changes that direct integral by at most $C\ell_i/d_i$. Indeed, outside the empty radius $d_i$ about the ancestor the derivative of the strain kernel costs $C/r^3$ and $\ell_i<d_i/2$. The sum of these errors is bounded. At every level $i\le k$, all other centers together contribute at most
$$
      C M_i e^{-J_i} e^{J_i/2}\le C e^{-3J_i/10}
$$
by support area and separation from the ancestor. At level zero there are no others. The entire wall contribution is bounded by (3) on $D'$.

The selected shell indices through $J_k$ have positive lower density in prefixes ending at $h$ between $J_0$ and $J_k$: at least $h/(2\Lambda)$ have been selected by then, by the last completed block of shells. For nonincreasing weights summation by parts therefore gives
$$
 \sum_{i=0}^k\ \sum_{j=J_i/2}^{J_i}\Omega(e^{-j})
       \ge (S_{J_k}-1)/(2\Lambda)-J_0 .
$$
Since $S_n\to\infty$, for all sufficiently late blocks and every order in them,
$$
              |\beta(F_k;a)|\ge c_0 S_n\ge1.                  \tag{10}
$$
Here $c_0>0$ is independent of $\tau$ and all choices, though the starting block may depend on $\tau,\Omega$.
