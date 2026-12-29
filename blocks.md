# Sparse matching blocks determine the edge

Let $0=x_1\le x_2\le\cdots$ and $0=y_1\le y_2\le\cdots$ be
two [limiting edge profiles](tail.md) counted with multiplicity.
They have the common upper gap bound $D=0.393$. Suppose there are
arbitrarily large integers $M$ with start indices $i,j$ that can
change independently from one block to the next, and
$$
 i+j=O(M(\log M)^\theta),\qquad
 \max_{0\le l<M}|(x_{i+l+1}-x_{i+l})-(y_{j+l+1}-y_{j+l})|
                         \le e^{-c\sqrt M}
$$
for fixed $c>0$ and $0\le\theta<1/3$. Then the two profiles agree
everywhere. There is no assumption on the gaps off these blocks.
This allows omitting arbitrarily many ranks between the blocks.
We do not know that every two limits admit such matches.

The proof also gives quantitative control of the first gap for pairs
of profiles varying with $M$. First we state the condition in terms
of physical length in the scaled coordinate.
## A physical-distance criterion

For each block put $A=\max(x_i,y_j)$ and translate each profile to
the right by $A-x_i$ or $A-y_j$, respectively. One shift is zero.
Continue to use $x,y$ for the shifted coordinates. Set
$$
    L=\min(x_{i+M},y_{j+M})-A,\qquad R=A+L/2 .
$$
It suffices that $R\to\infty$ and all matched positions satisfy
$|x_{i+l}-y_{j+l}|\le e^{-P}$ for $0\le l\le M$, where
$$
   T=\frac{L\min(L,P)}{R^{3/2}}\longrightarrow\infty.       \tag{1}
$$
This criterion also applies to exact matching by setting $P$ arbitrarily
large. Here $L\le2R$.

To check the stated rank criterion use the [count theorem](profile.md).
Both original right endpoints are $O(M(\log M)^{\theta-1})$.
Each block contains at least $M$ labels, so applying the interval
estimate up to its right endpoint gives length at least $c'M/\log M$,
since the count error is $o(M)$. Thus $R=O(M(\log M)^{\theta-1})$
and we may use $P=c\sqrt M-\log M$ by summing the gap errors.
We get $T\gtrsim (\log M)^{(1-3\theta)/2}$. For $\theta=0$ the
same proof works even with gap error $e^{-P_M}$ whenever
$P_M\sqrt{\log M/M}\to\infty$.
Before applying the following proof, discard the initial quarter
of the matched block in **physical distance** in both lists. More
precisely start the comparison at the first paired index for which
$x\ge A+L/4$, align there by a fresh right shift of the earlier
coordinate, and keep the original final index. The old alignment changes
by at most $e^{-P}$, so matched errors are at most $2e^{-P}$ and the new
length is $3L/4+O(D+e^{-P})$. Since each original start has advanced by
a distance tending to infinity and the new center is comparable with R,
(1) still holds. This preliminary trimming can always be done before
the proof, so that both unshifted block starts tend to infinity.

## Many nearly vanishing force samples

Remove the two matched finite blocks, endpoints included, from their
respective lists. Write $\Delta_R$ for the signed difference of the
remaining measures. Its support is at distance at least $L/2$ from R,
and its weighted total variation is uniformly bounded because all
shifts are to the right. On $|z-R|<L/2$ use the physical branches of
$$
                   F_R(z)=\int k'(z-t)\,d\Delta_R(t).
$$
Here and below physical means real on the appropriate real ray before
continuation. The only possible finite branch singularities or poles of
the force kernel are $\pm i/(3\pi)$ and 0, by the cubic relation
$v^3+3v=6\pi z$ and the explicit rational formula. The extra point
zero accommodates denominator zeros on nonphysical sheets.
For $|z|\ge1$ **all** three branches satisfy
$|k'(z)|\le C|z|^{-7/3}$, since $|v|\asymp |z|^{1/3}$ at infinity,
$dv/dz=2\pi/(1+v^2)$ and $k=O(v^{-4})$ rational in v.
In particular $F_R$ is analytic and bounded by $C(1+R)^{4/3}$ on
$|z-R|\le 3L/8$ for large R, by
$1+t\le(1+|z|)(1+|z-t|)$.

At every matched x in $[R-L/16,R+L/16]$ the stationary forces of the
two full configurations at the corresponding x and y vanish. Evaluating
both instead at x costs $O((1+R)^{4/3}e^{-P})$ by the second derivative
estimate in tail.md, uniformly in the translations. Removing both
blocks costs the same bound, using paired differences, bounded $k''$
and at most $O((1+R)^{4/3})$ atoms in the matched blocks. Thus
$|F_R(x)|\le C(1+R)^{4/3}e^{-P}$.

