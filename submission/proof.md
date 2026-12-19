# Euler particle growth at every large order

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)\
Equal contributions / 19 December 2026 / PC-90390 / Proposed solution

In the unit disk $D$, let $X$ be the unforced incompressible Euler flow for real initial scalar curl $f$, with velocity $\nabla^\perp\Delta_D^{-1}\omega$ using the Dirichlet inverse and $\nabla^\perp=(-\partial_2,\partial_1)$. Set
$$
                     P_n(f;a)=\partial_t^n X(0,a)/n! .
$$
Let $\Omega$ be continuous nondecreasing on $[0,2]$, with $\Omega(0)=0$, $\Omega(2)=1$ and $\Omega(r)/r$ nonincreasing for $r>0$. Define
$$
 \|f\|_\Omega=\|f\|_\infty+
    \sup_{x\ne y\in\bar D}\frac{|f(x)-f(y)|}{\Omega(|x-y|)},\qquad
 S_n=1+\sum_{j=1}^n\Omega(e^{-j}).
$$

**Theorem.** Suppose $S_n\to\infty$. Given $a_*\in D$ and any open neighborhood of it in $D$, there are a continuous curl $g$ supported in that neighborhood, of integral zero with $\|g\|_\Omega\le1$, and a compact set $E$ there containing $a_*$ with
$$
                 \dim_{\mathrm H} E\ge 1/1024
$$
such that for some $c,C>0$, for **all sufficiently large integers** $n$ and **every** $a\in E$,
$$
                 c S_n\le |P_n(g;a)|^{1/n}\le C S_n .          \tag{1}
$$
The datum, set, constants and threshold are simultaneous. No optimization of dimension is intended.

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

# Finite jets and their two bounds

Write $Y_n=P_n(f;\cdot)$ and $Y_0(x)=x$. For smooth data use $\det DX=1$, $\operatorname{curl}((DX)^TX_t)=f$ and $|X|^2=1$ on the circle. The middle identity follows by differentiating in time: the derivative of the one-form is exact by Euler's equation. Equating coefficients, with all sums over positive $i+j=n$, gives
$$
\begin{aligned}
 \operatorname{div}Y_n&=-\sum\det(\partial_1Y_i,\partial_2Y_j),\\
 \operatorname{curl}Y_n&=\mathbf1_{n=1} f-
        \sum (j/n)\operatorname{curl}((DY_i)^TY_j),\\
 x\cdot Y_n&=-\tfrac12\sum Y_i\cdot Y_j\qquad (|x|=1).
\end{aligned} \tag{2}
$$
Mixed second derivatives cancel. Subtract $-x\sum Y_i\cdot Y_j/2$ as a lift. The rest is the gradient of a Neumann potential for its divergence plus a rotated gradient of a Dirichlet potential for its curl, uniquely by simple connectivity. This gives homogeneous degree $n$ polynomial dependence on any finite-dimensional span of smooth data.

At fixed order, $W^{2,p}$ Poisson estimates and products at doubled exponents give $W^{1,p}$ bounds on $Y_n$ for every finite $p>2$ from a sup bound on $f$. This induction also gives convergence in each such space for uniformly bounded approximations converging in every finite $L^p$. For the smooth backgrounds below, Schauder estimates instead give, with $b_n=\|Y_n\|_{C^{1,1/2}}$,
$$
 b_1\le C\|f\|_{C^{0,1/2}},\quad b_n\le C\sum b_i b_j
       \quad(n>1).
