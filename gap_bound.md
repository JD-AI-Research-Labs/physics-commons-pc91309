# Tapered upper bounds for the gaps in PC-91309

Cut the minimizing configuration at its longest empty arc, order the particles
in the remaining interval, and multiply their positions by $N$. For an
internal gap let its rank be the smaller number of particles on its two
sides, capped at 13. This rank counts particles, including repetitions.

**Claim.** For all sufficiently large $N$, uniformly over minimizers, every
internal gap of rank $p$ has scaled length strictly below $q_p$, where
$$
 1000q=(393,346,323,309,299,292,287,282,279,276,274,272,270).
$$
In particular the limsup of $N g_2$ is at most $0.393$. This gives no
uniqueness assertion about its limit.

Use Zhang and Cui's [fixed note](https://github.com/DelicateNorman/quiet-synchrotron-arc/blob/5aea23851fabcb69fdd8b50312f68b970d977014/proof.md),
especially §§2, 3, 7 and 8. The scaled occupied length is $o(N)$ and every
internal gap is at most $0.534$ for large $N$. Write $F=k_N'$, $H=k_N''$,
$f=k'$, $h=k''$ in their notation. Use $a^+=\max(a,0)$ and $a^-=(-a)^+$.

## 1. Kernel estimates

On $[0.27,\infty)$ the limiting force $f$ first increases and then decreases,
with its maximum between $0.77$ and $0.78$. Its unique zero there is between
$0.53$ and $0.534$. Also $x^{7/3}f(x)$ is strictly increasing on that ray.
Indeed with $w=v^2$ in (6) of the note, the sign of $7f+3xh$ is that of
$$
 7(1+w)^2p(w)-r_2(w)
 =18w^5+126w^4+448w^3+840w^2+350w-630,
$$
positive for $w\ge1$. More generally $\lambda^{7/3} f(\lambda a+b)$
increases for $\lambda\ge1$, $a\ge0.27$, $b\ge0$. If $h\le0$, use the
preceding comparison. If $f<0$, use $0.81h+7f>0$ on $[0.27,0.535]$
as checked below. The case $f\ge0$, $h\ge0$ is immediate.

Fix a gap $0.27\le G\le0.534$. Set $t=0.28$, $w(s)=(1-2s)^5$ for
$0\le s\le t$, and set $w(s)=0$ for $s>t$. Put
$Q(s)=\min_{0\le u\le t} F(G+s+u)$. The following bounds hold for large
$N$ on the relevant distances (at most the scaled occupied length plus two).
Use $D=0.445$, or $D=0.053$ if $G\ge0.42$.
$$
 \begin{aligned}
 F^-(G+l+r)&\le D w(l)w(r) &&(l,r\ge0),\\
 H(s)&\le -250w(s)+50F^-(s),\quad H(G+s)\le12w(s) &&(0\le s\le t),\\
 Q(s)&>0,\qquad Q(s)\ge 0.4 F^+(s) &&(s>t),\\
 H(s)&\le50F^-(s)+40 Q(s),\qquad H(G+s)\le60 Q(s) &&(s>t).
 \end{aligned}                                                    \tag{A}
$$
In addition, for $G\le0.42$ and $F(s)>0$ with $s\ge0.14$,
$$
                         F(G+s)\ge0.6F(s).                        \tag{B}
$$

Here are details of the certificate for (A) and (B). For $0.27\le x\le0.535$
one has $h>0$ and $(1-2(x-0.27))h(x)+10 f(x)>0$. Thus while the force
is negative, $F(G+u)/(1-2u)^5$ is increasing, by compact convergence.
Together with $F^-(G)\le D$, positivity beyond $0.534$ and
$1-2(l+r)\le(1-2l)(1-2r)$ when $l+r\le t$, this gives the first line.
For the remaining inequalities the function `constants()` of
[gap_certificate.py](gap_certificate.py) checks strict compact bounds using
$f,h$. Minima of $f$ in the stated argument ranges occur at endpoints.
For $s>t$ use $[s+0.27,s+0.814]$ to bound $Q(s)$ from below. In the
bound on $H(G+s)$ use $[G+s,G+s+0.28]$ instead. For $s\le t$ use
$w(s)\ge w(\min(G+s-0.27,t))$. Curvatures beyond $0.79$ are negative.

For the force ratios beyond $s=2$ the monotonicity of $x^{7/3}f(x)$
suffices at bounded $s$. For unbounded $s=o(N)$ the ratio
$F(s+c)/F(s)$ tends to one uniformly for bounded $c\ge0$. Indeed the
analytic convergence in the matching range in §3 of the note, differentiated
twice for $B_\beta$, gives $F(s)\sim C s^{-7/3}$ with $C>0$. These
strict bounds transfer to $F,H$ by subsequences, using compact convergence
for bounded arguments. The sign of $F$ where needed also follows from
(7) of the note.

## 2. Excluding clusters at a large gap

Write the distances from the left endpoint into the left group as
$0=l_0\le l_1\le\cdots$, and likewise $0=r_0\le r_1\le\cdots$ on the
right. Translation of one group, stationarity at the left endpoint and
its nonnegative second variation give respectively
$$
 \sum_{i,j}F(G+l_i+r_j)=0,\quad
 \sum_i F(l_i)=\sum_j F(G+r_j),\quad
 0\le\sum_{i\ge1} H(l_i)+\sum_j H(G+r_j).                         \tag{C}
