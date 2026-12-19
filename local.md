# Oscillation and high moments

We need, with $p\ge8$ and constants independent of $p$,
$$
 \|\mathcal S_4 f\|_p\le C\|\mathcal S_2 f\|_p,\qquad
 \|f\|_p\le C N_p(f). \tag{11}
$$
Use the bi-Lipschitz map from the square $[-1,1]^2$ onto the disk given by $u\mapsto u\|u\|_\infty/|u|$, fixing zero. The map and its inverse have bounded Lipschitz angular factors. Pulled area is comparable to area. Inside any square $Q$ in these coordinates, take dyadic descendants including the square itself. For the pulled function $v$, let $v^\#=\sup_{R\ni x}o_1(v;R)$ over those descendants with the pulled measure. Then for $b\ge2$,
$$
       m_b(v-v_Q;Q)\le C b\,m_b(v^\#;Q).
$$
Indeed start at $Q$. For each selected $R$ choose maximal dyadic descendants where the average of $|v-v_R|$ exceeds twice its mean on $R$. They cover at most half of $R$ in measure. The jump in means is at most $C o_1(v;R)$ by testing the parent. By telescoping and differentiation,
$$
             |v-v_Q|\le C\sum_R o_1(v;R)\mathbf1_R
$$
almost everywhere, summing over selected squares. Pair with $|h|$ and replace each integral of $|h|$ over $R$ by at most twice the integral of its dyadic maximal function over the part of $R$ left over. These parts are disjoint, with $v^\#\ge o_1(v;R)$ there. Hölder and the dyadic maximal bound $b$ at exponent $b/(b-1)$ give the claim. The latter bound follows by integrating the maximal-square inequality $s\,|\{M_dh>s\}|\le\int_{\{M_dh>s\}}|h|$.
