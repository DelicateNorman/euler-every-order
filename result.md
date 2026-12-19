# Euler particle growth at every large order

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 19 December 2026 / PC-90390 / Proposed solution

In the unit disk $D$, let $X$ be the unforced incompressible Euler flow for real initial scalar curl $f$, with velocity $\nabla^\perp\Delta_D^{-1}\omega$ using the Dirichlet inverse and $\nabla^\perp=(-\partial_2,\partial_1)$. Set
$$
                     P_n(f;a)=\partial_t^n X(0,a)/n! .
$$
Let $\Omega$ be continuous nondecreasing on $[0,2]$, with $\Omega(0)=0$, $\Omega(2)=1$ and $\Omega(r)/r$ nonincreasing for $r>0$. Define
$$
 \|f\|_\Omega=\|f\|_\infty+
    \sup_{x\ne y\in\bar D}\frac{|f(x)-f(y)|}{\Omega(|x-y|)},\qquad
 S_n=1+\sum_{j=1}^n\Omega(e^{-j}).
$$

**Theorem.** Suppose $S_n\to\infty$. Given $a_*\in D$ and any open neighborhood of it in $D$, there are a continuous curl $g$ supported in that neighborhood, of integral zero with $\|g\|_\Omega\le1$, and a compact set $E$ there containing $a_*$ with
$$
                 \dim_{\mathrm H} E\ge 1/1024
$$
such that for some $c,C>0$, for **all sufficiently large integers** $n$ and **every** $a\in E$,
$$
                 c S_n\le |P_n(g;a)|^{1/n}\le C S_n .          \tag{1}
$$
The datum, set, constants and threshold are simultaneous. No optimization of dimension is intended.
