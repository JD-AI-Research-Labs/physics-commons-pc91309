# Changing particle counts in a local limit

This argument explains the factor one half in the potential estimate. The original problem keeps exactly $N$ particles and fixes $\gamma=N^{1/3}$. All competing configurations below respect both constraints.

Use [the notation and high-density result](density.md). For a real signed measure $\sigma$ on the scaled circle, write $\|\sigma\|_N^2=\iint k_N(x-y)d\sigma(x)d\sigma(y)$. This is a seminorm squared by nonnegativity of the Fourier coefficients. Point masses have norm one. Write $E_k(\rho)=\iint k(x-y)\,d\rho(x)d\rho(y)$ on the line. The energy increment for a change $\sigma$ is
$$
 2\int H_N\,d\sigma+\|\sigma\|_N^2.
$$
Only a change of zero total mass that leaves a nonnegative particle count can be used directly.

## Spreading an integer change over a dense region

We first show that for either sign we can add or remove a single particle, while slightly displacing others, by a change $\eta_N$ with
$$
 \|\eta_N\|_N=o(1),\qquad \int H_N\,d\eta_N\le o(1).
$$
A fixed bounded number of designated particles may be excluded from this operation. The estimates refer to the original potential.

Let $l_N=o(N)$ be the scaled arc length. Apart from $o(N)$ particles every site has weighted count $M_N$ tending uniformly to infinity. Indeed divide the arc into at most $l_N+2$ unit boxes. The boxes with fewer than $\sqrt{N/(l_N+2)}$ particles contain $o(N)$ in total, and every particle in a remaining box has $M_N$ at least $2^{-4/3}$ times that threshold.

The site potentials are uniformly bounded and their average is $R_N\to0$. Consequently among the remaining sites we may choose one $a_N$ with $H_N(a_N)\le o(1)$ for addition, or one with $H_N(a_N)\ge-o(1)$ for removal. Here and below site averages count multiplicity. For any fixed number of operations we can take centers separated by distances tending to infinity. Indeed the count in **every** fixed-length interval is $o(N)$ uniformly. Otherwise centering at a particle of such a heavy interval gives $M_N\gtrsim N$. The normalized measures would then have bounded total mass, in contradiction with their local limit $dx/6$ on the whole line. A diagonal choice now lets excluded neighborhoods grow slowly enough to discard only $o(N)$ particles. This also handles the designated exceptions.

Fix first the sign $s\in\{1,-1\}$, the selected center and a smooth, compactly supported real function $f$ independent of $N$. Put $M=M_N$ at this center. In addition to $s\delta_{a_N}$ move each original particle at $a_N+y_j$ by $f(y_j)/M$. Omit any designated particles and the removed particle when $s=-1$. Denote the signed combined change by $\eta_N(f)$. For the linear term in the energy we have
$$
 \int H_N\,d\eta_N(f)=sH_N(a_N)+o(1).
$$
Indeed $H_N'$ vanishes at every original node. There are $O_f(M)$ particles to displace, and $H_N''=o(M)$ on the whole fixed displacement region by the high-density result. The sum of Taylor errors is therefore $o(1)$.

For the quadratic term the limiting signed change in centered coordinates is
$$
 \eta(f)=s\delta_0-\tfrac16 f'(y)\,dy,
 \qquad
 \|\eta_N(f)\|_N^2\longrightarrow E_k(\eta(f)).
$$
To verify this without any bound on the unscaled number of points, pair the moving part against a test function $u$. Its contribution is
$$
 \frac1M\sum_j f(y_j)\int_0^1 u'(y_j+t f(y_j)/M)\,dt .
$$
This tends to $\int f u'/6$ by the local density limit. For two moving parts apply the same identity in both variables, using the mixed second derivative of $k_N(x-y)$. The measures in these sums have uniformly bounded total variation on fixed compact sets after division by $M$. The kernels with the small displacements converge uniformly there with two derivatives. The finitely many omissions cost $o(1)$.

Now choose a smooth nonnegative probability density $\psi$ of compact support and let $\psi_a(x)=a^{-1}\psi(x/a)$ for $a>0$. Take $f'=6s(\psi_\epsilon-\psi_A)$, which admits a compactly supported smooth primitive. Then
$$
 \eta(f)=s(\delta_0-\psi_\epsilon\,dx+\psi_A\,dx).
