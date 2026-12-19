# The active variation

Let $h$ be smooth supported in $0<|y-a|<R/8$. Write $DP_n(F;a)[h]$ for the coefficient of $\lambda$ at data $F+\lambda h$. We use the linearized vorticity $\eta$ and velocity $v=K\eta$:
$$
 (\partial_t+u\cdot\nabla)\eta=-v\cdot\nabla\omega,\quad
 \eta(0)=h .
$$
These identities require only finite jets: recursively differentiate the smooth vorticity equation in time at zero and take the coefficient of $\lambda$. Composition with background paths then gives
$$
 \eta(t,X(t,b))=h(b)+G(t,b),\quad
 G_t(t,b)=-v(t,X(t,b))\cdot L(t,b),
$$
where $L=(DX)^{-T}\nabla F$ and $G(0,b)=0$. Thus $G$ is supported in $A$ in label space. The variation $B$ of the trajectory from $a$ solves
$$
            B_t=D_qU(t,Q_0)B+v(t,Q_0),\qquad B(0)=0.
$$
The coefficient at order $n$ of $B$ is the desired variation.

The velocity at each evaluation point is an integral in background labels with density $h+G$. This change of variables for the linearized velocity uses the background flow, not the perturbed flow. For finite jets, differentiating the kernel on two moving labels inside $A$ is legitimate: every differentiated direct denominator has a difference of smooth path derivatives in its numerator, $O(|b-b'|)$ per extra reciprocal factor, uniformly on a small real time interval at fixed order. The bound $C_k/|b-b'|$ is integrable. Equivalently the convergent background series gives the same integrable bound on a complex time disk by p. 6. For a given $h$, its support has positive distance from both $a$ and $A$. This also separates their images on a small real time interval.
