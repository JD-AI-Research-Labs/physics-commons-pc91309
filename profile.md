# The two leading terms of the edge count

Let $\nu=\sum_{i\ge1}\delta_{x_i}$ be any limiting edge configuration as
in [the variation result](variations.md), indexed from $x_1=0$. Define
$$
 b_R=\tfrac12\log R+\tfrac94\log\log R\quad(R\ge 4),
 \qquad d_i=x_{i+1}-x_i .
$$
All constants below can be taken uniformly over the edge limits.
For every sufficiently large $R$ we have
$$
 \sum_{x_i\le R}|b_R d_i-1|=O(R),\qquad
 \nu(I)= b_R |I|+O(R)\quad\text{for every interval }I\subset [0,R].       \tag{1}
$$
In particular the count in $[0,R]$ has both indicated logarithmic
terms. The order of limits matters. We take an edge limit first,
then let $R$ grow. This does not identify the first gap.

We use the [exterior insertion estimates](exterior.md) and the
[bandwidth test](sampling.md). The point of the argument is to
estimate the energy of the deviation from a uniform continuous
prefix, then exploit the exponential dependence on bandwidth.

## Turning gap deficits into control of the measure

Spread the mass at $x_i$ uniformly over $[x_i,x_{i+1}]$, leaving
it at $x_i$ if $d_i=0$. Call the result $\bar\nu$. The cumulative
distributions of $\bar\nu$ and $\nu$ differ by at most one. For
$0<\epsilon\le 1/10$ set
$$
 M=\sup_{R\ge4} R^{-1-\epsilon}\sum_{x_i\le R}(b_R d_i-1)_+,
 \qquad H_R=1+M R^\epsilon .
$$
This is finite since the gaps used have total length at most $R+1$.
We will bound $M$ independently of $\epsilon$. In particular
$$
 (b_R\,dx-\bar\nu)^+([0,R])\le M R^{1+\epsilon},
$$
where the positive part is that of a signed measure. On every open
nonempty gap the density of $\bar\nu$ is $1/d_i$.

Use the positive decreasing exterior weight
$$
 W_R(y)=\int_1^{1+R}(t+y)^{-4/3}\,dt,\qquad y\ge0.
$$
It is comparable to $(1+y)^{-1/3}$ on $[0,4R]$ and to $Ry^{-4/3}$
farther out. Exterior insertion gives
$$
 \int W_R(d\bar\nu-b_R\,dy)\le C R^{2/3}.                         \tag{2}
$$
Indeed passing from $\nu$ to $\bar\nu$ costs at most $W_R(0)$,
and $\int_0^\infty W_R(y)dy=\tfrac92((1+R)^{2/3}-1)$.

For $s\ge4$ with $s/R$ a power of two,
$|b_s-b_R|\le C|\log(s/R)|$. On $[s/2,s]$ the negative part of
$\bar\nu-b_R\,dy$ thus has mass at most
$s(Ms^\epsilon+C|\log(s/R)|)$. Sum against $W_R$ on these intervals.
For $s\le R$ the weights after multiplication by $s$ are $O(s^{2/3})$,
and for $s>R$ they are $O(Rs^{-1/3})$. Both geometric series, including
the logarithmic factor and $(s/R)^\epsilon$, are uniformly summable
after extracting $R^{2/3}$. The leftover interval of bounded length
costs $O(b_R)$. By (2) the positive part has the same upper bound,
so
$$
 \int W_R\,d|\bar\nu-b_R\,dy|\le C R^{2/3}H_R,\qquad
 |\bar\nu-b_R\,dy|([0,4R])\le C R H_R .                          \tag{3}
$$

## A regular cut and an energy comparison

Put $b=b_R$. There is $u\in[2R,3R]$ such that simultaneously for
all $s>0$ the interval $[u-s,u+s]\cap[0,4R]$ has mass at most
$C H_R s$ for $|\bar\nu-b\,dy|$ and at most $C b s$ for $\nu$.
Indeed the measure obtained by dividing the first by $H_R$ and
the second by $b$ and adding has mass $O(R)$ by (3) and the coarse
count from exterior insertion. If every center had a violating
interval, enlarge slightly, take a finite subcover and greedily
extract disjoint intervals longest first. Their triples cover a
length of at least $R$, impossible for a sufficiently large C.
In particular $u$ is not an atom.

Use the signed measures
$$
 \sigma=\nu|_{[0,u]}-b\,1_{[0,u]}dx,\qquad
 \tau=\nu|_{(u,\infty)}-b\,1_{(u,\infty)}dx
$$
and let $V=k*(b\,1_{[0,\infty)}dx+\tau)$. For $0\le x\le u$,
$j=0,1$, we have
$$
 |V^{(j)}(x)|\le C b\left[(1+x)^{-1/3-j}
                           +(1+u-x)^{-1/3-j}\right].             \tag{4}
