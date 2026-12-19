# A background with one empty ball

Fix a closed subdisk $D'\Subset D$. Use ordinary area in integrals with the disk velocity kernel $K$. For vectors $v$ write $v^\pm=v_1\pm i v_2$. With $z=x^+$ and $Z=y^+$ the stream Green function is $(\log|z-Z|-\log|1-z y^-|)/(2\pi)$, so
$$
 K^-(x,y)=\frac{-i}{2\pi}
       \left(\frac1{z-Z}+\frac{y^-}{1-z y^-}\right).             \tag{3}
$$
Conjugate for $K^+$ on real points, then continue the two components rationally, treating plus and minus separately.

On pp. 6–10 take **any** smooth real background $F$ supported in $D'$, and any $a\in D'$ with a hole:
$$
 \operatorname{dist}(a,\operatorname{supp}F)\ge R=e^{-J},
 \qquad \|F\|_\infty\le C_0,\quad \|\nabla F\|_\infty\le C_0/R.
$$
Here $J$ is a large even integer and $C_0$ is fixed. Constants can depend on $C_0,D'$ but not on $J$, the label, or the number of connected components of the support. All balls around observation points used below stay in $D$ for large $J$.

Denote initial strain by
$$
      \beta=\partial_{\bar z}u^+(0,a),\qquad
      \partial_{\bar z}=(\partial_1+i\partial_2)/2 .             \tag{4}
$$
Only this single number from $F$ enters the extreme angular coefficient. We will use a separate perturbation for each observation and order. The same $F$ can have many other holes, and it need not be stationary, symmetric about $a$ or have velocity zero there.
