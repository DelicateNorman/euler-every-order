# Analytic motion inside the hole

Put $A=\operatorname{supp} F$ and $X(t,b)=b+\sum_{k\ge1}t^k Y_k(b)$ for this background. By p. 3 we can work on
$$
 |t|\le T=cR^4
$$
with $c>0$ sufficiently small, throughout on a slightly larger open disk if needed. The $C^1$ displacement is at most $C|t|/R$. In particular, $|X^\pm(t,b)-X^\pm(t,b')|\ge |b-b'|/2$ for real labels, and image denominators stay separated from zero on our compact subdisk. Here and below complex vector norms are ordinary Euclidean norms of complex entries.

For $q$ complex with $|q-a|<R/4$, the function
$$
              U(t,q)=\int_A K(q,X(t,b)) F(b)\,db
$$
is holomorphic, $|U|\le C/R$, $|D_qU|\le C/R^2$ by the gap and (3). The real equation for trajectories in the hole uses exactly this velocity, by area preservation and transport, in the sense of jets. Solve
$$
       Q_t=U(t,Q),\qquad Q(0,x)=x,\quad |x-a|<R/8.
$$
Picard iteration works on $|t|\le T$ since $CT/R<R/8$ and $CT/R^2$ can be made small. It gives joint holomorphy and $\|D_xQ-I\|\le C T/R^2$. For real labels here $Q$ has the background jets, hence equals the convergent $X$ series. In particular $M(t)=D_xQ(t,a)$ equals $D X(t,a)$. For a real unit vector $e_\theta=(\cos\theta,\sin\theta)$ put
$$
       Q_0=Q(t,a),\qquad Q_r=Q(t,a+r e_\theta).
$$
Uniformly for complex $|r|<R/8$, $(Q_r^\pm-Q_0^\pm)/r$ is holomorphic and within $1/2$ of $e^{\pm i\theta}$.
