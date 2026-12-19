# The highest angular frequency

At $r=0$ the exterior forcing vanishes, so $H=0$. Also the wall term in $rK(Q_0,Q_r)$ disappears. The remaining minus component is
$$
   \frac{i}{2\pi}\frac{1}{(M(t)e_\theta)^+}
   =\frac{i}{2\pi}\frac{1}{A_0(t)e^{i\theta}+B_0(t)e^{-i\theta}}.
$$
Here $A_0(0)=1$, $B_0(0)=0$, and $B_0'(0)=\beta$ by $M'(0)=Du(0,a)$. The plus component is conjugate for real time coefficients.

Expand the reciprocal as
$$
 \sum_{k\ge0}(-B_0)^k A_0^{-k-1}e^{-i(2k+1)\theta}.
$$
At time order $j$ the absolute frequencies are at most $2j+1$. At frequency $-(2j+1)$ the reciprocal has exactly $(-\beta)^j$ there, while the opposite extreme is absent. In (5) the matrix multiplying $W$ is independent of $\theta$. Induction from $W(0)=0$ therefore bounds the frequencies of $[t^j]W(t,0,\theta)$ by $2j-1$ for $j\ge1$. At order $n-1$ of the right side this matrix term cannot contribute either extreme $2n-1$ in absolute value.

Define the scalar, holomorphic in radius,
$$
 Z_n(r)=\int_0^{2\pi}[t^n]W^-(t,r,\theta)
                         \cos((2n-1)\theta)\,d\theta .
$$
Integrating the time equation and using the angular factor $\pi$ gives
$$
                 Z_n(0)=\frac{i}{2n}(-\beta)^{n-1}. \tag{7}
$$
Only the instantaneous strain enters this coefficient. Neither the motion of the observation point nor later variations of the strain are assumed small relative to it.
