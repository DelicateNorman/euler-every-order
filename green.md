# Elliptic inversion

Let $T_0$ be a Cartesian Hessian entry of the inverse Laplacian for zero Dirichlet data or zero Neumann data after deleting the mean. We claim
$$
                      N_p(T_0 f)\le C N_p(f).
$$
Both operators are bounded on $L^2$ by Poisson estimates. Also $T_0 1$ is constant (use $(|x|^2-1)/4$ or zero). The kernels off the diagonal have $x$ derivative bounded by $C|x-y|^{-3}$. Indeed in complex coordinates the scalar Green functions up to terms independent of $x$ are
$$
 \frac{\log|x-y|-\log|1-x\bar y|}{2\pi},
 \quad
 \frac{\log|x-y|+\log|1-x\bar y|-|x|^2/2}{2\pi}.
$$
For the second, the log radial derivatives sum to one on the circle. Use $|1-x\bar y|\ge |x-y|$ on the disk.

For $Q$ centered at $x$ of radius $r$, let $Q_j$ have radius $\min(2,2^j r)$ about $x$. Subtract $f_{Q_1}$ from the input, harmless for oscillations of the output. The part in $Q_1$ costs $C o_2(f;Q_1)$ in output oscillation on $Q$ by $L^2$ boundedness. For the part on $Q_{j+1}\setminus Q_j$, $j\ge1$, compare the output with its value at $x$ using the derivative estimate. The cost is at most
$$
 C2^{-j}m_1(f-f_{Q_1};Q_{j+1})
       \le C'2^{-j}\sum_{i=1}^{j+1} o_2(f;Q_i)
$$
by telescoping means. Divide by $\mu(r)$ and sum using $\mu(\min(2,2^i r))/\mu(r)\le 2^{i/4}$ (extend $\mu$ constantly above 2). This bounds the sharp function by $C\mathcal S_2 f$ as desired.
