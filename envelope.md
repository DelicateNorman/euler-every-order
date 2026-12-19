# Upper bound: a larger modulus

For the upper estimate, define
$$
 \mu(r)=\sum_{i\ge0}2^{-i/4}\Omega(\min(2,2^i r)),\quad
 B(p)=1+\sum_{j=1}^{\lceil p\rceil}\mu(2^{-j}).
$$
Then $\mu\ge\Omega$ is nondecreasing, $\mu(2r)\le 2^{1/4}\mu(r)$ for $r\le1$, and $\mu(r)\ge c r^{1/4}$ for $0<r\le2$ by the saturated tail. The doubling bound follows by shifting the sum; it also holds for $r>1$ on extending $\mu$ constantly above 2, since the same series already gives that extension. For integer $N\ge1$,
$$
                        B(8N)\le C S_N.
$$
Indeed summing a shifted sequence $\Omega(\min(2,2^{i-j}))$ over $1\le j\le8N$ costs at most $i$ extra ones beyond the original sum, and $\sum_i(i+1)2^{-i/4}<\infty$. The unshifted sum is bounded by $C S_N$ by grouping $j\log 2$ by integer parts and using monotonicity to bound the tail past $N$.

Use normalized area for norms. For $Q=B_r(x)\cap D$, $0<r\le2$, write $m_l(f;Q)$ for the $l$-mean of $|f|$, $f_Q$ for the ordinary mean, $o_l(f;Q)=m_l(f-f_Q;Q)$. Define
$$
 \mathcal S_l f(x)=\sup_r o_l(f;Q)/\mu(r),\qquad
 N_p(f)=B(p)\big(\|f\|_2+\|\mathcal S_2 f\|_p\big).
$$
Take $p\ge8$ finite. We use component sums for arrays. A bounded $\Omega$ norm immediately gives $N_p(f)\le C B(p)\|f\|_\Omega$ by comparison with the value at the center. The aim is to pay $B(8N)$ on each initial leaf of (2) and no exponent-dependent factor at any product or elliptic inversion.
