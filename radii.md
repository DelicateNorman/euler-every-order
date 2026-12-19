# Choosing a real probe at finite radius

Let $1\le n\le J$ and $|\beta|\ge1$. Set $d=e^{-12J}$, $u_j=1+j/n$ for $0\le j\le n$. The Lagrange weights $\lambda_j$ for evaluation at zero have
$$
              \sum_j|\lambda_j|\le\sum_j\frac{(2n)^n}{j!(n-j)!}
                         \le (4e)^n .
$$
Fix a smooth nonnegative $\psi$ of integral one compactly supported in $(1,2)$. Define
$$
                  I(u)=\int_1^2\psi(s)Z_n(dus)\,ds .
$$
For $1\le u\le2$ we have $dus\le4d<R/16$ when $J$ is large. Cauchy's inequality on $|r|=R/16$ and p. 8 bound the tail of degree greater than $n$ in $u$ by $2C T^{-n}(64d/R)^{n+1}$. Exactness on the truncated polynomial gives
$$
 \left|Z_n(0)-\sum_j\lambda_j I(u_j)\right|
 \le 2C(4e)^n T^{-n}(64d/R)^{n+1}
 \le e^{-6Jn} .                                                \tag{8}
$$
Indeed $T=c e^{-4J}$ and $d/R=e^{-11J}$, leaving slack to absorb $O(n+1)$ in the exponent. Hence by (7) at least one $u=u_j$ gives $|I(u)|\ge|\beta|^{n-1}/(4n(4e)^n)$.

Take the smooth real probe
$$
      h_{a,n}(a+r e_\theta)=\frac{\Omega(d)}{n}
             \psi\!\left(\frac r{du}\right)\cos((2n-1)\theta).
$$
By (6) the minus component of $DP_n(F;a)[h_{a,n}]$ equals $du\,\Omega(d)I(u)/n$ (here $du$ denotes the product). Its modulus is the real vector norm. Since $\Omega(d)\ge d/2$,
$$
      |DP_n(F;a)[h_{a,n}]|\ge
          \frac{e^{-24J}|\beta|^{n-1}}{8n^2(4e)^n}.             \tag{9}
$$
