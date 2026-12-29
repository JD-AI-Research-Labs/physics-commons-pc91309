# Local density around a gap

Use the scaled coordinate $z=N x$ and write $\lambda_N=\sum_i\delta_{z_i}$ for the particle count on the circle of length $N$. Put $H_N=k_N*\lambda_N$, where $k_N(z)=K_N(z/N)$ in the notation of [Zhang and Cui, §§2–3](https://github.com/DelicateNorman/quiet-synchrotron-arc/blob/5aea23851fabcb69fdd8b50312f68b970d977014/proof.md). Use one copy of each particle when taking a convolution on this circle. We always consider global minimizers.

We use the following inputs from that note. $k_N$ is even with mean zero, $k_N(0)=1$, and the energy is $N R_N=\sum_i H_N(z_i)$. Its Fourier coefficients are nonnegative by the single-particle harmonic power formula, so $|k_N|\le1$. The particles fit in an arc of scaled length $o(N)$ and $R_N\to0$. On fixed compact subsets the kernel converges with derivatives to
$$
 k(z)=-\frac{3(v^6+2v^4-v^2-6)}{2(1+v^2)^3(3+v^2)^2},
 \qquad z=\frac{v^3+3v}{6\pi}.
$$
For $|z|\to\infty$ with $|z|=o(N)$ we shall use
$$
 k_N(z)\sim -b |z|^{-4/3},\qquad
 |k_N^{(j)}(z)|=O(|z|^{-4/3-j})\quad(j=1,2),\qquad
 b=\frac{3}{2(6\pi)^{4/3}}>0.
$$
Indeed in the matching range of §3 of that note, with $\tau=z/N>0$, one has
$\tau^{1/3} B_\beta(\tau w)\to3(6\pi w)^{-1/3}$ analytically near $w=1$. Differentiate once and divide by $4\pi$ to obtain the first formula after scaling by $z^{4/3}$. Two further derivatives give the remaining bounds. For distances bounded below as fractions of a turn, the fixed-angle convergence gives $O(N^{-4/3-j})$ for $0\le j\le2$. Thus the corresponding absolute bounds with $1+|z|$ hold uniformly up to the half-turn. The estimates with $|z|=o(N)$ suffice for the local limits below.

## A potential estimate

Moving particle $i$ to an arbitrary point $y$ gives
$$
 H_N(z_i)-1\le H_N(y)-k_N(y-z_i).
$$
Averaging in $y$ gives $H_N(z_i)\le1$. Averaging instead over $i$ gives
$$
 H_N(y)\ge\frac{N}{N-1}(R_N-1)\ge-\frac{N}{N-1}.
$$
Also $H_N'(z_i)=0$ for every particle, by individual stationarity and evenness of the self term. Repeated particles are included throughout.

## A rigidity lemma on the line

Suppose $\nu$ is a nonnegative measure with $\int (1+|x|)^{-4/3}d\nu(x)<\infty$. If $k*\nu$ has a local minimum at every point of the support, then $\nu$ is a constant multiple of Lebesgue measure.

To prove this put $q=-k''$. This continuous kernel is positive semidefinite because $\widehat q(s)=4\pi^2s^2\widehat k(s)\ge0$ and its transform is integrable. In fact it is strictly positive in frequency away from zero by [the Airy calculation](spectrum.md). Write $E_q(\rho)=\iint q(x-y)d\rho(x)d\rho(y)$ for finite real signed measures. The assumption implies $q*\nu\le0$ on the support. All these convolutions are justified by decay, which also allows two derivatives of the potential. For a real compactly supported cutoff $\chi$,
$$
 0\le E_q(\chi\nu)
 =\int \chi^2(q*\nu)d\nu
 -\tfrac12\iint(\chi(x)-\chi(y))^2q(x-y)d\nu(x)d\nu(y).
$$
The positive part of $k''$ is supported within $[-1,1]$ by the explicit formula or the curvature calculation in §2 of the cited note. Hence the right side is bounded above by a constant times the integral of the squared cutoff difference over $|x-y|\le1$.

Here a linear taper over a large annulus could be expensive at clumps. Take integer $R\ge2$ and let $\chi=1$ on $[-R,R]$, zero outside $[-2R,2R]$, linear on each unit interval in between. On each side separately, for intervals $[j,j+1]$ of the taper put
$$
 m_j=1+\nu([j-1,j+2]),\qquad
 a_j=\frac{m_j^{-2}}{\sum_{\rm side}m_i^{-2}}.
$$
Take the slope to have magnitude $a_j$ with the sign giving the desired taper. For $|x-y|\le1$ the squared difference is at most twice the sum of $a_j^2$ over taper intervals crossed in positive length. For each such interval both points are in $[j-1,j+2]$. The bound for $E_q$ thus costs at most a constant times
$$
 \sum_{\rm sides}\sum_{\rm side} a_j^2m_j^2
 =\sum_{\rm sides}\left(\sum_{\rm side}m_j^{-2}\right)^{-1}.
$$
On either side $\sum m_j=O(R^{4/3})$ by bounded overlap and the weight assumption. Jensen gives $\sum m_j^{-2}\ge R^3/(\sum m_j)^2\gtrsim R^{1/3}$. The energy tends to zero.

Applying Cauchy–Schwarz for this kernel against each point mass and letting $R\to\infty$ gives $q*\nu=0$ everywhere by dominated convergence. Thus $\widehat\nu$ is supported at zero. Explicitly, any Schwartz test function with smooth Fourier transform compactly supported away from zero can be written as $q*g$ for a Schwartz function $g$ by dividing on that support. The transform of $q$ is smooth and positive there. Fubini against $\nu$ is valid since $|q|*|g|$ decays at least as $(1+|x|)^{-10/3}$. Such tests integrate to zero. By the [point support theorem](https://math.mit.edu/~rbm/18-155-F13/Lecture8.pdf), a tempered distribution with spectrum supported at a point is a polynomial times the corresponding exponential, here just a polynomial. The assumed weight and positivity allow only a constant.

## The high-density limit

Center the coordinate at any point $a_N$ in the occupied arc. Use representatives $y_j=z_j-a_N$ in the same cut arc, and define
$$
 w(x)=(1+|x|)^{-4/3},\qquad
 M_N=\sum_j w(y_j).
$$
If $M_N\to\infty$, then
$$
 \nu_N=\frac1{M_N}\sum_j\delta_{y_j}\ \longrightarrow\ \frac{dx}{6}
 \quad\text{vaguely},\qquad
 \frac{H_N(a_N+\cdot)}{M_N}\longrightarrow0
 \quad\text{in }C^2_{\rm loc}.
$$

Indeed $w\nu_N$ is a probability measure. Take a subsequential weak limit on the one-point compactification of the real line. Write the finite part as $w\nu$ and the escaped mass as $\lambda$. The normalized potentials converge on compact sets with their first two derivatives to
$$
 h=k*\nu-b\lambda.
$$
For bounded $x$ and diverging $|y_j|$ the ratio $k_N(x-y_j)/w(y_j)$ tends uniformly to $-b$ by the matching estimate and the sublinear arc length. For the derivatives the ratios tend to zero. On bounded $y$ use compact convergence. Splitting at a large radius, or testing the weighted measures by these continuous limiting functions, proves the assertion, including uniformity for $x$ in a compact interval.

The potential estimate gives $h\ge0$. At each point of $\operatorname{supp}\nu$ a sequence of nodes approaches that point, and the node upper bound gives $h=0$ there. The rigidity lemma applies, including the case $\nu=0$. Since $\int k=0$, a constant density gives $h=-b\lambda$, hence $\lambda=0$. Finally $\int w=6$ fixes the density. All subsequential limits coincide.

In particular, for each fixed $a>0$, the weighted mass at the center of **every internal gap of scaled length at least $a$** is bounded by a constant depending on $a$, uniformly for large $N$. Otherwise the high-density limit would be positive on an open interval without particles. This gives local finiteness with integer multiplicities in all subsequential point limits seen from such gaps. The same conclusion holds at either end of the occupied arc by the empty half-interval there.
