# Changing the data on a small set

For real curls $f,g$ with norm at most a fixed $K$, we need
$$
       \|P_n(f;\cdot)-P_n(g;\cdot)\|_\infty
               \le (C_K S_n)^n\|f-g\|_8 .                      \tag{14}
$$
Write $Y_j^f,Y_j^g$ for the two families in (2). At fixed $n$, take
$$
        1/r_j=1/8+(j-1)/(8n),\qquad p_j=8n/j .
$$
Thus $4<r_j\le8$ and $1/r_{i+j}=1/r_i+1/p_j$.

In every quadratic term subtract by changing one factor at a time. Estimate the differentiated or undifferentiated difference factor in $L^{r_i}$ and its companion in $L^{p_j}$, using p. 19 on the latter. This works also for the lift and its gradient. By ordinary div-curl inversion with zero normal trace, the $W^{1,r}$ norm is bounded by the two $L^r$ right sides with a uniform constant on $4\le r\le8$. This follows from the disk potentials on p. 3 and interpolation between the endpoint Poisson estimates.

Consequently for $b_j=\|Y_j^f-Y_j^g\|_{W^{1,r_j}}$,
$$
  b_1\le C\|f-g\|_8,\qquad
  b_k\le C\sum_{i+j=k} b_i (C_K S_n)^j .
$$
Divide by $(C_K S_n)^k$, increasing the constant if needed. The resulting sequence $d_k=b_k/(C_K S_n)^k$ satisfies $d_k\le C\sum_{i<k}d_i$ for $k>1$, so its partial sums grow at most by $1+C$ per step. The embedding $W^{1,4}\subset C^0$ proves (14).

Only the **one** difference factor starts at exponent 8. If it started at $8n$, the effect of a small support would be much weaker. No decay of the modulus norm of the tails is assumed.
