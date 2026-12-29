# How many large spacings can a minimizing bunch have?

In the notation of [Zhang and Cui, §§4–7](https://github.com/DelicateNorman/quiet-synchrotron-arc/blob/5aea23851fabcb69fdd8b50312f68b970d977014/proof.md) let
$$
 T=\tfrac12\log N,\qquad L=T+\tfrac74\log T.
$$
Write $D_i=NL(x_{i+1}-x_i)$ in cyclic order for the $N-1$ spacings **inside** the cut arc, with $x_i$ measured in turns on a single unwrapped copy. Thus the typical length has been scaled to one. The following bounds hold uniformly over all global minimizers.
$$
 \frac1N\sum_{i<N}(D_i-1)_+^2=O(L^{-2}),
 \qquad
 \frac1N\sum_{i<N}|D_i-1|=O(L^{-1}).                              \tag{1}
$$
In particular the normalized spacing converges to one in mean absolute deviation. For every fixed $d>1$ and every fixed $\delta>0$ we have
$$
 \begin{aligned}
 \#\{i<N:D_i\ge d\}
  &= O_d\big(N^{2/3+1/(3d)}L^{-(7/6)(1-1/d)}\big),\\
 \#\{i<N:D_i\ge\delta L\}
  &= O_\delta\big(N^{2/3}L^{1/3}\big).
 \end{aligned}                                                      \tag{2}
$$
These are statements about the distribution of gaps. They do not characterize the largest gap.

## A sign test at critical bandwidth

Define a continuous real function, using removable values at $\pm1/2$, by
$$
 \psi(y)=\frac{\cos^2(\pi y)}{y^2-1/4}
        =-\pi\int_{-1}^1\sin(\pi|s|)e^{2\pi i s y}\,ds .
$$
The identity follows by integrating the two sines obtained from the cosine transform. In particular $\psi$ is nonnegative outside $(-1/2,1/2)$, vanishes at $1/2$ with positive derivative, and its Fourier transform vanishes at zero and both band edges. On $[1/2,3/4]$ it is bounded below by $c(y-1/2)$ for some $c>0$.

On the circle of length $M=NL$, place the particles at $y_j=M x_j$. For $1\le a\le C L$ put
$$
 B_a(y)=\sum_{j=1}^N\sum_{k\in\mathbb Z}
             \psi\big((y-y_j+kM)/a\big).
$$
The sum converges absolutely by quadratic decay. Integrating over the period gives Fourier coefficients
$$
 \frac{a}{L}\widehat\psi(an/M)\widehat\mu(n),\qquad
 \widehat\mu(n)=N^{-1}\sum_j e^{-2\pi i n x_j}.
$$
Hence $B_a$ is a trigonometric polynomial with frequencies of modulus at most $1/a$ in this coordinate.

For each gap $D_i\ge a$ sample at
$$
 u_i=y_i+\min(D_i/2,3a/4).
$$
The distance to every periodically repeated particle is at least $a/2$. Keeping the single left endpoint gives $B_a(u_i)\ge c'\min(D_i/a-1,1)$ for some absolute $c'>0$. The sample sites are separated by at least $a$ on the circle. On disjoint intervals of length $a$ around them, use the fundamental theorem of calculus and Cauchy–Schwarz, then the bandwidth bound, to get
$$
 \sum_{D_i\ge a}|B_a(u_i)|^2
  \le \frac2a\|B_a\|_2^2+2a\|B_a'\|_2^2
  \le \frac{2+8\pi^2}{a}\|B_a\|_2^2.
$$
Here the norms use length measure over one period.

## The weighted frequency estimate

Put $r=L/a$, so $1/C\le r\le L$. By (10) of the cited note,
$b_n\asymp n^{1/3}(1+n/N)^{1/6}\exp(-\sigma_N n/N)$, with
$\sigma_N=2/3+O(N^{-2/3})$. Consequently
$$
 \sup_{1\le n\le Nr}
  \frac{\sin^2(\pi n/(Nr))}{b_n}
 \le C_1 N^{-1/3}r^{-5/2} e^{2r/3}.                                 \tag{3}
$$
Indeed, for $z=n/N\ge r/2$, use $|\sin(\pi z/r)|\le\pi(r-z)/r$ and the boundedness of $(r-z)^2 e^{-2(r-z)/3}$. For $0<z<r/2$, use $\pi z/r$, so $z^2/[z^{1/3}(1+z)^{1/6}]\le z^{3/2}$. The resulting polynomial loss is absorbed by $e^{-r/3}$. In both ranges one can replace $\exp(\sigma_N z)$ by $O(e^{2z/3})$ uniformly.

By the bootstrap after (19) in the note, for $K=\lceil T^{120}\rceil$ we have $H=\sum_{n>K} b_n|\widehat\mu(n)|^2=O(L^{1/3})$. Apply (3) on this part. For $1\le n\le K$ use $|\widehat\mu(n)|\le1$ and the sine bound at zero, costing $O(K^3/(Nr)^2)$, negligible even compared with $N^{-1/3}$ times any fixed negative power of $L$. Parseval and the preceding sampling inequality now yield
$$
 \begin{aligned}
 \sum_{i<N}\min((D_i/a-1)_+,1)^2
 &\lesssim \frac{Na}L \sum_{1\le n\le Nr}
           \sin^2(\pi n/(Nr)) |\widehat\mu(n)|^2\\
 &\lesssim N^{2/3} L^{1/3} r^{-7/2}e^{2r/3}\\
 &\lesssim \frac N{L^2} a^{7/2}\exp\!\left(-\tfrac23 L(1-1/a)\right).
 \end{aligned}                                                       \tag{4}
$$
We used $e^{2L/3}=N^{1/3}T^{7/6}$.

Taking $a=d(1-1/L)$ for large $N$ proves the first bound of (2) since a counted gap contributes at least $1/L^2$, and the exponent changes by $O_d(1)$ relative to $a=d$. Taking $a=\delta L/2$ gives the second bound directly from the second line of (4). With $a=1$, the truncated square estimate gives the first assertion of (1) up to gaps exceeding twice the typical spacing. Those gaps contribute negligibly by (2) with $d=2$ and the uniform bound $D_i=O(L)$ of §8 in the note. Finally $\sum_{i<N}D_i=NL\ell=N+O(N/L)$ by the occupied-length estimate there. Cauchy–Schwarz bounds the sum of positive deviations by $O(N/L)$, so the negative deviations satisfy the same bound.