Take $s=\lfloor\epsilon\min(L,P)\rfloor$ with small fixed
$\epsilon>0$. By the upper gap bound, one can take s distinct matched
x's in this interval with ordered separations at least $L/(32s)$:
choose equally spaced targets in the middle half, at spacing $L/(16s)$,
and take the first x at or after each, using $D\le L/(32s)$.
The interpolation polynomial through these values is bounded by
$C(1+R)^{4/3} e^{-P} C_0^s$ for $|z-R|\le L/8$. Indeed the numerator
products are bounded by $(3L/16)^{s-1}$, the denominator products by
at least
$(L/(32s))^{s-1}(j-1)!(s-j)!$
at node j, and summation gives the bound by the factorial estimate.
On the circle of radius $3L/8$ the interpolation remainder formula
(Cauchy integral with the nodal polynomial) gives a bound
$C(1+R)^{4/3}(3/5)^s$ on the same small disk, by the ratio of
distances to every node. Choose $\epsilon$ so small that
$\epsilon\log C_0<1/2$. Condition (1) implies $s\gg\sqrt R$, with
diverging ratio. Hence for some fixed $c_1>0$
$$
                 |F_R(z)|\le e^{-c_1s}\quad (|z-R|\le L/8).  \tag{2}
$$

## Passing from a moving gap to a fixed observation point

Use $z=-\zeta^2$ on the half-plane $\Re\zeta>1$. For $t\ge0$ one has
$|z-t|\ge1$: if $\Re z\le0$ then $|z|\ge1$, otherwise
$|\Im z|>2$. Thus each force term has three single-valued analytic
branches there by simple connectivity and the absence of the exceptional
values. Use the branch agreeing with (2) at
$z_R=R+iL/16$, $\zeta_R=\sqrt{-z_R}$ with positive real part.
This is available for large R since
$$
         U_R=\Re\zeta_R\asymp L/\sqrt R\to\infty,
         \qquad |\zeta_R|\asymp\sqrt R.
$$
The continued sum divided by $C(1+\zeta)^3$ defines an analytic function
$H_R$ on that half-plane of modulus at most one by the all-branch bound
and the uniform weighted count. On the disk of radius $r_R=\delta U_R$
about $\zeta_R$, for a small absolute $\delta>0$, the map
$-\zeta^2$ stays inside $|z-R|\le L/8$, so (2) implies
$|H_R|\le e^{-c_1s}$ there.

The positive Green function
$$
 g_R(\zeta)=\log\left|
       \frac{\zeta+\overline{\zeta_R}-2}{\zeta-\zeta_R}\right|
$$
vanishes on the line $\Re\zeta=1$, tends to zero at infinity and
is bounded above by a fixed constant C on the circle of radius $r_R$.
By the maximum principle applied to
$\log|H_R|+(c_1 s/C) g_R$ outside that disk,
$$
               \log |H_R(\zeta)|\le -(c_1 s/C)g_R(\zeta).
$$
For each fixed $\Re\zeta>1$ and large R the Green function is bounded
below by $c_\zeta L/R^{3/2}$, since its doubled value is
$\log(1+4(\Re\zeta-1)(U_R-1)/|\zeta-\zeta_R|^2)$.
By (1), $H_R(\zeta)\to0$.

## Identifying the branch and the sources

Pass to a subsequence on which the same original profile stays at zero
and the other translation converges in $[0,\infty]$. At a fixed point
in the part of the image with $\Im z>0$ and $\Re z>0$ we
necessarily have $\Im z>1/(3\pi)$. For every
fixed source t remaining bounded, it eventually lies to the left of the
moving gap by the preliminary trimming. The limiting branch is the one
continued from the positive real argument into the upper half-plane
$\Im(z-t)>1/(3\pi)$. Indeed the physical root continues first in
$\Re(z-t)>0$ from the real interval to $z_R$. One can join $z_R$
to the fixed observation point within
$\{\Re z>0,\ \Im z>2\sqrt{1+\Re z}\}$, the connected part of
the image with both parts positive. This lies above all branch values
and selects that same continued branch. The kernels are uniformly
summable on compact subsets at height above $1/(3\pi)$ by the weight
bound, with the original unshifted lists supplying a summable majorant
for right shifts.

Consequently on the indicated open set the limiting continued force is
that of the difference of the two full profiles with the limiting
translation, omitting the translated profile if the shift tends to
infinity. It vanishes identically by the Green function estimate,
hence throughout $\Im z>1/(3\pi)$ by holomorphic uniqueness.

