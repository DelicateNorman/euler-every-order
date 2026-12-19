# Closing the upper estimate

If $Y$ has zero normal component, p. 18 and the two potentials of p. 3 bound $N_p(DY)$ by
$$
               C\big(N_p(\operatorname{div}Y)+N_p(\operatorname{curl}Y)\big).
$$
The same bound holds for $A_p(Y)$. Indeed the mean is controlled by $\int_D Y_i=-\int_D x_i\operatorname{div}Y$, and Poincaré handles the global part. Morrey gives $\mathcal S_2Y\le C\|DY\|_8$ by $r^{3/4}\le C\mu(r)$, so apply p. 16.

Fix $N$, set $p_j=8N/j$, $a_j=A_{p_j}(Y_j)$ through order $N$. Use (2), subtracting the lift and applying p. 17 to its divergence, curl and full $A_{p_j}$ norm. Thus
$$
 a_1\le C B(8N)\|f\|_\Omega,\qquad
 a_k\le C\sum_{i+j=k} a_i a_j\quad (k>1).
$$
These estimates apply directly to (2) at finite orders by the integral and product bounds, starting with finite $N_{8N}(f)$. The Catalan bound and Morrey at the root give
$$
                  \|P_N(f;\cdot)\|_{C^{0,3/4}}\le(C S_N\|f\|_\Omega)^N.             \tag{13}
$$

More precisely, for a fixed upper bound on $\|f\|_\Omega$ we have
$$
                   \|Y_j\|_{W^{1,8N/j}}\le(C S_N)^j,\qquad 1\le j\le N,
$$
by (11) before taking the final Morrey estimate. We need these intermediate bounds even though the theorem concerns only the unweighted vector at each label. The constants do not depend on the smallest spatial scale of the data.
