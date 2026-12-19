# Blocks of orders and nested centers

Fix $\Lambda=4096$. Choose a large integer $\tau\ge\Lambda$ divisible by four, to be fixed by estimates independent of its size. For $k=0,1,\ldots$ set
$$
 N_k=\Lambda^k,\qquad J_k=\tau N_k,\qquad
 \ell_k=e^{-128J_k},\qquad d_k=e^{-12J_k}.
$$
Block $k$ handles all $N_k\le n<N_{k+1}$. In that block write $J=J_k$, $d=d_k$. Thus $n\le J$.

Take a closed subdisk $D'$ about $a_*$ in the prescribed neighborhood. On the horizontal line through $a_*$ start with $[a_*,a_*+\ell_0]$, writing real offsets for horizontal displacements. Each interval of level $k-1$ is replaced by $b_k=2^{J_k/4}$ intervals of length $\ell_k$ starting at displacements
$$
                     j\ell_{k-1}/b_k,\qquad 0\le j<b_k .
$$
Let $\mathcal A_k$ be their left endpoints (including $\mathcal A_0=\{a_*\}$), $M_k$ their count and $E$ the intersection of these nested unions. In particular $a_*\in E$. For large $\tau$ the intervals are contained in $D'$.

At level $k\ge1$ the sibling spacing is
$$
 D_k=\ell_{k-1}/b_k
     =\exp[-(128/\Lambda+(\log 2)/4)J_k]>e^{-J_k/4}.
$$
It exceeds $2\ell_k$. Gaps across parents are at least as large as this spacing by nesting and the earlier gaps. Moreover
$$
        M_k\le e^{J_k/5}
$$
by the geometric sum of the $J_i$ and $\Lambda=4096$. These coarse bounds will pay for the other centers in both the strain and the simultaneous choice of probes.
