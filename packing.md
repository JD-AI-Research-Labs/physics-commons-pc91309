# Local packing gives an end gap above 0.335

Use the [edge estimates](edge.md) and [rank bounds](gap_bound.md). We get a first improvement to $0.329$ from these alone. The [interior estimates](interior.md) sharpen it to $0.335$. Work in a subsequential limit from either end. Index from **zero** here, so the sites are
$0=x_0<x_1\le x_2\le\cdots$, counted with multiplicity. Write $G=x_1$. We already know $G>0.300$. Suppose $G\le0.335$ (otherwise we are done). The first position bounds supplied by the rank estimates are
$$
 x_i\le U_i,\qquad
 1000 U=(0,335,681,1004,1313,1612,1904,2191).
$$
Let $f=k'$ and $w(x)=-k(x+0.320)$. As in edge.md, $\sum_j w(x_j)\le1/2$. Also $w$ is positive and decreasing from $0.300$ onwards. At every occupied $y$,
$$
 \sum_j k(x_j-y)\le1/2,\qquad \sum_j f(x_j-y)=0 .
$$
These follow from the finite-change inequality and stationarity with local convergence. Write $R_n=1/2-\sum_{j<n}w(U_j)$. Then $\sum_{j\ge n}w(x_j)\le R_n$.

## A tail correction used twice

Set $z=4.100$ and $M(s)=\int_s^\infty -k(x)\,dx$. Let $q_i$ be upper bounds for the successive gaps $x_i-x_{i-1}$, given by a nonincreasing list with finitely many drops. Use the original first twelve bounds and $0.270$ from index 13. In the sharper version use all subsequent drops of $0.005$ from the interior proof as well. These fixed-rank bounds apply at every fixed index of the limit.

Put $s_0=0$ and $s_i=\sum_{j=1}^i q_j$, and let $b(x)=1/q_i$ on $[s_{i-1},s_i)$. For $x_i\le x<x_{i+1}$ we have $x<s_{i+1}$ and $b(x)\le1/q_{i+1}$. Thus the integral of $b$ over any such gap is at most one. For a function $J$ write
$$
 \mathcal B[J]=b(z)J(z)+\sum_{s_i>z}(q_{i+1}^{-1}-q_i^{-1})J(s_i).
$$
Only jumps matter. The weight starts at $b(z)=1/0.270$ because $s_{12}<z<s_{112}$.

For $T(x)=a w(x)+V(x)\ge0$ on $x\ge z$, with $a>0$, $V$ nondecreasing there and both terms integrable, we have
$$
 \sum_{x_j\ge z}T(x_j)\ge
 \mathcal B\left[s\mapsto\int_s^\infty T(x)\,dx\right]-a w(z).
 \tag{1}
$$
Indeed the functional on the right before subtracting $aw(z)$ is $\int_z^\infty b(x)T(x)\,dx$. Integrate one gap at a time, using its right endpoint $v$. With $u$ the left endpoint clipped at $z$, $T(x)\le T(v)+a(w(u)-w(v))$ throughout. This gives (1) by telescoping, including in the presence of ties.

## A budget around every occupied site

For $Y=1.100,1.125,\ldots,3.300$, put $r=1+1.62Y$. The certificate verifies
$$
 k(s)+r w(Y+s)>0\quad (s\ge0),\qquad
 k(s)+0.02>1-s/\eta\quad(0\le s\le\eta),\quad
 r w(Y+\eta)>0.02,\qquad\eta=0.160.
$$
Hence for $0.300\le y\le Y$ and $x\ge0.300$, the function $K_y(x)=k(x-y)+r w(x)$ dominates $(1-|x-y|/\eta)_+$. Use $x\le Y+|x-y|$ and monotonicity of $w$.

Take a labeled site $y$ of index at least $n\ge1$, with $y\le Y$ and the first $n$ positions all below $z$. Its own term is $1+r w(y)$. Each of the $n$ earlier distinguished sites has $k(x_j-y)\ge-0.024$. For $x\ge z$ use $K_y(x)\ge k(x-Y)+r w(x)$, since $z-Y\ge0.800$ and $k$ increases there. This lower bound is nonnegative by the preceding inequality. Applying (1) to it yields
$$
 \sum_{\substack{j\ge n,\ x_j<z\\ j\ne\mathrm{index}(y)}} (1-|x_j-y|/\eta)_+
 \le D(Y,n)
 =-\tfrac12+0.024n+r(R_n-w(Y))
 -\mathcal B[s\mapsto r M(s+0.320)-M(s-Y)]+r w(z).
 \tag{2}
$$
The same upper bound applies to the sum of the actual $K_y$ terms on the left. In particular for $1\le i\le6$ take $n=i$, $y=x_i$ and $Y$ the smallest available grid point at least $U_i$. The bound $D(Y,i)<k(0.025)$ then shows $x_{i+1}-x_i>0.025$, using the decrease of $k$ near zero.

## First seven gaps

For $i=1,\ldots,6$, use respectively $a_i=1.38,1.71,2.03,2.36,2.69,3.02$. The certificate checks $f(s)\le a_i w(U_i+s)$ on the positive axis. Thus $f^+(x-x_i)\le a_iw(x)$ for $x\ge x_i$. On $x\ge z$ the surplus $a_iw(x)-f^+(x-x_i)$ dominates $a_iw(x)-f(x-U_i)\ge0$, as $f$ decreases there. By (1),
$$
 \sum_{j>i} f^+(x_j-x_i)\le
 P(U_i,i+1,a_i),\qquad
 P(Y,n,a)=aR_n-\mathcal B[s\mapsto aM(s+0.320)+k(s-Y)]+a w(z).
