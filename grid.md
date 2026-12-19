# Simultaneous avoidance on a finite grid

At fixed $t$ expand $P_n(F_k+sH_t;a)$ in $s$. By polynomiality and (13), every coefficient in this degree-at-most-$n$ vector polynomial has norm at most $e^J S_n^n$. Indeed its supremum on $[-1,1]$ is bounded by $(C S_n)^n$. Interpolate at the $n+1$ equally spaced nodes there. The coefficient sum of a Lagrange numerator in absolute value is at most $2^n$, and the denominator at index $j$ has absolute value $(2/n)^n j!(n-j)!$. Summing bounds gives at most $(2e)^n$ times the supremum. Absorb the combined exponential as on p. 21.

At $s=\epsilon$, the terms of degree at least two therefore cost at most
$$
                    2e^{-55J} S_n^n .
$$
The constant and first-order terms form an affine vector function of $t$. For the constraint $i=(a,n)$ its slope in coordinate $t_i$ has norm at least
$$
           \epsilon e^{-J} e^{-25J} S_n^n=e^{-54J}S_n^n
$$
by (15), regardless of the other coordinates.

In each coordinate use $4m$ equally spaced values on $[-1,1]$, including the endpoints. With all other coordinates fixed, the bad set where this affine norm is less than $e^{-54.5J}S_n^n$ has diameter at most $2 e^{-J/2}$ by subtraction. It thus contains at most one grid value for large $J$. The corresponding forbidden fraction in the product grid is at most $1/(4m)$. Summing over $m$ constraints leaves good choices.

Choose one, and call the result $g_k=F_k+\epsilon H_t$. Restoring the nonlinear terms gives simultaneously
$$
            |P_n(g_k;a)|\ge e^{-55J}S_n^n\qquad ((a,n)\in\mathcal I).
                                                                    \tag{16}
$$
This step uses a finite choice; no independence between final jet values is needed.
