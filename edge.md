# Both ends and the largest internal gap

Let the end gaps be the first and last spacings in the occupied interval after cutting out the longest empty arc. Distances below are in units of $1/N$ turn. Write $D_N$ for the larger end gap.

**Claim.** For all sufficiently large $N$, at every global minimizer, both end gaps exceed $0.300$. Every other internal gap is less than $D_N-0.001$. In particular $N g_2=D_N$. Ties between the two ends are allowed.

## A force budget in an edge limit

Use the [local limits](density.md), [particle variations](variations.md) and [rank bounds](gap_bound.md). View the configuration from either end along the occupied interval and pass to a subsequence. We obtain a locally finite integer measure with ordered points
$0=x_1\le x_2\le\cdots$ tending to infinity. Indeed a bounded interval at the end contains boundedly many points and each fixed number of consecutive gaps is bounded. We have
$$
 x_{i+1}-x_i\le q_i,\qquad
 1000q=(393,346,323,309,299,292,287,282,279,276,274,272,270,270,\ldots).
$$
Here and below points are counted with multiplicity. Write $f=k'$ and $h=\sum_i k(\cdot-x_i)$ for the limiting force kernel and potential. We use $h(0)\le1/2$, $h\ge-1/2$ and $\sum_i f(x_i)=0$. These series converge absolutely by weighted integrability.

Take $t=0.32$, $C=1.075$, $w(x)=-k(x+t)$ and $T(x)=Cw(x)-f(x)$. For $x\ge0$ we have
$$
 w(x)>0,\qquad k(x)>-2w(x),\qquad T(x)>0,\qquad
 T'(x)>0\quad(1\le x\le2)
$$
where only the derivative bound is restricted to $[1,2]$. See the rational verification below. Thus $\sum_i w(x_i)=-h(-t)\le1/2$. If $x_2\le0.002$ then $k(x_2)>0.9$, giving $h(0)\ge1+0.9-2\sum_i w(x_i)>1/2$. On $[0.002,0.230]$, $f<-C/2$ by its single minimum and the endpoint values. This is impossible as $-f(x_2)=\sum_{i\ge3} f(x_i)\le C/2$.

Suppose $0.230<x_2\le0.300$. The minimum of $w$ on that interval is at an endpoint, by the shape of $k$. Stationarity gives
$$
 0.292<-f(x_2)
 \le B-\sum_{i\ge3}T(x_i),\qquad
 B=C\big(1/2-w(0)-\min(w(0.230),w(0.300))\big)<0.504 .
$$
The upper bounds on successive spacings force a positive contribution to the sum of $T$, even far from the edge.

Put $s_0=0$, $s_i=\sum_{j=1}^i q_j$, and let $q(x)=q_i$ on $[s_{i-1},s_i)$. For $x_i\le x<x_{i+1}$ we have $x<s_i$, so $q(x)\ge q_i$. Write $U(x)=Cw(\max(x,2))$ for $x\ge1$. This function is decreasing in the weak sense. The function $T-U$ is nondecreasing there, by the derivative bound up to two and the decrease of $f$ afterwards. Thus on each such interval intersecting $[1,\infty)$ in positive length,
$$
 \int_{\max(1,x_i)}^{x_{i+1}}\frac{T(x)}{q(x)}\,dx
 \le T(x_{i+1})+U(\max(1,x_i))-U(x_{i+1}).
$$
Indeed the integral of $1/q(x)$ over the interval is at most one. Every right endpoint used has index at least three. Summation gives
$$
 I=\int_1^\infty T(x)\,\frac{dx}{q(x)}
 \le \sum_{i\ge3}T(x_i)+Cw(2).
$$
But $I>0.222$, $Cw(2)<0.008$, and $B-I+Cw(2)<0.290$. This contradicts stationarity. Every subsequential end limit therefore has $x_2>0.300$, proving the eventual uniform assertion by compactness.

## The other gaps

Suppose along a subsequence some non-end gap $G_N$ is at least $D_N-0.001$. By the rank bounds, after reflection and extraction it has a fixed number $p\in\{2,3,4\}$ of particles on its left, and $0.299<G_N<0.346$. Use the notation $l_i,r_j$ for distances from its endpoints into the respective groups as in [the rank proof](gap_bound.md), with $l_0=r_0=0$. Let $F=k_N'$. The cut balance is
$$
                 \sum_{i=0}^{p-1}\sum_{j=0}^{N-p-1}
                           F(G_N+l_i+r_j)=0.
$$
Compare the first and last rows of this sum.

* In row $i=p-1$, stationarity of the outermost particle shows that the sum equals minus the sum of its forces from the other $p-1$ particles in the left group. The first end gap lies in $[0.300,G_N+0.001]$. On $[0.299,0.347]$ we have $0<f'<4.2$, and $f<0.017$ on the whole positive axis. Thus this row contributes at least $-f(G_N)-0.0042-(p-2)0.017-o(1)$.
* In row $i=0$, apply the offsets of §3 of the rank proof with lower threshold $0.299$. They give $r_j\ge b_{\min(j,7)}$, where $b_1=0.229$ and $b_2\ge0.277$. For $1\le j\le24$ all the intervening gaps are of rank at least two for large $N$. Thus the row contributes at least
$$
 f(G_N)+\sum_{j=1}^{24}\min\big\{
 f(0.299+b_{\min(j,7)}), f(0.346(j+1))\big\}-o(1)
 > f(G_N)+0.043-o(1).
$$
Here the minimum on each distance interval occurs at an endpoint. All omitted terms are positive by their distance and the sign of $F$ from the original note.
* In the intermediate rows only $(i,j)=(1,0)$ can have a negative term, since $l_i,r_j$ obey the same offsets. Its distance is at least $0.528$ and its force is bounded below by $-0.002-o(1)$.

The lower bound for the entire cut sum is at least $0.043-0.0042-2(0.017)-0.002-o(1)>0$ for large $N$. This contradicts the balance.

## Exact checks

Run **python3.11 -IB gap_certificate.py** and **python3.11 -IB edge_check.py** together in this directory. The [second program](edge_check.py) imports the [first](gap_certificate.py). Besides the derivative signs from the rank proof, we use the explicit kernel and its single positive zero. The compact scalar tests use rational enclosures on subdivided intervals. On $[0,4]$ the tests include $k(x)>2k(x+t)$ and $f(x)<-Ck(x+t)$. For $x\ge4$ use
$$
 0<f(x)\le 4(-k(x))/(3x).
$$
With $u=v^2>1$ from the scaled cubic, clearing the denominators reduces the upper bound to $3u^4+15u^3+37u^2+37u-12\ge0$. Integration of the logarithmic derivative now gives $-k(x)\le(1+t/x)^{4/3} w(x)<2w(x)$, also sufficient for $T>0$. Positivity of $w$ follows from $k(t)<0$ and the single zero.

The integral $I$ needs only finitely many endpoints since the cap becomes constant. Direct differentiation gives
$$
 \int_x^\infty -k(r)\,dr=\frac{3v(v^2+2)}{4\pi(1+v^2)(3+v^2)},
 \qquad x=(v^3+3v)/(6\pi).
$$
Thus the integral of $T$ from $x$ to infinity equals $C$ times this expression evaluated at $x+t$, plus $k(x)$. The program bounds $B,I,Cw(2),B-I+Cw(2)$ outwards in millionths by $502991,222696,7925,288219$ respectively (lower for $I$, upper for the others). The 24-term row sum excluding the initial pair is bounded below by $43373$ millionths.