$$
Hence $b_n\le(C'\|f\|_{C^{0,1/2}})^n$ by the Catalan bound.

# Passing to continuous data

We record why the finite coefficients agree with actual derivatives. Approximate continuous curls uniformly by smooth ones. On each compact time interval the smooth velocities are uniformly bounded in spatial $W^{1,p}$ for every finite $p>2$ by conservation of the curl sup norm. The time derivative is bounded in $L^2$ by orthogonal projection of the convection term. Compact embedding and the time estimate give compactness in space-time $C^0$ (the spatial velocity profiles lie in a common compact subset of $C^0$, on which the $L^2$ and uniform topologies coincide). The weak equation passes to the limit with bounded curl. Bounded-vorticity uniqueness identifies the velocity. The usual log-Lipschitz estimate gives uniqueness of the limiting ODE, also on the wall. Compactness of the paths identifies their limits even for converging labels.

Restart (2) at any real time with the current smooth curl and current position. The finite-order bounds through order $n+1$ give convergence in $C^n$ in time at each fixed $n$ by compactness. Thus $P_n$ is indeed the limit given by (2), is continuous in the uniform norm and label, and has degree $n$ homogeneity and polynomiality as above by approximation of finitely many generators and interpolation. Restart at transported continuous curls is valid by uniqueness.

### Use of complex time

For a smooth background the Schauder estimate on p. 3 supplies a converging series in complex time. We only need a function representing its jets. In the formulas below all identities with the physical evolution can be read at the level of finite Taylor coefficients at zero. No smooth Eulerian field is assumed analytic in space on its support, nor is convergence in a complex parameter describing the initial data needed.

# A background with one empty ball

Fix a closed subdisk $D'\Subset D$. Use ordinary area in integrals with the disk velocity kernel $K$. For vectors $v$ write $v^\pm=v_1\pm i v_2$. With $z=x^+$ and $Z=y^+$ the stream Green function is $(\log|z-Z|-\log|1-z y^-|)/(2\pi)$, so
$$
 K^-(x,y)=\frac{-i}{2\pi}
       \left(\frac1{z-Z}+\frac{y^-}{1-z y^-}\right).             \tag{3}
$$
Conjugate for $K^+$ on real points, then continue the two components rationally, treating plus and minus separately.

On pp. 6–10 take **any** smooth real background $F$ supported in $D'$, and any $a\in D'$ with a hole:
$$
 \operatorname{dist}(a,\operatorname{supp}F)\ge R=e^{-J},
 \qquad \|F\|_\infty\le C_0,\quad \|\nabla F\|_\infty\le C_0/R.
$$
Here $J$ is a large even integer and $C_0$ is fixed. Constants can depend on $C_0,D'$ but not on $J$, the label, or the number of connected components of the support. All balls around observation points used below stay in $D$ for large $J$.

Denote initial strain by
$$
      \beta=\partial_{\bar z}u^+(0,a),\qquad
      \partial_{\bar z}=(\partial_1+i\partial_2)/2 .             \tag{4}
$$
Only this single number from $F$ enters the extreme angular coefficient. We will use a separate perturbation for each observation and order. The same $F$ can have many other holes, and it need not be stationary, symmetric about $a$ or have velocity zero there.

# Analytic motion inside the hole

Put $A=\operatorname{supp} F$ and $X(t,b)=b+\sum_{k\ge1}t^k Y_k(b)$ for this background. By p. 3 we can work on
$$
 |t|\le T=cR^4
$$
with $c>0$ sufficiently small, throughout on a slightly larger open disk if needed. The $C^1$ displacement is at most $C|t|/R$. In particular, $|X^\pm(t,b)-X^\pm(t,b')|\ge |b-b'|/2$ for real labels, and image denominators stay separated from zero on our compact subdisk. Here and below complex vector norms are ordinary Euclidean norms of complex entries.

For $q$ complex with $|q-a|<R/4$, the function
$$
              U(t,q)=\int_A K(q,X(t,b)) F(b)\,db
$$
is holomorphic, $|U|\le C/R$, $|D_qU|\le C/R^2$ by the gap and (3). The real equation for trajectories in the hole uses exactly this velocity, by area preservation and transport, in the sense of jets. Solve
$$
       Q_t=U(t,Q),\qquad Q(0,x)=x,\quad |x-a|<R/8.
$$
Picard iteration works on $|t|\le T$ since $CT/R<R/8$ and $CT/R^2$ can be made small. It gives joint holomorphy and $\|D_xQ-I\|\le C T/R^2$. For real labels here $Q$ has the background jets, hence equals the convergent $X$ series. In particular $M(t)=D_xQ(t,a)$ equals $D X(t,a)$. For a real unit vector $e_\theta=(\cos\theta,\sin\theta)$ put
$$
       Q_0=Q(t,a),\qquad Q_r=Q(t,a+r e_\theta).
$$
Uniformly for complex $|r|<R/8$, $(Q_r^\pm-Q_0^\pm)/r$ is holomorphic and within $1/2$ of $e^{\pm i\theta}$.

# The active variation

Let $h$ be smooth supported in $0<|y-a|<R/8$. Write $DP_n(F;a)[h]$ for the coefficient of $\lambda$ at data $F+\lambda h$. We use the linearized vorticity $\eta$ and velocity $v=K\eta$:
$$
 (\partial_t+u\cdot\nabla)\eta=-v\cdot\nabla\omega,\quad
 \eta(0)=h .
$$
These identities require only finite jets: recursively differentiate the smooth vorticity equation in time at zero and take the coefficient of $\lambda$. Composition with background paths then gives
$$
 \eta(t,X(t,b))=h(b)+G(t,b),\quad
 G_t(t,b)=-v(t,X(t,b))\cdot L(t,b),
$$
where $L=(DX)^{-T}\nabla F$ and $G(0,b)=0$. Thus $G$ is supported in $A$ in label space. The variation $B$ of the trajectory from $a$ solves
$$
            B_t=D_qU(t,Q_0)B+v(t,Q_0),\qquad B(0)=0.
$$
The coefficient at order $n$ of $B$ is the desired variation.

The velocity at each evaluation point is an integral in background labels with density $h+G$. This change of variables for the linearized velocity uses the background flow, not the perturbed flow. For finite jets, differentiating the kernel on two moving labels inside $A$ is legitimate: every differentiated direct denominator has a difference of smooth path derivatives in its numerator, $O(|b-b'|)$ per extra reciprocal factor, uniformly on a small real time interval at fixed order. The bound $C_k/|b-b'|$ is integrable. Equivalently the convergent background series gives the same integrable bound on a complex time disk by p. 6. For a given $h$, its support has positive distance from both $a$ and $A$. This also separates their images on a small real time interval.

# A regularized response kernel

For each $r,\theta$ solve first for a scalar $H$ on $A$, then for a vector $W$:
$$
\begin{aligned}
 H_t(b)=-L(t,b)\cdot\bigg(&rK(X(t,b),Q_r)\\
 &+\int_A K(X(t,b),X(t,b'))H(b')\,db'\bigg),\\
 W_t={}&D_qU(t,Q_0) W+rK(Q_0,Q_r)\\
 &+\int_A K(Q_0,X(t,b')) H(b')\,db' .
\end{aligned} \tag{5}
$$
Both initial values are zero; dot products are bilinear. Here $H,W$ are responses **multiplied by $r$**. By superposition in the equations of p. 7, for real tests
$$
 DP_n(F;a)[h]=\int_0^{R/8}\int_0^{2\pi}
       [t^n]W(t,r,\theta)\ h(a+r e_\theta)\,d\theta\,dr . \tag{6}
$$
Indeed $r$ absorbs the polar Jacobian. Integrating (5) with this weight $h\,d\theta\,dr$ gives the equations for $G,B$, whose Taylor coefficients are unique by recursion.

On $|r|<R/8$, $|t|\le T$, the direct forcing of the $H$ equation is bounded by $C/R$ including $L$. Its integral operator on bounded functions has norm $\le C/R$, since $|L|\le C/R$ and the kernel is dominated by $C/|b-b'|$. The direct term $rK(Q_0,Q_r)$ extends holomorphically across zero, uniformly bounded by p. 6; the last operator in (5) costs at most $C/R$. Picard iteration thus gives holomorphic responses with $|H|+|W|\le C$ uniformly. Indeed $T/R^2$ is small; dominated integration or uniform convergence of iterations justifies parameter holomorphy. Consequently $[t^n]W$ is bounded by $C T^{-n}$ throughout this radius disk.

# The highest angular frequency

At $r=0$ the exterior forcing vanishes, so $H=0$. Also the wall term in $rK(Q_0,Q_r)$ disappears. The remaining minus component is
$$
   \frac{i}{2\pi}\frac{1}{(M(t)e_\theta)^+}
   =\frac{i}{2\pi}\frac{1}{A_0(t)e^{i\theta}+B_0(t)e^{-i\theta}}.
$$
Here $A_0(0)=1$, $B_0(0)=0$, and $B_0'(0)=\beta$ by $M'(0)=Du(0,a)$. The plus component is conjugate for real time coefficients.

Expand the reciprocal as
$$
 \sum_{k\ge0}(-B_0)^k A_0^{-k-1}e^{-i(2k+1)\theta}.
$$
At time order $j$ the absolute frequencies are at most $2j+1$. At frequency $-(2j+1)$ the reciprocal has exactly $(-\beta)^j$ there, while the opposite extreme is absent. In (5) the matrix multiplying $W$ is independent of $\theta$. Induction from $W(0)=0$ therefore bounds the frequencies of $[t^j]W(t,0,\theta)$ by $2j-1$ for $j\ge1$. At order $n-1$ of the right side this matrix term cannot contribute either extreme $2n-1$ in absolute value.

Define the scalar, holomorphic in radius,
$$
 Z_n(r)=\int_0^{2\pi}[t^n]W^-(t,r,\theta)
                         \cos((2n-1)\theta)\,d\theta .
$$
Integrating the time equation and using the angular factor $\pi$ gives
$$
                 Z_n(0)=\frac{i}{2n}(-\beta)^{n-1}. \tag{7}
$$
Only the instantaneous strain enters this coefficient. Neither the motion of the observation point nor later variations of the strain are assumed small relative to it.

# Choosing a real probe at finite radius

Let $1\le n\le J$ and $|\beta|\ge1$. Set $d=e^{-12J}$, $u_j=1+j/n$ for $0\le j\le n$. The Lagrange weights $\lambda_j$ for evaluation at zero have
$$
              \sum_j|\lambda_j|\le\sum_j\frac{(2n)^n}{j!(n-j)!}
                         \le (4e)^n .
$$
Fix a smooth nonnegative $\psi$ of integral one compactly supported in $(1,2)$. Define
$$
                  I(u)=\int_1^2\psi(s)Z_n(dus)\,ds .
$$
For $1\le u\le2$ we have $dus\le4d<R/16$ when $J$ is large. Cauchy's inequality on $|r|=R/16$ and p. 8 bound the tail of degree greater than $n$ in $u$ by $2C T^{-n}(64d/R)^{n+1}$. Exactness on the truncated polynomial gives
$$
 \left|Z_n(0)-\sum_j\lambda_j I(u_j)\right|
 \le 2C(4e)^n T^{-n}(64d/R)^{n+1}
 \le e^{-6Jn} .                                                \tag{8}
$$
Indeed $T=c e^{-4J}$ and $d/R=e^{-11J}$, leaving slack to absorb $O(n+1)$ in the exponent. Hence by (7) at least one $u=u_j$ gives $|I(u)|\ge|\beta|^{n-1}/(4n(4e)^n)$.

Take the smooth real probe
$$
      h_{a,n}(a+r e_\theta)=\frac{\Omega(d)}{n}
             \psi\!\left(\frac r{du}\right)\cos((2n-1)\theta).
$$
By (6) the minus component of $DP_n(F;a)[h_{a,n}]$ equals $du\,\Omega(d)I(u)/n$ (here $du$ denotes the product). Its modulus is the real vector norm. Since $\Omega(d)\ge d/2$,
$$
      |DP_n(F;a)[h_{a,n}]|\ge
          \frac{e^{-24J}|\beta|^{n-1}}{8n^2(4e)^n}.             \tag{9}
$$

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

# The allowed fields

At every $a\in\mathcal A_k$, write polar coordinates about $a$. Put in the main shells
$$
       \sum_{j=J/2}^{J}\Omega(e^{-j})\phi(e^jr)\cos(2\theta),
$$
where $0\le\phi\le1$ is smooth, compactly supported in $(1,2)$ and not identically zero. Allow also **one packet** at this center, any linear combination of the probes on p. 10 for this block, with sum of absolute coefficients at most one. Its support lies between $d$ and $4d$.

All individual main shells and all packets have pairwise disjoint supports. Within one center use $2/e<1$ and $4d<e^{-J}$. The whole generation at that center lies within $2e^{-J/2}$, far smaller than the level spacing. Descendant supports lie within $\ell_k+2e^{-J_{k+1}/2}<d/2$ of the center. All supports lie in $D'$ by taking $\tau$ large.

Each individual main shell or packet at scale $\rho=e^{-j}$ or $\rho=d$ has bounds
$$
         \|\cdot\|_\infty\le C\Omega(\rho),\qquad
         \|\nabla(\cdot)\|_\infty\le C\Omega(\rho)/\rho .
$$
For a packet this uses $(2n-1)/n\le2$. At distance $s$ combine the two estimates using $\Omega(\rho)\min(1,s/\rho)\le\Omega(s)$. Only two disjoint pieces can contribute to a difference. Thus every such field, including partial sums, has norm at most $C_*$ independent of $\tau$ and the choices. Every term has zero integral by its angular frequency. Any infinite sum converges uniformly since $\Omega(\rho)\to0$.

Write $F_k$ for all main shells through level $k$ and previously chosen packets through level $k-1$. It is smooth, has holes of radius $e^{-J}$ at all level-$k$ centers, and satisfies p. 5 with a common $C_0$, since $12J_{k-1}<J$.

# Strain accumulates along every chain

At $a\in\mathcal A_k$ the direct part of (4) from its own main shells is
$$
             -i c_\phi\sum_{j=J/2}^{J}\Omega(e^{-j}),\qquad
             c_\phi=\tfrac12\int_1^2\phi(s)\,ds/s>0 .
$$
This follows by differentiating the conjugate of (3): the direct derivative has angular factor $-i e^{2i\theta}/(2\pi r^2)$. Each ancestor center has the same formula for its own main shells at that center, and the odd-frequency packet contributes zero there.

At level $i<k$, moving the evaluation from this ancestor to $a$ changes that direct integral by at most $C\ell_i/d_i$. Indeed, outside the empty radius $d_i$ about the ancestor the derivative of the strain kernel costs $C/r^3$ and $\ell_i<d_i/2$. The sum of these errors is bounded. At every level $i\le k$, all other centers together contribute at most
$$
      C M_i e^{-J_i} e^{J_i/2}\le C e^{-3J_i/10}
$$
by support area and separation from the ancestor. At level zero there are no others. The entire wall contribution is bounded by (3) on $D'$.

The selected shell indices through $J_k$ have positive lower density in prefixes ending at $h$ between $J_0$ and $J_k$: at least $h/(2\Lambda)$ have been selected by then, by the last completed block of shells. For nonincreasing weights summation by parts therefore gives
$$
 \sum_{i=0}^k\ \sum_{j=J_i/2}^{J_i}\Omega(e^{-j})
       \ge (S_{J_k}-1)/(2\Lambda)-J_0 .
$$
Since $S_n\to\infty$, for all sufficiently late blocks and every order in them,
$$
              |\beta(F_k;a)|\ge c_0 S_n\ge1.                  \tag{10}
$$
Here $c_0>0$ is independent of $\tau$ and all choices, though the starting block may depend on $\tau,\Omega$.

# Upper bound: a larger modulus

For the upper estimate, define
$$
 \mu(r)=\sum_{i\ge0}2^{-i/4}\Omega(\min(2,2^i r)),\quad
 B(p)=1+\sum_{j=1}^{\lceil p\rceil}\mu(2^{-j}).
$$
Then $\mu\ge\Omega$ is nondecreasing, $\mu(2r)\le 2^{1/4}\mu(r)$ for $r\le1$, and $\mu(r)\ge c r^{1/4}$ for $0<r\le2$ by the saturated tail. The doubling bound follows by shifting the sum; it also holds for $r>1$ on extending $\mu$ constantly above 2, since the same series already gives that extension. For integer $N\ge1$,
$$
                        B(8N)\le C S_N.
$$
Indeed summing a shifted sequence $\Omega(\min(2,2^{i-j}))$ over $1\le j\le8N$ costs at most $i$ extra ones beyond the original sum, and $\sum_i(i+1)2^{-i/4}<\infty$. The unshifted sum is bounded by $C S_N$ by grouping $j\log 2$ by integer parts and using monotonicity to bound the tail past $N$.

Use normalized area for norms. For $Q=B_r(x)\cap D$, $0<r\le2$, write $m_l(f;Q)$ for the $l$-mean of $|f|$, $f_Q$ for the ordinary mean, $o_l(f;Q)=m_l(f-f_Q;Q)$. Define
$$
 \mathcal S_l f(x)=\sup_r o_l(f;Q)/\mu(r),\qquad
 N_p(f)=B(p)\big(\|f\|_2+\|\mathcal S_2 f\|_p\big).
$$
Take $p\ge8$ finite. We use component sums for arrays. A bounded $\Omega$ norm immediately gives $N_p(f)\le C B(p)\|f\|_\Omega$ by comparison with the value at the center. The aim is to pay $B(8N)$ on each initial leaf of (2) and no exponent-dependent factor at any product or elliptic inversion.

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

# Summing the scales

The preimage of a disk ball of radius $r$ fits in a square inside the original square with side comparable to $r$, by the Lipschitz inverse. Its image lies in an enlarged concentric ball. Each dyadic descendant of side $h$ maps into a disk ball about any of its image points of radius at most $Ch$ and comparable area. Comparison with that ball mean bounds $v^\#$ on the initial square by $C\mu(r)\mathcal S_2f$ in corresponding coordinates. Here we use the doubling bound on $\mu$, with all radii capped at 2.

Apply p. 15 at $b=4$ on the initial square and compare to the given ball by area ratios. This gives
$$
 \mathcal S_4f\le C\{\mathcal M[(\mathcal S_2 f)^4]\}^{1/4}
$$
with the disk maximal operator. Its norm on $L^{p/4}$ is uniformly bounded since $p/4\ge2$ (equivalently extend by zero and use comparable areas). This proves the first part of (11).

For the second, descend on the whole square to depth $k=\lceil p\rceil$. The jump in means from depth $j$ to $j+1$ is bounded pointwise on each child by $C\mu(2^{-j})\mathcal S_2 f$, by the same comparison. At depth $k$, p. 15 with $b=p$ bounds the remaining $L^p$ error on summing over final cells by
$$
                 C p\,\mu(2^{-k})\|\mathcal S_2f\|_p .
$$
This costs at most $C B(p)\|\mathcal S_2 f\|_p$ since $\mu$ is nondecreasing and $k\ge p$. Add the jumps and the initial mean to obtain (11). Applying the argument at exponent 8 also gives
$$
       \|f\|_8\le C N_p(f)/B(p)
$$
because $B(8)$ is bounded and the measure is normalized.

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

# Elliptic inversion

Let $T_0$ be a Cartesian Hessian entry of the inverse Laplacian for zero Dirichlet data or zero Neumann data after deleting the mean. We claim
$$
                      N_p(T_0 f)\le C N_p(f).
$$
Both operators are bounded on $L^2$ by Poisson estimates. Also $T_0 1$ is constant (use $(|x|^2-1)/4$ or zero). The kernels off the diagonal have $x$ derivative bounded by $C|x-y|^{-3}$. Indeed in complex coordinates the scalar Green functions up to terms independent of $x$ are
$$
 \frac{\log|x-y|-\log|1-x\bar y|}{2\pi},
 \quad
 \frac{\log|x-y|+\log|1-x\bar y|-|x|^2/2}{2\pi}.
$$
For the second, the log radial derivatives sum to one on the circle. Use $|1-x\bar y|\ge |x-y|$ on the disk.

For $Q$ centered at $x$ of radius $r$, let $Q_j$ have radius $\min(2,2^j r)$ about $x$. Subtract $f_{Q_1}$ from the input, harmless for oscillations of the output. The part in $Q_1$ costs $C o_2(f;Q_1)$ in output oscillation on $Q$ by $L^2$ boundedness. For the part on $Q_{j+1}\setminus Q_j$, $j\ge1$, compare the output with its value at $x$ using the derivative estimate. The cost is at most
$$
 C2^{-j}m_1(f-f_{Q_1};Q_{j+1})
       \le C'2^{-j}\sum_{i=1}^{j+1} o_2(f;Q_i)
$$
by telescoping means. Divide by $\mu(r)$ and sum using $\mu(\min(2,2^i r))/\mu(r)\le 2^{i/4}$ (extend $\mu$ constantly above 2). This bounds the sharp function by $C\mathcal S_2 f$ as desired.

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

# No later change erases a block

Repeat the construction on each subsequent block. Each new $F_k$ includes the previous choices. Because (10) is uniform in those choices, the procedure continues indefinitely. The limit $g_\infty$ exists uniformly, has zero integral and $\|g_\infty\|_\Omega\le C_*$ by p. 12.

Fix any sufficiently late $k$, with $J=J_k$. The set where $g_\infty-g_k$ is nonzero has area at most
$$
       \sum_{i>k}4\pi M_i e^{-J_i}
                  \le C e^{-(4/5)\Lambda J}.
$$
Indeed the points of nonzero difference lie in the indicated union of disks. Thus $\|g_\infty-g_k\|_8\le C e^{-\Lambda J/10}$. By (14) the error at each order of this block, uniformly over labels, is at most $C e^{J-\Lambda J/10} S_n^n$.

Every point $a\in E$ is within $\ell_k$ of its level-$k$ center $b$. By (13),
$$
 |P_n(g_k;a)-P_n(g_k;b)|\le e^J\ell_k^{3/4} S_n^n
                              = e^{-95J}S_n^n .
$$
Both errors combined are smaller than half of (16). It follows that
$$
        |P_n(g_\infty;a)|\ge e^{-56J}S_n^n
              \qquad(a\in E,\ N_k\le n<N_{k+1}).
$$
In particular we are free to pass to the final datum at **increasing** orders: uniform convergence alone would not justify this.

Finally take $g=g_\infty/\max(1,C_*)$. By degree-$n$ homogeneity and $J=\tau N_k\le\tau n$, the lower constant $e^{-56\tau}/\max(1,C_*)$ works for every sufficiently large order at every $a\in E$. The other direction follows directly from (13).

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

# Sources and scope

- [PC-90390, original issue #3390](https://github.com/OpenRSI-Foundation/physics-commons/issues/3390). Our [answer before numbering](https://github.com/OpenRSI-Foundation/physics-commons/issues/3390#issuecomment-7861103465) used sparse orders and countable intersections. Pages 3–10 and 14–19 here incorporate material from that [earlier proof](https://github.com/DelicateNorman/euler-interior-jets/blob/a5601c2cb0e14d2f988a5be512ec4aac9e66a361/critical/proof.pdf), including its estimates on the disk. The new simultaneous construction and stability argument are on pp. 11–13 and 20–24.
- Classical smooth Euler theory, bounded-curl uniqueness, transport and log-Lipschitz continuity are used on the disk. See [Drivas and Elgindi, Remark 2.7 and Theorem 2.12](https://arxiv.org/abs/2203.17221v2) and [Sueur, Theorem 1](https://arxiv.org/abs/1004.1718v1). We use standard disk Poisson estimates in Sobolev and Schauder norms, maximal inequalities and Morrey embedding.
- Related work on non-analyticity includes [Latocca and Zodji, v1, Theorem 1.12 and §7](https://arxiv.org/abs/2612.23978v1) on the torus, [Titov #3364](https://github.com/OpenRSI-Foundation/physics-commons/issues/3364) and [our #3384](https://github.com/OpenRSI-Foundation/physics-commons/issues/3384) on PC-10035. Our [oscillation estimates](https://github.com/OpenRSI-Foundation/physics-commons/issues/3384#issuecomment-7860924154) led to the question. The [almost-everywhere extension](https://github.com/OpenRSI-Foundation/physics-commons/issues/3384#issuecomment-7860622736) addresses zero radius, not an all-order lower rate.
- The [DataCite abstract of Zixuan He](https://api.datacite.org/dois/10.5281/zenodo.24871483) reports sharp Gevrey order two in bounded-curl settings. The [linked version](https://zenodo.org/records/24871484) is marked removed; we could not verify its proof. We claim no priority for that index or non-analyticity.

The accompanying finite polynomial example uses a different initial curl. It certifies a block of orders on a square by rational arithmetic, not the infinite-order assertion.