$$
Here $-f(x-U_i)$ is nondecreasing on the integration interval.

Let $L_0=0$ and let $L_1$ be an established lower bound for $G$. Recursively,
$$
 -f(x_{i+1}-x_i)\le
 B_i=P(U_i,i+1,a_i)+\sum_{j<i}f^-(L_i-L_j).
$$
Indeed, the bounds on the **individual gaps** give $x_i-x_j\ge L_i-L_j$. On all these distances $f^-$ is nonincreasing, as the successive lower bounds exceed $0.060$. Take $L_{i+1}=L_i+b$ with $b$ the largest certified thousandth between $0.060$ and $0.533$ where $-f(b)>B_i$. The certificate verifies $-f(s)>6>B_i$ on $[0.025,0.060]$ and $f$ increases from $0.060$ to its positive maximum. The gap therefore exceeds $b$. This proves the claimed separate lower bounds by induction.

## A weighted count of all later sites

Set $\theta=0.40$, $A(x)=f(x)-\theta w(x)$. We have $A(x)\le0$ for $x\ge3.300$. For the endpoint stationarity equation, extract the weight of the first two sites and apply (1) to $-A$ from $z$ onwards. This gives
$$
 -f(G)\le P(0,2,\theta)
 +\sum_{i=2}^6 A(x_i)
 +\sum_{i\ge7,\ x_i<3.300} A^+(x_i).
 \tag{3}
$$

For $L_7\le x<3.300$ take $Y$ to be the next strictly larger grid point of step $0.025$. Choose a nonnegative nonincreasing step function $p$ majorizing
$$
 \frac{A^+(x)}{1-D(Y,7)/2}.
$$
The certificate verifies that the denominator is positive and takes a running maximum from the right of upper bounds on consecutive cells of width $0.001$.

For any $u$ with $L_7\le u\le x_7$, list the sites in the last sum of (3) as $y_1,\ldots,y_J$. Put $d_j=\min(\eta,y_{j+1}-y_j)$ between successive sites, and $d_0=d_J=\eta$. Applying (2) to the nearest listed neighbors, including any ties, gives
$$
 2\eta A^+(y_j)\le p(y_j)(d_{j-1}+d_j).
$$
In the sum over $j$, the part $\sum_j p(y_j)d_{j-1}$ is bounded by the integral of $p$ from $u$ to $3.300$ plus $\eta p(u)$, by right-endpoint comparison. The other part $\sum_j p(y_j)d_j$ is at most the same quantity, by shifting indices and telescoping the differences $p(y_j)-p(y_{j+1})$ against $d_j\le\eta$. Consequently
$$
 \sum_{j=1}^J A^+(y_j)\le
 \eta^{-1}\int_{u}^{3.300}p(x)\,dx + p(u) .
$$
The empty list gives zero.

## Retaining the separate gap bounds

Use a grid of width $0.001$ and let $V_7(u)$ denote the last upper bound at grid points $u$. Let $a(v)$ bound $A$ above on $[v,v+0.001]$. For $i=6,5,\ldots,2$ compute
$$
 V_i(u)=\max_{u\le v\le U_i}
 \left(a(v)+V_{i+1}(v+L_{i+1}-L_i)\right)
$$
over grid points, for $L_i\le u\le U_i$. If $x_i\ge u$, rounding $x_i$ down to $v$ gives $x_{i+1}\ge v+L_{i+1}-L_i$. Thus (3) gives
$$
 -f(G)\le P(0,2,\theta)+V_2(L_2).
$$

The following rows give strict bounds for this last right-hand side. Every displayed ceiling is strictly less than $-f$ at the new gap bound, so the increase of $f$ proves the improvement.

| Rank list | Starting lower bound | $1000(L_2,\ldots,L_7)$ | Ceiling | New lower bound |
| --- | ---: | --- | ---: | ---: |
| Original | 0.300 | 538, 741, 918, 1074, 1211, 1330 | 0.195615 | 0.329 |
| Extended | 0.300 | 542, 750, 933, 1095, 1239, 1366 | 0.180554 | 0.334 |
| Extended | 0.334 | 589, 805, 994, 1161, 1309, 1439 | 0.178813 | 0.335 |

Hence $G>0.335$. By subsequence compactness both actual end gaps eventually obey the same strict bound.

## Certificate

Run the rank, edge and interior certificates, then the accompanying Python file. It uses the same $M,J$ witnesses for the extended list as the interior proof, rechecking each strict surplus. Both integral corrections are rounded down to multiples of $10^{-10}$. On compact intervals the checks use rational enclosures, the single minimum of $k$ on the positive axis and the force shape from the rank proof. On each cell $a(v)$ uses the upper bound for $f$ at the appropriate endpoint or $0.01635$ in the turning region, and a lower bound for $w$ at the right endpoint. For $s\ge4$ the estimate from the edge proof gives $-k(s)\le(1+c/4)^{4/3}(-k(s+c))$ and $f(s)\le(-k(s))/3$ for the required positive shifts $c$. The program checks the resulting inequalities by cubing.
