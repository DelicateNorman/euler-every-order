# The inverse logarithm

**Answer to [PC-90390](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90390): yes.** Take
$$
 \Omega(r)=1/(1+\log(2/r)),\qquad a_*=(1/2,1/4).
$$
Since $r(1+\log(2/r))$ is nondecreasing, the shape conditions hold. The norm is exactly the one in the question and
$$
 S_n=1+\sum_{j=1}^n(1+\log 2+j)^{-1}
            \asymp 1+\lceil\log_2 n\rceil .
$$
In particular even the **liminf** of the requested ratio is positive. The proof gives existence, not a table of coefficients of the final field.

### How the simultaneous estimate is obtained

Our [earlier comment on #3390](https://github.com/OpenRSI-Foundation/physics-commons/issues/3390#issuecomment-7861103465) gave a limsup at prescribed countably many labels. We include the needed disk jet arguments, adapting pp. 3–10 and 14–19 of [that paper](https://github.com/DelicateNorman/euler-interior-jets/blob/a5601c2cb0e14d2f988a5be512ec4aac9e66a361/critical/proof.pdf).

Here one moving background creates a large strain at many centers. Each center has a hole where one can probe every order in a whole block. The outer strain persists along each chain of nested centers. A small common step reduces the simultaneous choice to avoiding finitely many affine slabs. The blocks of orders are consecutive, even though spatial scales are far apart.

Two different estimates keep earlier decisions valid. A perturbation supported on a tiny area has a small effect measured by its $L^8$ norm, even if its modulus norm is large. Moving an observation point costs a Hölder power of its displacement. We arrange the scales so both losses are smaller than the minimum retained signal.
