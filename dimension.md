# Size of the simultaneous set

For completeness we give a measure estimate. Take the probability measure on the nested intervals obtained by choosing each child with equal probability. The intervals are disjoint within a level and shrink to points. Each level-$k$ interval has mass exactly $1/M_k$, and the probability is supported on $E$.

Let $\sigma=1/1024$. By $b_k=2^{J_k/4}$ and $\log 2>1/2$, for $k\ge1$,
$$
                 1/M_k\le e^{-J_k/8}=\ell_k^\sigma .
$$
For any sufficiently small $r$ take $k\ge2$ with $\ell_k\le r<\ell_{k-1}$. A ball of radius $r$ can meet at most one parent interval, since the gaps exceed $2\ell_{k-1}$. The child left endpoints are spaced by $\ell_{k-1}/b_k$. Those whose intervals meet the ball lie in a projected interval of length at most $2r+\ell_k\le3r$. Thus its mass is at most
$$
 \frac1{M_k}+\frac{3r}{\ell_{k-1}M_{k-1}}
       \le r^\sigma+3r\ell_{k-1}^{\sigma-1}
       \le4r^\sigma .
$$
Summing over any sufficiently fine cover gives positive $\sigma$-dimensional Hausdorff measure, hence the dimension claimed in (1).

### Quantifiers

The set has zero planar area: it is on a line. No lower estimate is asserted for all labels of the disk or for every datum. The coefficients are at initial time. The field vanishes on $E$ itself, since every point of $E$ lies inside the successive holes even after adding packets. The nonzero growth comes from surrounding vorticity. The result gives zero Taylor radius there, but does not identify which parameter choices maximize any particular coefficient.
