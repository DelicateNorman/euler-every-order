# Finite jets and their two bounds

Write $Y_n=P_n(f;\cdot)$ and $Y_0(x)=x$. For smooth data use $\det DX=1$, $\operatorname{curl}((DX)^TX_t)=f$ and $|X|^2=1$ on the circle. The middle identity follows by differentiating in time: the derivative of the one-form is exact by Euler's equation. Equating coefficients, with all sums over positive $i+j=n$, gives
$$
\begin{aligned}
 \operatorname{div}Y_n&=-\sum\det(\partial_1Y_i,\partial_2Y_j),\\
 \operatorname{curl}Y_n&=\mathbf1_{n=1} f-
        \sum (j/n)\operatorname{curl}((DY_i)^TY_j),\\
 x\cdot Y_n&=-\tfrac12\sum Y_i\cdot Y_j\qquad (|x|=1).
\end{aligned} \tag{2}
$$
Mixed second derivatives cancel. Subtract $-x\sum Y_i\cdot Y_j/2$ as a lift. The rest is the gradient of a Neumann potential for its divergence plus a rotated gradient of a Dirichlet potential for its curl, uniquely by simple connectivity. This gives homogeneous degree $n$ polynomial dependence on any finite-dimensional span of smooth data.

At fixed order, $W^{2,p}$ Poisson estimates and products at doubled exponents give $W^{1,p}$ bounds on $Y_n$ for every finite $p>2$ from a sup bound on $f$. This induction also gives convergence in each such space for uniformly bounded approximations converging in every finite $L^p$. For the smooth backgrounds below, Schauder estimates instead give, with $b_n=\|Y_n\|_{C^{1,1/2}}$,
$$
 b_1\le C\|f\|_{C^{0,1/2}},\quad b_n\le C\sum b_i b_j
       \quad(n>1).
$$
Hence $b_n\le(C'\|f\|_{C^{0,1/2}})^n$ by the Catalan bound.
