# Uniqueness given the asymptotic tail at an edge

Consider limits viewed from an end of the occupied arc, with the axis
pointing into the bunch. Use the high-density lemma and the finite
variation result in [density.md](density.md) and [variations.md](variations.md). In particular any
such limit is a locally finite integer measure
$\nu=\sum_{n\ge1}\delta_{x_n}$ with
$0=x_1\le x_2\le\cdots$, counted with multiplicity,
$\int(1+x)^{-4/3}d\nu(x)<\infty$, and potential $h_\nu=k*\nu$.
It has infinitely many sites since the occupied interval tends to
infinite scaled length and all consecutive gaps are bounded above.
Thus $x_n\to\infty$ and $x_n=O(n)$. We have $h_\nu'(x_n)=0$ and
$$
 2\int h_\nu\,d\sigma + E_k(\sigma)\ge0
$$
for every finite integer change supported at finitely many sites
that preserves nonnegativity. The same statements hold after a fixed
translation, with the left endpoint translated accordingly.

## Claim

Let $x_n,y_n$ be two such ordered lists, each starting at zero. If,
for some integer $d$, some $c>0$ and all sufficiently large $n$,
$$
 (x_{n+1}-x_n)-(y_{n+d+1}-y_{n+d})=O(e^{-c\sqrt n}),
$$
then $d=0$ and the lists agree at every index. In particular there
are no two distinct edge limits with identical gap tails.

This is conditional uniqueness. No rate of convergence to a common
tail is assumed for actual minimizers outside this claim.

### Proof

The position difference $x_n-y_{n+d}$ converges to a constant by
summability. Translate one configuration to remove that constant,
then translate both together to keep all positions nonnegative.
We continue to call the positions $x_n,y_n$. For some $a>0$,
$$
                  |x_n-y_{n+d}|=O(e^{-a\sqrt n})
$$
by summing the original bound. Let $\eta=\sum\delta_{y_n}$. We can
write the signed difference as
$$
               \nu-\eta=K\delta_0-p',\qquad K=-d.
$$
Indeed, for each matched pair use in $p$ the oriented interval
indicator from $y_{n+d}$ to $x_n$, whose integral against $u'$ is
$u(x_n)-u(y_{n+d})$. Represent the finitely many unmatched atoms
by signed intervals from zero to their locations and retain their
signed count $K$ at zero. Since $x_n,y_n=O(n)$ there is some $b>0$
such that
$$
                   \int_0^\infty e^{b\sqrt t}|p(t)|\,dt<\infty .
$$
The sum of the weighted absolute integrals of the individual
indicators already converges.

The weight assumption on $\eta$ and decay of $k''$ give
$|h_\eta''(x)|\le C(1+x)^{4/3}$ for $x\ge0$, by comparing
$1+y\le(1+x)(1+|x-y|)$ inside the convolution. Thus by stationarity
at the two matched atoms, for every $L>0$,
$$
 K k'(x_n)-\int_0^\infty p(t) k''(x_n-t)\,dt
   =h_\nu'(x_n)-h_\eta'(x_n)
   =o(x_n^{-L}).
$$
The convolution identity follows term by term by integration over
the oriented intervals. For every fixed $j\ge0$ the explicit kernel
has
$$
 k^{(j)}(x)\sim -\frac{3}{2(6\pi)^{4/3}}
             (-1)^j(4/3)_j x^{-4/3-j}\quad(x\to+\infty),
$$
where $(4/3)_j$ is the rising factorial. In fact putting
$v=x^{1/3}u$ in the cubic gives $u^3+3x^{-2/3}u=6\pi$, analytic in
$x^{-2/3}$ near zero on the positive branch, so the expansion can be
differentiated termwise.

Split the integral at $t=x_n/2$. Its tail is exponentially small in
$\sqrt{x_n}$ since $k''$ is bounded. The first part is
$O(x_n^{-10/3})$, so $K=0$. If $m$ were the first nonzero moment
index of $p$, Taylor expansion of $k''(x_n-t)$ on the first part
would give for the full integral
$$
 \frac{(-1)^m}{m!}k^{(m+2)}(x_n)\int t^m p(t)\,dt
             +O(x_n^{-10/3-m-1}),
$$
since $\int t^{m+1}|p(t)|dt<\infty$ and the omitted polynomial tails
are exponentially small in $\sqrt{x_n}$. This contradicts the
stationarity estimate. All moments therefore vanish.

Push $p(t)dt$ forward by $t\mapsto\sqrt t$ and average with its
reflection. This finite signed measure has a Fourier transform
analytic on a strip, and all its moments vanish by symmetry and
the preceding conclusion. The identity theorem and Fourier uniqueness
show that the measure vanishes. Pushing forward by squaring gives
$p(t)dt=0$. Hence $\nu=\eta$, and $K=-d=0$. Undoing the translations
and using the common original left endpoint proves the claim.

## Strictness of local variation

In fact every nonzero admissible finite change has **strictly positive**
energy increment. At equality the changed configuration would obey
the same finite-change inequalities, since any further allowed change
can be composed with the first one and the increments add. It would
in particular be stationary at each remaining atom by displacing it.
After a common translation to make both configurations nonnegative,
the proof applies directly since the *positions* already agree
eventually up to an index shift. No relative translation is needed.
Hence the finite change vanishes.
In particular $h_\nu(x)>-1/2$ everywhere and $h_\nu(x)<1/2$ at every
atom, by single insertions and removals.