$$
The first two terms together have energy tending to zero as $\epsilon\downarrow0$ by continuity of $k$, and the last has energy $O(1/A)$ by integrability of $k$. The triangle inequality holds for the limiting seminorm too. Thus an arbitrarily small norm is achieved, taking $N$ large after the two shape parameters have been fixed. A diagonal choice proves the claim. For finitely many such changes take disjoint displacement regions, using the separated centers above. Their combined norm still tends to zero by the triangle inequality.

## A uniform inequality

Consider an arbitrary signed change $\sigma_N$ adding and removing a bounded number of individual particles, possibly at multiple sites. Only actual particles may be removed. Compensate its total count by the preceding operations, reserving the particles marked for removal. All compensating displacements are applied only to the original population. The combined competitor has exactly $N$ particles. Its cross term between $\sigma_N$ and the compensation is $o(1)$ by Cauchy–Schwarz and the bounded norm of $\sigma_N$. Minimality gives
$$
 2\int H_N\,d\sigma_N+\|\sigma_N\|_N^2\ge-o(1).
$$
The error tends to zero uniformly for each fixed bound on the number of additions and removals, since the argument applies along every sequence of such choices. In particular
$$
 \inf_y H_N(y)\ge-\tfrac12-o(1),\qquad
 \max_i H_N(z_i)\le\tfrac12+o(1).
$$
These statements concern the potential including the self term at particles.

## No missing far-field constant

For any centers in the occupied arc with bounded $M_N$, take a subsequence so that the weighted *unnormalized* counts converge on the one-point compactification to $w\nu+\lambda\delta_\infty$. The same convolution limit as in [density.md](density.md) gives
$$
 H_N(a_N+\cdot)\longrightarrow h=k*\nu-b\lambda
$$
locally with two derivatives. The unweighted local limit $\nu$ is a locally finite integer point measure. For any finite integer change $\sigma$ on the line removing at most the available multiplicities, approximation by actual particles on the convergent subsequence gives
$$
 2\int h\,d\sigma+E_k(\sigma)\ge0.
$$
Indeed we can select distinct labeled particles converging to the required removals, even for coincident atoms. The additions need no approximation apart from translating the coordinate origin.

We show $\lambda=0$ by testing insertions. Fix a spacing $d>0$ and insert $m$ points $a+jd$ for $0\le j<m$. Average over $a$ with smooth probability density $\psi_R$, $R=md$. The linear contribution of $k*\nu$ divided by $m$ tends to zero. To see the needed bound, for $0\le u\le R$ consider
$$
 I_{R,u}(y)=\int\psi_R(x-u)k(x-y)\,dx .
$$
As $\int k=0$, subtraction of the constant $\psi_R(y-u)$ bounds its absolute value by
$$
 \frac C R\int \min(1,|t|/R)|k(t)|\,dt=O(R^{-4/3})
$$
for $R\ge1$. For $|y|$ greater than a fixed sufficiently large multiple of $R$ use the decay of $k$ on the support of the unmodified test, giving $O(|y|^{-4/3})$. These estimates yield an integrable majorant $C w(y)$ against $\nu$ and convergence to zero uniformly in $u$ after integration.

The quadratic term per insertion tends at fixed $d$ to
$$
 \lim_{m\to\infty}\sum_{|j|<m}(1-|j|/m)k(jd)
 =\sum_{j\in\mathbb Z}k(jd).
$$
This sum is $O(d)$ as $d\downarrow0$. Indeed on the cells centered at $jd$ the linear Taylor terms integrate to zero, and the total quadrature error for $d\sum k(jd)$ is bounded by $C d^2\int |k''|$. The integral of $k$ is zero. Thus $0\le -2b\lambda+O(d)$, forcing $\lambda=0$.

Consequently weighted counts are uniformly tight around centers with bounded $M_N$, including both endpoints and the centers of all gaps of any fixed positive minimum scaled size. Their limiting configurations satisfy the finite-change inequality with the actual potential $k*\nu$, with no additive term. We have not proved uniqueness of these configurations.
