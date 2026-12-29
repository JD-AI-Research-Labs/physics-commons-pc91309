# The external lattice comparison and the weighted count

Write $b=3/(2(6\pi)^{4/3})$, the positive coefficient in
$k(x)=-b|x|^{-4/3}+O(|x|^{-2})$ at infinity. The remainder follows by
the analytic cubic expansion in [the tail argument](tail.md). Let $A(R)=\nu([0,R])$.
All implied constants below are uniform for the edge profiles.

## A finite lattice energy with its leading constant

For $R$ large set
$$
     q=q(R)=\tfrac12\log R+\tfrac94\log\log R,\qquad
     m=\lfloor R q\rfloor.
$$
For m points of spacing $1/q$ on the line, the quadratic energy is
$$
                   E_{\rm lat}=9bq^2 R^{2/3}+O(qR^{2/3}).       \tag{A}
$$
More generally for any $u\asymp R$ and $m=uq+O(1)$ the same
estimate holds with $u^{2/3}$ replacing $R^{2/3}$ on the right, keeping
$q=q(R)$. It is independent of the lattice offset and so also holds
after averaging over it. To prove it, the Airy formula in
[the spectrum proof](spectrum.md) gives $0\le \widehat k(s)\le C |s|^{1/2}e^{-2|s|/3}$
for $|s|\ge1$. Indeed shift the contour for the derivative to depth
$\sqrt x$, $x=|s|^{2/3}$. Its integrand in modulus is bounded by
$(|y|+\sqrt x)e^{-\sqrt x\,y^2-2x^{3/2}/3}$, with vanishing vertical
sides at each fixed x. The subtracted Airy term in the Fourier formula
is nonnegative. The continuous periodization of k at spacing $1/q$
has absolutely summable Fourier coefficients $q\widehat k(lq)$ and
zero constant term. Evaluating at zero yields
$$
 S_q=\sum_{j\in\mathbb Z} k(j/q)=O(q^{3/2}e^{-2q/3}),
 \qquad m S_q=O(qR^{2/3}),
$$
since $e^{-2q/3}=R^{-1/3}(\log R)^{-3/2}$.

Now
$$
 E_{\rm lat}=m S_q-2m\sum_{j\ge m}k(j/q)
                       -2\sum_{1\le j<m} j k(j/q).
$$
Replacing k by its leading power costs $O(q^2\log R)$, by the
$O((j/q)^{-2})$ remainder for $j\ge q$ and by separately bounding
the first $q$ summands of the last sum by $O(q^2)$ including their
power replacements. The integral comparisons
$\sum_{j\ge m}j^{-4/3}=3m^{-1/3}+O(m^{-4/3})$ and
$\sum_{j<m,\ j\ge1}j^{-1/3}=\frac32m^{2/3}+O(1)$ give the two
leading terms $6bq^2R^{2/3}$ and $3bq^2R^{2/3}$, proving (A).

## External insertion and quantitative weighted count

Insert the m lattice points $-1-j/q$, $0\le j<m$, entirely outside
the occupied half-line. The variation inequality gives
$$
       2\int\sum_{j=0}^{m-1}(-k(y+1+j/q))\,d\nu(y)\le E_{\rm lat}.
                                                               \tag{B}
$$
Every summand is positive and at least $c(y+1+R)^{-4/3}$ uniformly,
using the strict negativity beyond distance one and the tail. Hence
$$
             A(R)\le C R\log R,\qquad
 \int_{(R,\infty)} y^{-4/3}d\nu(y)\le C R^{-1/3}\log R.         \tag{C}
$$

Define
$$
 J_R(y)=\int_0^R (1+y+t)^{-4/3}dt
       =3((1+y)^{-1/3}-(1+y+R)^{-1/3}).
$$
In (B) the sum at each y equals
$$
            bq J_R(y)+O\left((1+y)^{-4/3}
                 +q\min((1+y)^{-1},R(1+y)^{-2})\right).
$$
This follows by monotone sum-to-integral comparison including the
rounding at the final endpoint, and the same comparison for the
$O((1+y+t)^{-2})$ remainder. The error integrates to
$O(1+q(\log R)^2)$ by dyadic subdivision using (C) and the uniform
count on bounded sets. Dividing by $2bq$ gives the sharp upper bound
$$
                \int J_R(y)d\nu(y)\le
                    \tfrac92 q R^{2/3}+O(R^{2/3}).            \tag{D}
$$
The leading weight mass is
$\int_0^\infty J_R(y)dy=\tfrac92((1+R)^{2/3}-1)$.
Retaining the shift by one is important because there is an atom at
zero. Equivalently, writing
$J(s)=\int_0^1(s+t)^{-4/3}dt$, one has
$R^{-1}\int J((y+1)/R)d\nu(y)\le(9/2)q+O(1)$.

## Energy relative to a uniform interval

For $u\asymp R$ let $\lambda$ be $\sum_{j=0}^{\lfloor uq\rfloor}\delta_{j/q}$ as in (A), and let $\beta=q1_{[0,u]}dx$.
We need the bound
$$
                       E_k(\lambda-\beta)\le C q R^{2/3}.
$$
By $\int k=0$,
$$
 E_k(\beta)=-2q^2\left(u\int_u^\infty k(t)dt+
                                \int_0^u t k(t)dt\right)
           =9bq^2u^{2/3}+O(q^2\log R).
$$
Use the same tail expansion as in (A). The cumulative error between
$\lambda$ and $\beta$ is bounded by one. The potential $k*\beta$
is bounded by $Cq$ and its derivative is $q(k(x)-k(x-u))$, of
$L^1$ norm at most $Cq$. Thus the integral of this potential against
$\lambda-\beta$ is $O(q)$ by integration by parts. Subtraction from
(A) and expansion of the square prove the bound.
