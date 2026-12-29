# Quantitative ordering of the large gaps

Use the units, rank bounds $q_i$ and notation of [the rank proof](gap_bound.md).
[Submission 13876, §6](https://github.com/gitchw/physics-commons-contributions/blob/4c57d3eea6b6da23e179e15ac6a75b7cbcf8511d/pc91309/proof.md)
already obtains strict outward ordering from 0.292 by comparing two
force sums at a particle. Here we propagate the force comparison
along the whole shorter group and bound the first two offsets on
the longer side.

**Theorem.** For all sufficiently large $N$, internal gaps of scaled length
at least $0.270$ occur only in two terminal strings, each of length
at most eight. Within each string, consecutive gaps increase by more
than $0.003$ toward the end. At the final step to the outermost gap
the increase is more than $0.017$, using the [end estimate](packing.md)
$>0.335$. Consequently all nonterminal internal gaps are strictly
smaller than the larger terminal gap minus $0.017$.

## Setup and force budgets

Otherwise take a violating sequence. For a nonterminal gap $d\ge D=0.270$
the rank proof gives a fixed shorter side length $2\le p\le12$ after
passing to a subsequence and orienting that side to the left. Work
in the limit seen from the left end as in [the edge proof](edge.md).
The limit equations below apply also to any such sequence of gaps.
Write $l_i$, $0\le i<p$, and $r_j$, $j\ge0$, for distances into
the groups from the two gap endpoints, starting at $l_0=r_0=0$.
Put $a_i=l_i-l_{i-1}$ for $1\le i<p$. Thus $a_i\le q_{p-i}$,
$d\le q_p$, $r_j-r_{j-1}\le q_{p+j}$, with caps constant after 13.
The rank proof at threshold $D$ gives, on both sides, lower offsets
$$
 v=(0,.196,.243,.271,.292,.308,.321,.332)
$$
extended constantly. This uses only its preliminary offset argument.
Write $f=k'$ and $h=k''$. Their sums at each of these points converge
absolutely. Moving any finite set of points rigidly gives zero total
cross force and nonnegative total cross curvature by
[finite variation](variations.md). The same holds for a single point.

The total positive cross force over $d$ equals the total negative
magnitude, bounded above by
$$
 -f(D)+2\sum_{j=1}^7 f^-(D+v_j)<.502 ,
 \qquad f^-(x)=\max(0,-f(x)).
$$
Indeed, pairs off both endpoint rows have distance at least $.662$,
and all terms after the first seven in either row are positive.
Use the shape and signs of $f$ in the rank proof. Our additional
scalar bounds are certified by [order_check.py](order_check.py).

### No short pair on the left

For a split within the left group the total positive cross force
is at most $.502+36(.01635)<1.14$, using at most 36 pairs internal
to the group and the global maximum bound on $f$. Thus the total
negative magnitude for the split is also below $1.14$. If its gap
is at most $.010$, that pair contributes curvature below $-200$.
For other pairs internal to the group use $h<1+25 f^-$. Across the
original gap $d$, the pairs crossing this split have $i\ge1$.
For $j=0$ use $h<1$ at distances at least $.466$. For $j\ge1$ use
$h<60 f$ at distances at least $.662$. The other contributions
are at most $36+25(1.14)+11+60(.502)<200$, impossible.
On $[.010,.200]$ we have $f<-1.14$, so every $a_i>.200$.

### Separation beyond the right endpoint

At the particle at offset $r_1$ into the right group, consider
$s_j=r_j-r_1$ for $j\ge2$. Stationarity gives
$$
 \sum_{j\ge2} f(s_j)=f(r_1)+\sum_{i=0}^{p-1}f(d+r_1+l_i).
$$
Here $.196\le r_1\le.346$, $.466\le d+r_1\le.669$.
By the shift comparison in (A) of the rank proof (the verified interval $[.270,.814]$ includes every shift $d+r_1$ here), $f^+(s_j)\le2.5 f(d+r_1+s_j)$
when $f(s_j)>0$, with $f^+=\max(f,0)$. Hence
$$
 \sum_{j\ge2} f^-(s_j)\le -f(.196)-f(.466)+2.5(.502)<2.60 .
$$
If any $s_j\le.010$ then its curvature is below $-200$.
The earlier particles contribute less than $21+12$ in total.
Use $h\le25 f^-$ through $.270$, then $h\le1+25 f^-$ to $.790$,
then $h<0$. There are at most $.502/.007$ terms in the middle
range since $f(d+r_1+s_j)>.007$ on it. Thus the remaining sum
is less than $33+25(2.60)+.502/.007<200$. This contradicts
the individual curvature test. Since $f<-2.60$ on $[.010,.150]$,
we obtain $r_j>r_1+.150$ for every $j\ge2$.

## Iterating the estimates

Use the following factors $A_p$, in order from $p=2$ to $12$,
$$
 100A_p=(100,135,160,190,205,225,240,255,265,275,285).
$$
For $x\ge.530$ we have
$$
 \sum_{i=0}^{p-1}f(x+d+l_i)\ \ge\
 \sum_{i=0}^{p-1}f(x+q_p+\cdots+q_{p-i})> A_p f(x).
$$
The first inequality uses decrease beyond $.790$. For the second,
check through 4 by subdivision, then use the increasing
$x^{7/3}f(x)$ and the smaller ratio $(4/(4+q_p+\cdots+q_{p-i}))^3$
for each term.

Starting from the lower bounds above, let $e$ be the current lower
bound on $a_1$, and $v_j$ those on $r_j$ for $j\le7$. Put
$$
 B_0=-f(D)+f^-(D+e),\qquad
 B=B_0+\frac{B_0+\sum_{j=1}^7 f^-(D+v_j)}{A_p}.
$$
Only $i=0,1$ can contribute negative terms to the first right
particle's force from the left, since $l_2>.400$ when present.
All negative contributions across the cut total at most the numerator
in the fraction. Applying the factor estimate to each $r_j$ with
$f(r_j)>0$ bounds $\sum_{j\ge1} f^+(r_j)$ by the fraction.
By stationarity at $r_0$, $\sum_{j\ge1} f^-(r_j)\le B$.
Raise the lower bound on $r_j$ to any tested $t\in[.196,.533]$
with $j f(t)<-B$ using the increasing branch, and enforce also
$v_j\ge v_1+.150$ for $j\ge2$. Retain all previous bounds.

For $i=0,\ldots,p-2$ in turn, use the identity at $l_i$
$$
 f(a_{i+1})=
 \sum_{b<i}f(l_i-l_b)+\sum_{j\ge0}f(l_i+d+r_j)
 -\sum_{b=i+2}^{p-1} f(l_b-l_i).
$$
Bound its right side from below. Truncate the middle sum after $j=500$
since the remainder is positive. Bound each distance by adding its
current lower bounds and its rank caps separately, with $v_j=v_7$
for $j>7$. On such intervals the minimum occurs at an endpoint.
For the maximum use the appropriate endpoint when the interval is
entirely below $.770$ or above $.780$, and $.01635$ otherwise.
This gives a new lower bound on $a_{i+1}$ by monotonicity on
$[.200,q_{p-i-1}]$, or a contradiction if the lower force already
exceeds $f(q_{p-i-1})$. All updates use a grid of step $10^{-5}$
and outward rounding. Repeat the two stages ten times or until
contradiction.

## Results

The program excludes ranks 9 to 12 in at most three rounds. In the
last pass at $i=0$, keeping $f(d)$ intact in the middle sum, the
lower bounds on $10^6(f(a_1)-f(d))$ rounded down at ranks 2 to 8 are
$$
 (55803,46267,35836,29195,24517,21752,19845).
$$
Thus $a_1>d$. As $h<6.3$ on $[.270,.393]$, the margin exceeds
$.003$. For rank 2 we have $a_1\ge.335$ by the end estimate.
If $a_1-d\le.017$, then $.310\le d\le.376$ and
$f(d+.017)-f(d)<.055$ by subdivision, impossible.
All these strict margins in the limit pass to the finite problem by
subsequences. Following successive gaps outward gives the asserted
strings. A gap below $.270$ is already more than $.017$ below either
terminal gap.
