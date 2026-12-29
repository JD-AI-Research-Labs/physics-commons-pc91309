# Fixed-rank bounds farther inside the bunch

Measure distances in units of $1/N$ turn after removing the longest
empty arc. The rank of a gap is the smaller number of particles on
either side, counting repetitions, with no cap.

**Claim.** For all sufficiently large $N$, uniformly over global
minimizers, the following strict upper bounds hold.

| Minimum rank | Scaled gap below |
| ---: | ---: |
| 13 | 0.270 |
| 1,313 | 0.225 |
| 4,113 | 0.200 |
| 9,713 | 0.180 |
| 36,013 | 0.160 |

In particular the number of internal spacings of at least $0.160/N$
turns is at most 72,024. The first row is from the [rank proof](gap_bound.md).
This result leaves open whether every sequence of gaps whose ranks
diverge tends to zero in the scaled coordinate.

## Two budgets at a cut

Consider any sequence of internal gaps with scaled lengths converging
to $G\in[0.160,0.270]$. Center at their midpoints. By the
[local density](density.md) and [variation](variations.md) results,
after extraction there is a locally finite limiting configuration
with the actual potential $k*\nu$ and no extra constant. Its two
distinguished endpoints are separated by $G$. On the respective
sides write the nondecreasing offsets from these endpoints as
$l_0=r_0=0$ and $l_i,r_j$ for positive indices as available.
Other particles coincident with an endpoint are initially allowed.
Write $f=k'$ and $h=k''$.

For $c=0$ or $0.048$ define
$$
 \Phi_c(x)=-0.4 k(x+G/2)-f(x)+f(G+x)-c[h(x)+h(G+x)],
 \qquad
 B_c=0.2+0.8k(G/2)-2f(G)+2c h(G).
$$
Summing over the offsets on **both** sides, excluding just the two
distinguished particles, gives
$$
                       \sum_x\Phi_c(x)\le B_c.                  \tag{1}
$$
In fact the midpoint potential is at least $-1/2$. Stationarity of
both endpoints gives $\sum_x[f(x)-f(G+x)]=2f(G)$.
Nonnegative second variations at those same particles, excluding the
self term in each case, give $\sum_x[h(x)+h(G+x)]\ge-2h(G)$.
These identities and inequalities pass to the limit by the convergence
with two derivatives. The sums are absolutely convergent.

The following scalar bounds are verified below.
* $\Phi_{0.048}>0$ everywhere on the nonnegative axis, and
  $\Phi_{0.048}>8.8>B_{0.048}$ on $[0,0.035]$.
* $P=\Phi_0$ is positive on $[0.035,\infty)$ and
  $P>5.3>B_0$ on $[0.035,0.080]$.

Apply (1) first with $c=0.048$, then with $c=0$. Every offset other
than the distinguished two is greater than $0.080$. Consequently
$$
 A=\sum_{i>0}P(l_i)\ge0,\quad D=\sum_{j>0}P(r_j)\ge0,\quad
 A+D\le B_0,\qquad AD\le B_0^2/4.                                \tag{2}
$$

## Lower bound on the force across the cut

The remaining scalar tests are
$$
 \begin{aligned}
 f(G+x)+0.15 P(x)&\ge 0.010 &&(G+x\le0.780),\\
 f(G+x+y)+0.008 P(x)P(y)&\ge 0.010 &&(G+x+y\le0.780)
 \end{aligned}                                                    \tag{3}
$$
for $x,y\ge0.080$. Charge the first penalty when exactly one of
$i,j$ is positive and the second when both are positive.
Thus the total penalty over *all* pairs across the cut is at most
$$
                      0.15 B_0+0.002 B_0^2.                       \tag{4}
$$
After charging, every pair other than $(0,0)$ has nonnegative force,
since $f$ is positive and decreasing beyond $0.780$.

