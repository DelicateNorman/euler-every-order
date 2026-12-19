# A separate direction for every constraint

Fix a late block, write $\mathcal I=\{(a,n):a\in\mathcal A_k,\ N_k\le n<N_{k+1}\}$ and $m=|\mathcal I|$. By p. 11,
$$
                         m\le J e^{J/5}\le e^{J/4}.
$$
We now fix the size of $\tau$. All constants in (9), (10), (13) and (14) can be used uniformly once $\tau$ exceeds the geometric requirements. In (13) and (14) we only use fields bounded in modulus norm by the constant on p. 12 (or twice that constant).

For each $i=(a,n)\in\mathcal I$, choose the probe $h_i$ by p. 10 for $F_k$. By (9) and (10),
$$
      |DP_n(F_k;a)[h_i]|\ge e^{-24J}(c_2 S_n)^n
                         \ge e^{-25J} S_n^n                  \tag{15}
$$
after taking $\tau$ large. In the first step use $S_n\le n+1$ to absorb the missing factor and all polynomial losses. In the second use $n<\Lambda J/\tau$. More generally any fixed finite list of factors $C^n$ below can be bounded by $e^J$ this way. First fix $\tau$, then start selecting nonzero packets at a sufficiently late block for (10) and all large-$J$ conditions. Earlier blocks have all their main shells and zero packets.

For a vector $t\in[-1,1]^m$ let
$$
                     H_t=e^{-J}\sum_{i\in\mathcal I} t_i h_i.
$$
Its sum of absolute coefficients is at most one, even across centers. Thus $F_k+sH_t$ satisfies the uniform bounds for all $|s|\le1$. We will take $s=\epsilon=e^{-28J}$ but choose all components of $t$ at once.
