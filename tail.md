# No later change erases a block

Repeat the construction on each subsequent block. Each new $F_k$ includes the previous choices. Because (10) is uniform in those choices, the procedure continues indefinitely. The limit $g_\infty$ exists uniformly, has zero integral and $\|g_\infty\|_\Omega\le C_*$ by p. 12.

Fix any sufficiently late $k$, with $J=J_k$. The set where $g_\infty-g_k$ is nonzero has area at most
$$
       \sum_{i>k}4\pi M_i e^{-J_i}
                  \le C e^{-(4/5)\Lambda J}.
$$
Indeed the points of nonzero difference lie in the indicated union of disks. Thus $\|g_\infty-g_k\|_8\le C e^{-\Lambda J/10}$. By (14) the error at each order of this block, uniformly over labels, is at most $C e^{J-\Lambda J/10} S_n^n$.

Every point $a\in E$ is within $\ell_k$ of its level-$k$ center $b$. By (13),
$$
 |P_n(g_k;a)-P_n(g_k;b)|\le e^J\ell_k^{3/4} S_n^n
                              = e^{-95J}S_n^n .
$$
Both errors combined are smaller than half of (16). It follows that
$$
        |P_n(g_\infty;a)|\ge e^{-56J}S_n^n
              \qquad(a\in E,\ N_k\le n<N_{k+1}).
$$
In particular we are free to pass to the final datum at **increasing** orders: uniform convergence alone would not justify this.

Finally take $g=g_\infty/\max(1,C_*)$. By degree-$n$ homogeneity and $J=\tau N_k\le\tau n$, the lower constant $e^{-56\tau}/\max(1,C_*)$ works for every sufficiently large order at every $a\in E$. The other direction follows directly from (13).
