# Sampling the excess lengths of gaps

Use $\Lambda\ge1$. The points to be sampled are gaps of a finite prefix of an [edge limit](variations.md). We will also use the upper bound on the sum of squared sampled values for an arbitrary finite signed measure in place of that point measure. Only the lower bound on samples uses the positive point configuration.

## Spectral estimate on the line

By [the Airy formula](spectrum.md), for $s>0$,
$$
 \widehat k(s)\ \gtrsim\ s^{1/3}(1+s)^{1/6}\exp(-2s/3).
$$
Indeed, the lower bound there is a positive constant times
$s^{1/3}(-\operatorname{Ai}'(s^{2/3}))$. The derivative factor is
strictly positive and continuous down to zero. For large argument
$x$, lower the derivative integral to the line $y=t-i\sqrt{x}$
using the same vertical-segment estimate as in that proof for
each fixed $x$. Substitution $t=x^{-1/4}u$ gives
$$
 -\operatorname{Ai}'(x)
 = \frac{x^{1/4}e^{-2x^{3/2}/3}}{2\pi}
 \int_{\mathbb R}
 (1+i x^{-3/4}u)e^{-u^2-i x^{-3/4}u^3/3}\,du .
$$
The integral tends to $\sqrt\pi$ by dominated convergence. Thus for
any $\Lambda\ge1$,
$$
 \sup_{0<s\le\Lambda}
 \frac{\sin^2(\pi s/\Lambda)}{\widehat k(s)}
 \lesssim \Lambda^{-5/2}\exp(2\Lambda/3).                         \tag{2}
$$
On the top half use $\pi(\Lambda-s)/\Lambda$ for the sine and
bound $(\Lambda-s)^2e^{-2(\Lambda-s)/3}$. On the lower half use
$\pi s/\Lambda$ and absorb the polynomial loss by $e^{-\Lambda/3}$.

## Testing the gaps

Put $h=1/\Lambda$. As in [the periodic test](bulk.md), use
$$
 \psi(y)=\frac{\cos^2(\pi y)}{y^2-1/4},\qquad
 \widehat\psi(s)=-\pi\sin(\pi|s|)\mathbf1_{\{|s|\le1\}},
 \qquad B(y)=\int\psi((y-x)/h)\,d\rho_R(x)
$$
with removable values filled in. For every successive gap of the
finite prefix $\rho_R$ of the edge limit with length $d_i=x_{i+1}-x_i\ge h$, sample at
$u_i=x_i+\min(d_i/2,3h/4)$. Each summand is nonnegative there since
the distance to every point is at least $h/2$. The contribution of
$x_i$ alone is at least $c\min(d_i/h-1,1)$, by the positive right
derivative at $1/2$ and positivity through $3/4$. The $u_i$ are
separated by at least $h$. On disjoint intervals of length $h$
centered there, the fundamental theorem of calculus and
Cauchy–Schwarz give
$$
 \sum_i |B(u_i)|^2
 \le 2h^{-1}\|B\|_2^2+2h\|B'\|_2^2
 \lesssim h^{-1}\|B\|_2^2 ,
$$
since $B$ has bandwidth $1/h$. All norms are on the line. In the
last display only sampled indices are summed.

By Plancherel, $\widehat B(s)=h\widehat\psi(hs)\widehat\rho_R(s)$
and $E_k(\rho_R)=\int\widehat k(s)|\widehat\rho_R(s)|^2\,ds$
by inversion for the integrable spectrum. Consequently (2) gives
$$
 \sum_i \min\{(d_i/h-1)_+,1\}^2
 \lesssim \Lambda^{-7/2} e^{2\Lambda/3} E_k(\rho_R) .
$$