Fix $s,r$ with $0.160\le s\le G\le r\le0.270$ and an integer $R\ge2$.
Suppose both sides contain at least $R$ particles and every intervening
spacing among the first $R$ on either side is at most $r$.
For $n=i+j+1$ from 2 through $R-1$, each of the $n$ pairs has
distance at most $nr$. Its force after the penalty is at least
$$
 U_n(r)=
 \begin{cases}
 0.010,&nr<0.780,\\
 \min\{0.010,f(nr)\},&nr\ge0.780.
 \end{cases}
$$
At finite $N$ the unmodified force across the cut is zero by
stationarity under translation of one group. In the limit retain the
first $R$ particles on each side and all particles of offset at most
one. More precisely choose a fixed cutoff greater than $1+R$ with no
limiting atoms at its boundary on either side, retaining all pairs of
particles within those respective cutoffs. The rank bounds guarantee
the first $R$ particles lie inside. The retained set has bounded
cardinality and converges after extraction. Every omitted force at
finite $N$ is nonnegative by the force sign from the rank proof
(all distances are within the occupied arc). Thus the retained
unmodified sum is at most zero in the limit. Apply (2)–(4) to these
pairs and use $f(G)\ge f(s)$ to obtain
$$
             f(s)+\sum_{n=2}^{R-1}n U_n(r)
                    \ \le\ 0.15 B_0+0.002 B_0^2 .                \tag{5}
$$
In particular there is no need to pass an infinite double sum to
the limit.

## Finite induction on rank

Use $s$ running from $0.265$ down to $0.160$ in steps of $0.005$
and $r=s+0.005$. The certificate chooses $M,J$ with $R=MJ^3$,
$Mr\ge0.780$ and $0<f(Mr)<0.010$. For $n\ge M$ use the monotonicity
of $x^{7/3}f(x)$ in the rank proof. Integration of $x^{-4/3}$ gives
$$
 \sum_{n=M}^{R-1} n U_n(r)
 \ge M^{7/3} f(Mr)\sum_{n=M}^{R-1}n^{-4/3}
 \ge 3M^2 f(Mr)(1-1/J).
$$
For each step this lower bound, together with the terms through
$M-1$ and $f(s)$, exceeds the upper bound in (5) by more than
$0.020$, uniformly for $G\in[s,r]$.

If the preceding bound $r$ holds from rank $p$ onwards, then the
new bound $s$ holds from rank $p+R$ onwards. Otherwise take a sequence
of violations, so $G\in[s,r]$ after extraction. The first $R$
particles on either side exist and their intervening gaps have rank
at least $p$. Their limiting spacings are at most $r$, contradicting
(5). Starting with $p=13$ and $r=0.270$ proves the table. Ranks below
36,013 account for at most twice 36,012 internal spacings.

## Exact verification

Run **python3.11 -IB interior_check.py** with the files
[gap_certificate.py](gap_certificate.py) and [edge_check.py](edge_check.py)
from the earlier proofs. The checker uses their rational kernel
enclosures. It also checks $h>0$ on $[0.160,0.270]$, extending the
force monotonicity already known up to the positive maximum between
$0.770$ and $0.780$. Thus the minimum of $f$ on any interval to the
right of $0.160$ occurs at an endpoint. The maximum of $k$ on a
positive interval is also at an endpoint by the sign change of $f$.

For $x$ in intervals of length $0.001$ up to $0.800$ the program
bounds the individual terms of $\Phi_c$ using these endpoint rules
and direct interval arithmetic. The range of $x+G$ for $h$ is
covered by intervals of length $0.001$. On $[0.800,4]$ both
curvatures are negative, and the same endpoint bounds suffice for
$P$. Beyond 4 the [edge proof](edge.md) gives
$$
 f(x)\le \frac4{3x}(-k(x)),\qquad
 -k(x)\le(1+0.135/x)^{4/3}(-k(x+G/2)).
$$
The product of the two factors is below $0.4$, so both weights stay
positive. For (3) the lower endpoint of the distance interval comes
from $G\ge0.160$ and the left ends of the offset cells. The upper
endpoint can be taken to be $0.780$. The budgets use intervals
of length $0.001$ in $G$. All force totals use lower enclosures
on the left and upper enclosures on the right of (5).