$$
The individual tests remain valid at repetitions. Only the particle being
varied is omitted from its own second variation.

Let $M=\sum_i w(l_i)$, $m=\sum_j w(r_j)$, orienting so $M\ge m\ge1$.
Set $X=\sum_{l_i>t} Q(l_i)$, $Y=\sum_{r_j>t} Q(r_j)$. Pairing each
outer particle with all opposite particles within $t$, and bounding the
negative terms by (A), gives $mX+MY\le DMm$. Consequently
$$
 \sum_i F^-(l_i)\le 2.5X+Dm,\qquad
 \sum_j F^-(r_j)\le 2.5Y+DM.
$$
Indeed $F\le0$ on $[0,t]$, and (C) bounds the negative force from the
other group. Applying (A) to the last inequality in (C) now gives
$$
 250(M-1)\le 165X+60Y+(50D+12)m\le (215D+12)M.
$$
Thus $M<1.76$ and both sums of negative forces are below $2.75$, or
below $0.206$ when $G\ge0.42$. Since $w(0.02)>0.76$, any particle
other than the respective endpoint is farther than $0.02$ from it.
On $[0.02,0.14]$, $f^->2.75$ by its single interior maximum there
and the two endpoint checks. Hence all the other distances exceed
$0.14$. In particular $F(G+l_i+r_j)>0$ whenever $i,j\ge1$.

## 3. Lower bounds on the distances within each group

For a fixed $q$ from the claimed list suppose $G\ge q$. The following
short recursion determines offsets $b_0=0,b_1,\ldots,b_7$. Whenever an
index exceeds seven use $b_7$. We have $l_i,r_i\ge b_i$ whenever those
particles exist, for all large $N$.

Start with $A=2.75$, an asymptotic upper bound for both negative-force
sums in §2. For $1\le j\le7$ take $b_j$ to be the largest thousandth
in $[0.14,0.533]$ satisfying $-j f(b_j)>A$. In the certificate the
upper enclosure of $f$ is used in this strict comparison. Since $f$ is
increasing in this range, $j$ other particles within $b_j$ would exceed
the budget. In all rounds $b_6\ge0.264$, so $q+b_6\ge0.534$.

On the subsequence $G\le0.42$, put
$$
 D_0=f^-(q),\qquad E_0=\sum_{i=1}^{5} f^-(q+b_i).
$$
Outside the endpoint pair only the first five other particles in either
endpoint row can yield negative cross forces, of total at most $E_0+o(1)$
per row. This uses the monotonicity up to the zero and positivity thereafter.
All positive cross forces therefore sum to at most $D_0+2E_0+o(1)$.
By (B) the within-group positive force at either endpoint is at most
$\tfrac53(D_0+2E_0)+o(1)$. The middle equation in (C) gives the update
$$
 A\gets\min\{A,\ D_0+E_0+\tfrac53(D_0+2E_0)\}.
$$
Repeat this update five times, recomputing the offsets in each round.
Use upper enclosures for $D_0,E_0$. Finally replace $A$ by
$\max(A,0.206)$ and compute the offsets once more to cover $G\ge0.42$
as well. All error terms above are on fixed finite sets of possibly
negative terms. No convergence rate in $N$ is needed.

## 4. A single comparison for all ranks

If the claim fails for arbitrarily large $N$, select a gap maximizing
$\lambda=G/q_p\ge1$ and pass to a subsequence of fixed rank $p$.
Orient the shorter group by particle count to the left. Retain the
first $p$ particles on the left and 800 on the right, counting the
endpoints. Every omitted term in the first equation of (C) is nonnegative.
Indeed any omitted left index is at least 13 since otherwise the entire
left group was retained.

Extend $q_k=q_{13}$ for $k>13$. For $0\le i<p$ and $0\le j<800$ put
$$
 y_{ij}=q_p+b_i+b_j,\qquad
 z_{ij}=q_p+\sum_{k=p-i}^{p-1}q_k+\sum_{k=p+1}^{p+j}q_k.
$$
The retained distances lie in
$[\lambda q_p+b_i+b_j,\lambda z_{ij}]$. Indeed the successive gaps
on the short side have ranks at least $p-1,p-2,\ldots$ before capping.
In the long direction the ranks increase up to 13 and stay capped over
the fixed range, since the long group has at least $N/2$ particles.
Use maximality of $\lambda$ and the decreasing list of bounds.

The distances are bounded since $\lambda\le0.534/0.27$. Replace $F$ by
$f$ on this finite rectangle with a total $o(1)$ error. By unimodality
the minimum on each interval is at an endpoint. After multiplying by
$\lambda^{7/3}$, §1 bounds either endpoint below by its value at
$\lambda=1$. Thus
$$
           0\ge\sum_{i=0}^{p-1}\sum_{j=0}^{799}
                \min\{f(y_{ij}),f(z_{ij})\}+o(1).
$$
The certificate gives a strict lower bound of $10^{-4}$ for **each** of
the 13 sums, a contradiction.

Run `python3 -B gap_certificate.py` with the standard library. The checker
encloses $\pi$ by Machin's identity and alternating series, brackets the
cubic inverse by integer bisection and evaluates the rational formulas
for both derivatives by outward integer rounding. Its continuous tests
bisect intervals until strict inequalities hold on the entire cover.
The last column reports lower bounds in millionths, rounded down.
