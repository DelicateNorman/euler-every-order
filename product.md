# Products and smooth factors

For $1/p=1/q+1/s$ with $p\ge8$ we have
$$
                         N_p(fg)\le C N_q(f)N_s(g). \tag{12}
$$
Indeed compare $fg$ on a ball $Q$ with $f_Qg_Q$. Splitting the difference at $f_Qg$ and using Hölder gives
$$
\begin{aligned}
 \mathcal S_2(fg)\le {}&
      \mathcal S_4 f\{\mathcal M(|g|^4)\}^{1/4}\\
   &+\mathcal S_4 g\{\mathcal M(|f|^4)\}^{1/4}.
\end{aligned}
$$
The $L^p$ bound follows from Hölder, maximal averages and (11), since $B(p)\le\min(B(q),B(s))$. For example the first term costs $C B(p)N_q(f)N_s(g)/B(q)$ after multiplying by $B(p)$. The global $L^2$ piece follows from the eighth moments on p. 16 and the same comparison of $B$ factors.

For any fixed Lipschitz function $b$ one also has
$$
                     N_p(bf)\le C_b N_p(f).
$$
Compare with $b(x)f_Q$ on a ball of radius $r$ about $x$. The extra term beyond $C_b\mathcal S_2 f$ is bounded by
$$
         C_b r\,m_2(f;Q)/\mu(r)
             \le C'_b r^{3/4}\|f\|_8/\mu(r)
             \le C''_b\|f\|_8
$$
by the area lower bound and p. 14. Use p. 16 again. In particular, coordinate multiplication does not cost a factor of $B(p)$.

With $A_p(Y)=N_p(Y)+N_p(DY)$ the first derivative product rule gives the corresponding product estimates for fields, using smooth multipliers where needed. The wall lift on p. 3 uses just these bounds.
