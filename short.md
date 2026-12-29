# Short gaps and multiplicities

Use $D_i,M,L,T,K,\mu,H,b_n$ from [the large-spacing calculation](bulk.md). All bounds are uniform over global minimizers. In this direction we prove
$$
 \frac1N\sum_{i<N}(1-D_i)_+^3=O(L^{-3/2}),\qquad
 \frac1N\sum_{i<N}(1-D_i)_+^2=O(L^{-5/4}).                         \tag{1}
$$
In particular the number of repeated phases beyond the first copy at each site is $O(N L^{-3/2})$. These estimates do not rule out coincidences.

## Low frequencies

Write $f=F_K*\mu$ and $I$ for the Fejér smoothing and enlarged interval in [Zhang and Cui, §§5–7](https://github.com/DelicateNorman/quiet-synchrotron-arc/blob/5aea23851fabcb69fdd8b50312f68b970d977014/proof.md). Put $g=f-L{\bf1}_I$. Retaining the discarded quadratic term in their (19) gives
$$
 \sum_{n\ne0}|n|^{1/3}|\widehat g(n)|^2=O(L^{1/3}).
$$
Indeed their (11) bounds the total energy by $A(L)+O(T^{1/3})$. With $U=O(1)$ already proved in §7, the lower estimate after (19) bounds it below by $A(L)+\mathcal E(g)-O(T^{1/3})$ when the exact quadratic remainder is kept. Use $a_n\asymp n^{1/3}$ and $T\asymp L$. Also $|\widehat g(0)|=\big|1-L\,|I|\big|=O(1/L)$, with $|I|$ denoting length.

Consequently $\int_{\mathbb T}|g|^3=O(L^{1/2})$. Here is a short argument. Let $A^2$ be the sum of the preceding weighted squares including the constant with weight one. The Fourier sum through $|n|\le R$ has supremum at most $C A R^{1/3}$ for $R\ge1$ by Cauchy–Schwarz. For $u\ge 2CA>0$ take $R=(u/(2CA))^3$. Chebyshev bounds the measure where $|g|>u$ by $4u^{-2}\sum_{|n|>R}|\widehat g(n)|^2$. Multiplying by $3u^2$ and integrating in $u$ gives at most $C' A\sum |n|^{1/3}|\widehat g(n)|^2$. The initial range costs $O(A^3)$ as well. If $A=0$ the claim is immediate.

## A test adapted to a short pair

Put $S(y)=\sin(\pi y)/(\pi y)$, with $S(0)=1$. For $d\in[0,1]$ use
$$
 W_d(y)=\frac{(S(y)+S(y-d))^2}{2(1+S(d))}.
$$
Each has integral one by the Fourier rectangle formula, is nonnegative, and is bounded by $C/(1+y^2)$ uniformly in $d$. We have
$$
 W_d(0)+W_d(d)=1+S(d)\ge1+c(1-d).
$$
This is also valid when $d=0$ and there are two labeled particles at one location. The transforms and their derivatives in $d$ satisfy
$$
 |\widehat W_d(s)|+|\partial_d\widehat W_d(s)|\le C(1-|s|)_+,
$$
by the overlap length of two unit frequency intervals in the convolution formula. Differentiation adds bounded factors because the intervals defining the two original rectangles have frequencies in $[-1/2,1/2]$ and $1+S(d)\ge1$.

On the circle of length $M$ put $P_d(u)=\sum_{j,k} W_d(y_j-u+kM)$ with $y_j=M x_j$ and $k\in\mathbb Z$. Split it using $\mu=f(x)dx+(\mu-f(x)dx)$ in the original coordinate. The first contribution is bounded above by
$$
 1+\frac{C}{L}\int_{\mathbb R}\frac{|g((u+v)/M)|}{1+v^2}\,dv,
$$
by the substitution $v=Mx-u$ with periodic extensions. Partition the scaled circle into $\lceil M\rceil$ equal cells $J$, of lengths between $1/2$ and one. Let $A_J$ denote the supremum of this excess bound (the integral including $C/L$) over $u\in J$. Then
$$
 \sum_J A_J^3\le C M L^{-3}\int_{\mathbb T}|g|^3=O(NL^{-3/2}).       \tag{2}
$$
Indeed changing $u$ by at most one changes the majorizing weight at fixed source point by a bounded factor. Thus the supremum is bounded by a constant times the cell average. Apply Jensen to the integrable averaging kernel and integrate over one period.

## The remainder

Call the second contribution $Q_d(u)$. Its Fourier coefficients are
$$
 L^{-1}\widehat W_d(-n/M)\min(1,|n|/K)\widehat\mu(n).
$$
We claim that $B_J=\sup_{u\in J,\,0\le d\le1}|Q_d(u)|$ satisfies
$$
                         \sum_J B_J^2=O(N/L^2).                     \tag{3}
$$
For $K<n\le M$,
$$
                    (1-n/M)^2/b_n=O(L^{-4/3}).
$$
For $n/N\ge L/2$ use the same band-edge estimate as in (3) of the large-spacing calculation. For $K<n\le N$ use $b_n\gtrsim K^{1/3}$, and for $N<n<NL/2$ use $b_n\gtrsim N^{1/3}e^{-L/3}$. Thus the sum of the squared multipliers before $L^{-1}$ times $|\widehat\mu(n)|^2$ on the high part is $O(L^{-4/3}H)=O(L^{-1})$. On $1\le n\le K$ it is $O(K^{-1/3}L^{4/3})$, by $(n/K)^2/b_n\lesssim K^{-1/3}$ and the bound $O(L^{4/3})$ on the total weighted Fourier sum. The estimates include the derivative in $d$ as well.

Parseval now gives
$$
 \int_0^1\int_0^M (|Q_d|^2+|\partial_d Q_d|^2)\,du\,dd
                   =O(M L^{-3}).
$$
Each cell supremum squared is bounded by a constant times the integral over the cell and $0\le d\le1$ of these squares and the squares of their first $u$ derivatives (apply the one-dimensional fundamental theorem and Cauchy–Schwarz in each variable). After summing, the derivative integrals cost at most an extra factor $4\pi^2$ by bandwidth one. This proves (3).

## Counting every particle

If the number $n_J$ of particles in a cell exceeds a sufficiently large absolute constant, test $P_0$ at the midpoint. The lower bound $(4/\pi^2)n_J$ follows from $W_0=S^2$. The upper bound $1+A_J+B_J$ then gives $n_J\lesssim A_J^3+B_J^2$ in these cells, since at least one of $A_J,B_J$ is at least a fixed positive multiple of $n_J$. Charge at most one unit per particle here.

In the other cells, for each gap $D_i=d<1$ starting in $J$, test $P_d(y_i)$. The two labeled endpoints give $1+c(1-d)\le1+A_J+B_J$. Thus $(1-d)^3\lesssim A_J^3+B_J^2$ since $1-d\le1$. The number of such tests per cell is bounded. Equations (2) and (3) prove the first bound of (1). Cauchy–Schwarz between the first and third powers, using the mean absolute deviation already proved, gives the second.
