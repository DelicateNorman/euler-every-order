# Verification notes for PC-90390

Use the [paper](proof.pdf) for the infinite-order theorem. The following are cross-checks, including another derivation of the angular coefficient. [Reproduction](README.md) and [finite verifier](verifier.md).

### Sign, projection and transport

Let $D_0$ denote counterclockwise rotation by a right angle, $e=e_\theta$ and $e'=D_0e$. On setting the radius to zero in (5), the forcing is $-D_0 M e/(2\pi|Me|^2)$ for real time. The matrix multiplying $W$ is $M'M^{-1}$. In particular the variation of an advected curl is not a passive velocity variation; the exterior feedback disappears here only after multiplying by the radius and setting it to zero. Work with real Taylor coefficients, so $\det M=1$. Since $M^{-1}D_0=D_0M^T$,
$$
  2\pi (M^{-1}W)'=-D_0(e+e'\,\partial_\theta\log|Me|)
             =-e'+e\,\partial_\theta\log|Me|.
$$
The prime on the left denotes a time derivative. The decomposition uses the two projections of $M^TM e/|Me|^2$ onto $e,e'$. For small real time,
$$
 \log|Me|=\log|A_0|+\Re\log(1+(B_0/A_0)e^{-2i\theta}).
$$
At frequency $-2j$, $j\ge1$, the angular derivative has coefficient $i(-B_0/A_0)^j$. Multiplication by $e^-=e^{-i\theta}$ shifts it to $-(2j+1)$. The $j=0$ mode of the bracket in the rotating basis instead comes from $-e'$ and gives $i e^{-i\theta}$ in the minus component. At time degree $j$ the opposite extreme is absent there. Integrating in time and restoring $M=I+O(t)$ cannot change the new extreme except for the integration factor: every lower time coefficient had strictly smaller frequencies. The cosine integral multiplies by $\pi$ and the forcing has factor $1/(2\pi)$. Thus the independent moving-frame calculation gives $i(-\beta)^{n-1}/(2n)$ as in (7). At $n=1$ this is $i/2$, also obtained directly from the singular disk kernel.

### Errors that could change the conclusion

- The area Jacobian contributes **one** radial factor in (6). With the probe, changing variables gives a second, physical-width cost $du$ in (9), with $d$ and $u$ multiplied. The Cauchy remainder uses a ratio $64d/R$, hence the power $-11J(n+1)+4Jn$ before constant losses. The missing single strain in (9) costs at most $n+1$ in comparing with $S_n^n$ after (10).
- At a center a past packet has zero direct strain by orthogonality, but at a displaced label its contribution need not vanish. Integration of the gradient of the kernel out from $d_i$ gives $O(1/d_i)$ before multiplying by $\ell_i$. The smooth wall is estimated once on the total curl. Using just the most recent main shells would fail for the inverse logarithm: their weighted sum stays bounded.
- The loss from different centers uses the **square** of inverse separation. The mass estimate uses the full child count, even through the long gaps between levels. The denominator for a gap in the prefix estimate is the end of the **next** block; summing decreasing weights against these prefix counts is valid by expressing the weights as nonnegative combinations of prefix indicators.
- In the norm argument, the divergence lift has products with at most one spatial derivative and multiplication by coordinates. The high-moment estimate alone would lose powers of the exponent in iterated inversions. The constant response of the Hessian to constants, the dyadic decay of the tail and the Lipschitz multiplier bound let the sharper norm pass through each operation. In contrast the difference path only needs ordinary Poisson estimates for exponents from 4 to 8. Future area is used to power $1/8$, not $1/(8n)$.
- There are $m$ constraints. A grid point may be bad for many constraints, but the union costs at most $m/(4m)$. Neither the scalar Taylor remainder nor the spatial tail is included in the affine test. Subtract them afterwards: $e^{J/2}>3$ eventually, and $-95$ and $1-4096/10$ are both below $-56$. The final passage to $n$th roots uses $J/n\le\tau$, not the reverse. The proof fixes a finite $\tau$ before waiting for sufficient strain; it provides no practical starting order.

[Scale checks](submission/scales.py) use rational bounds on $\log 2$, compare rates, change seven parameters, test the prefix counts at slope changes and neighbors over ten levels for each of three starting scales, and enumerate small coupled grids including an oversized slab. The finite checks neither fix the unknown analytic constants nor prove the asymptotics.

The [finite computations](check_output.txt) involve a **different**, analytic initial vorticity. They are useful for normalization, wall, sign and quantifier checks only.