$$
For the half-line constant use $\int k=0$ and kernel decay.
For the tail, $|\tau|((u,u+s])\le Cbs$ for $s\le R$ by the cut,
and $\le C s\log(2s)$ for $s>R$ by the coarse count. Sum the
kernel derivative bounds $C(1+t)^{-4/3-j}$ on dyadic shells
starting at scale $1+u-x$, including the enclosed interval. This
gives (4) since $1+u-x\le 1+3R$.

Consequently
$$
                         \left|\int V\,d\sigma\right|
                             \le C b R^{2/3}H_R.                  \tag{5}
$$
Replacing $\nu$ by $\bar\nu$ in the prefix costs $O(b)$ by integration
by parts, using bounded cumulative error and (4). For the first
weight in (4) use (3). For the second, the regular cut bounds the
mass in the last $s$ by $C H_R s$ and dyadic summation gives the
same order.

Replace all prefix particles by a lattice of spacing $1/b$ on
$[0,u]$. Write $\lambda$ for its point measure and
$\gamma=\lambda-b\,1_{[0,u]}dx$. This is an allowed finite change
even though the count can change. Expansion gives
$$
 E_k(\sigma)+2\int V\,d\sigma
       \le E_k(\gamma)+2\int V\,d\gamma .
$$
Only interactions with the finite change are used. The tail has no
assigned total energy. The last integral is $O(b)$ since the lattice
has bounded cumulative error. The [lattice estimate](exterior.md)
gives $E_k(\gamma)\le C b R^{2/3}$. Thus
$$
                         E_k(\sigma)\le C b R^{2/3}H_R .          \tag{6}
$$
## Closing the estimate at the predicted density

Fix $c>0$ to be chosen large. Use $\Lambda=b-c$ and $h=1/\Lambda$,
taking $R\ge R_c$ sufficiently large that $\Lambda\ge b/2\ge 1$.
Use the samples of [sampling.md](sampling.md) on gaps with $x_i\le R$
and $d_i\ge h$. Such gaps lie inside the prefix. For the signed test
the sum of squared sampled values is at most
$C\Lambda^{-7/2}e^{2\Lambda/3}E_k(\sigma)$. To return to the positive
point test, add the background $b\,1_{[0,u]}dx$.
Since $\int\psi=0$ and $|\psi(t)|\le C/(1+t^2)$, its test at
a sample $v$ is at most
$$
 C b h \left(\frac{h}{h+v}+\frac{h}{h+u-v}\right)
$$
in absolute value. Squaring and summing costs $O(1)$ by sample
separation. Therefore, with constants independent of $c$,
$$
 \begin{aligned}
 P&=\sum_{x_i\le R}\min\{(\Lambda d_i-1)_+,1\}^2\\
   &\le C+C\Lambda^{-7/2}e^{2\Lambda/3}E_k(\sigma)
    \le C+C e^{-2c/3} R H_R/b ,
 \end{aligned}
$$
using $e^{2b/3}=R^{1/3}(\log R)^{3/2}$ and (6).

At most $C R b$ gaps under consideration have length at least $h$.
Through length $2h$, Cauchy–Schwarz bounds the sum of positive
excesses at density $\Lambda$ by $C\sqrt{RbP}$. The longer gaps
contribute at most $CbP$ by the fixed gap bound. Increasing the
density by $c$ costs at most $c(R+1)$ in the sum. Hence
$$
 \sum_{x_i\le R}(b_R d_i-1)_+\le C_c R+C e^{-c/3}R H_R
$$
since $H_R\ge1$. Divide by $R^{1+\epsilon}$. For $4\le R<R_c$
the trivial bound is uniform in $\epsilon$. Taking the supremum
now gives $M\le C'_c+C e^{-c/3}M$. Fix $c$ so that the last
coefficient is below one half. Taking $\epsilon\downarrow0$
gives a uniform $O(R)$ bound on the positive excess.

Consequently (3) gives $|\bar\nu-b_R\,dy|([0,4R])=O(R)$.
The complete gaps with left endpoints up to $R$ lie in this range,
and each contributes $|b_Rd_i-1|$ to the variation, including an
atom of mass one per repeated gap. The interval estimate follows by
bounded cumulative error. This proves (1).

In particular, for the ordered positions,
$$
 x_n=\frac{2n}{\log n+\tfrac72\log\log n+O(1)}.
$$
Indeed the interval estimate at $R=x_n$ gives $n=b_R R+O(R)$
even for coincident labels. Thus $\log R=\log n-\log\log n+O(1)$,
giving the displayed inversion.
