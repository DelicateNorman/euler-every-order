# A regularized response kernel

For each $r,\theta$ solve first for a scalar $H$ on $A$, then for a vector $W$:
$$
\begin{aligned}
 H_t(b)=-L(t,b)\cdot\bigg(&rK(X(t,b),Q_r)\\
 &+\int_A K(X(t,b),X(t,b'))H(b')\,db'\bigg),\\
 W_t={}&D_qU(t,Q_0) W+rK(Q_0,Q_r)\\
 &+\int_A K(Q_0,X(t,b')) H(b')\,db' .
\end{aligned} \tag{5}
$$
Both initial values are zero; dot products are bilinear. Here $H,W$ are responses **multiplied by $r$**. By superposition in the equations of p. 7, for real tests
$$
 DP_n(F;a)[h]=\int_0^{R/8}\int_0^{2\pi}
       [t^n]W(t,r,\theta)\ h(a+r e_\theta)\,d\theta\,dr . \tag{6}
$$
Indeed $r$ absorbs the polar Jacobian. Integrating (5) with this weight $h\,d\theta\,dr$ gives the equations for $G,B$, whose Taylor coefficients are unique by recursion.

On $|r|<R/8$, $|t|\le T$, the direct forcing of the $H$ equation is bounded by $C/R$ including $L$. Its integral operator on bounded functions has norm $\le C/R$, since $|L|\le C/R$ and the kernel is dominated by $C/|b-b'|$. The direct term $rK(Q_0,Q_r)$ extends holomorphically across zero, uniformly bounded by p. 6; the last operator in (5) costs at most $C/R$. Picard iteration thus gives holomorphic responses with $|H|+|W|\le C$ uniformly. Indeed $T/R^2$ is small; dominated integration or uniform convergence of iterations justifies parameter holomorphy. Consequently $[t^n]W$ is bounded by $C T^{-n}$ throughout this radius disk.