A nonzero unmatched point mass at t makes this impossible. Approach
$t+i/(3\pi)$ from the right and above. For the source at t the
positive-ray branch tends to the double root $v=i$, rather than the
simple root $-2i$. On $\Re(z-t)>0$ the physical root has positive
real part by continuity and the cubic. At the simple root the derivative
is $-2\pi/3$, so along $z-t=i/(3\pi)+(1+i)\epsilon$, $\epsilon\downarrow0$,
the simple root has negative real part. At $v=i$ the rational kernel
has a pole of order three with nonzero numerator, and the force has a
pole of order five in v. All other terms stay bounded by local
finiteness and summability. This contradiction proves equality of
the two limiting measures. Neither can be absent, and their leftmost
points force the translation to be zero. Thus the original lists agree
at every rank. The argument also forces the aligning translations to
tend to zero along the complete sequence.
## Profiles varying with the block

The two profiles may vary with each block. Under (1), their aligning
translations still tend to zero and
$$
          \max_{1\le n\le J}|x_n-y_n|\longrightarrow 0
$$
for each fixed $J$ in the original coordinates.

Indeed the family has a common upper gap bound and uniformly bounded
$\int(1+x)^{-4/3}d\nu(x)$ by [the density bound](density.md)
and lower semicontinuity. The count theorem is uniform.
Interpolation and the Green estimate use only the common bounds.
The preliminary trimming guarantees that the retained block starts
in both original lists tend to infinity.
On any subsequence, extract a further subsequence where all unshifted
coordinates at fixed ranks converge for both lists, by diagonal
compactness ($0\le x_n,y_n\le D(n-1)$). The lower position bound gives
locally finite limiting lists, both starting at zero. Also extract
convergence of the nonnegative aligning shifts in $[0,\infty]$ with
one side fixed. In the last analytic-continuation step above,
for a fixed source rank that side's branch is the positive-ray branch
whenever the translated source remains bounded, as before. If the
translation diverges its contribution goes to zero by the all-branch
estimate. Passing to the infinite sums is uniform on compacta in the
indicated open set, since for large n the bound is at most
$C(1+x_n)^{-7/3}\le C' n^{-7/4}$, and likewise on the other side.
The same isolated singularity argument forces the limiting translation
to vanish and the two limiting lists to coincide. This proves the
uniform assertion by subsequences.

## Exponential stability of the first gap in the propagation parameter

As above, use $T=L\min(L,P)/R^{3/2}$. Then the discrepancy of
the **first gaps** is $O(e^{-cT})$ for some fixed $c>0$.
The same is true of the aligning displacement. Quarter trimming changes
either T by at most fixed factors and the displacement by $O(e^{-P})$.

Here are details. In the fixed upper open set of the branch argument above, on any
closed disk therein, the unnormalized exterior force is
$O(e^{-cT})$ by the Green estimate uniformly on that disk. The first
two sites are isolated uniformly from each other and the rest. The
first gap is at least 0.300, and the next at least 0.229 by the offsets
at threshold 0.299 in the rank and edge proofs.

By stability the two copies of each of the first two sites in the
translated lists have separation tending to zero. Fix either such
pair, with coordinates p and $p+e$. Put $a=1/(3\pi)$. Take a small
fixed radius r, with $r<a/4$ and $r<0.02$. Continue the exterior
force from the fixed upper disk to $z_0=p+i(a+r)$ along a straight
segment, and then once around the circle centered at $p+ia$ of
radius r. For large blocks both selected branch points, and no
others or poles, lie inside the circle. Along the path all branches
are uniformly bounded on fixed-radius neighborhoods by the separation
from the exceptional points and the uniform weighted count. The path
has bounded length since p is bounded. Hence both the initial and
the final values at $z_0$ are $O(e^{-c'T})$. Explicitly cover the
path consecutively by a bounded number of disks of radius $4b$ free
of exceptional points, stepping at most b, starting with a disk of
radius b inside the initial fixed disk. Hadamard's three-circle
inequality at radii $b,2b,4b$ halves the exponent at most at each step.
The estimates apply sheet by sheet along the continuation.

All other terms return unchanged. For the selected terms the loop
exchanges the two local branches at their simple branch values.
Thus $J(ir)-J(ir-e)=O(e^{-c'T})$, where J is the difference of the
two force branches in the local coordinate $z-t-ia$ near ir, taken
in the same order for both sources by continuation from above.
The Puiseux expansion at the double cubic root gives
$J(w)=C w^{-5/2}+O(w^{-3/2})$ with $C\ne0$, because the pole in v
has odd order five. Its convergent expansion may be differentiated.
For sufficiently small fixed r, $J'(ir)\ne0$, so $|e|=O(e^{-c'T})$.
Subtract the two estimates to recover the first gap.
