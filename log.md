# PC-91309 · Work record, 29 December 2026

## 15:46–15:48 Vienna time

We compared recent problems on silent water waves, short solenoids and synchrotron radiation. The proposed edge scale in [#12035](https://github.com/OpenRSI-Foundation/physics-commons/issues/12035) is controlled only qualitatively from below. The energy permits local particle variations in addition to the proposed two-block comparison. These may resolve the location of large gaps even without a complete solution. We checked the official catalogue, contributions, live issue search, original note, and four background abstracts. The task calls for expert review.

## 15:48–15:51 · A local limit

The first estimate is obtained by moving a particle to a specified position and averaging over the departing particle. It bounds the total potential below by approximately minus one and controls weighted mass outside a bunch endpoint. At a putative high-density large gap a new argument is needed. Normalize by the weighted local mass. The formal limit has a positive semidefinite kernel given by minus the second derivative. A fixed linear cutoff may have too large an error when local density is irregular. Using reciprocal squared local masses for its slopes controls the error. This gives a flat limit and excludes every fixed-size gap in high local density. Redistributing a single particle across a dense neighbourhood can then be made arbitrarily cheap up to the chemical potential term. The expected sharper lower bound on the potential is minus one half. Both directions and all multiplicities need to be checked.

## 15:52–16:05 · Compensation, force comparisons and location

The displacement argument works with finitely many designated particles excluded. A translated test array with small mesh also rules out a missing far-field constant. Independent calculations gave a list of upper bounds by rank and an initial lower bound of 0.272 from weighted counts. Our first location proof used curvature corrections and a two-dimensional cut sum. Its interval checks passed on 263 local and 18 gap cells. A direct monotonicity argument for uniqueness failed a basic diagnostic. Off-diagonal entries of the Hessian in gap variables need not have one sign across equally spaced test arrays of different spacings.

## 16:07–16:13 · A shorter location proof

Testing force budgets with positive weights led to a sharper form of the lower bound. Giving every point the most favorable force per unit weight ignores spacings forced far down the bunch. The exact integral of the residual against the inverse cap accounts for that cost. A preliminary version counted too little weight at the second point and failed its threshold test. The separate exclusion up to 0.230 resolves this. The lower bound is now 0.300. Only ranks two through four can compete with the two ends. Just 24 terms suffice in the first row comparison. The present certificates supersede the first location proof.

An independent approach used stationarity at arbitrarily distant points in an end limit. It rules out two different limits with sufficiently rapidly matching tails via moment recovery, including identical tails up to an index shift. Finite changes have strictly positive cost. The available tail control is insufficient to deduce the rapid matching condition.

## 16:14–16:19 · Typical spacings and verification

The weighted frequency estimate in the original note gives a different route to bulk regularity. At unit mean spacing a zero-integral test can have the correct sign outside half a unit. Its simple zeros in frequency suppress both the low harmonics and the band edge. For short gaps the square of a sum of two translates supplies a linear excess. Testing whole crowded cells separately avoids a separation assumption. We checked the two scalings, multiplicities and all frequency ranges. Numerical integration also reproduced the analytic spectrum at four frequencies and the gap test transform at six arguments. These diagnostics are separate from the proofs.

We rechecked the problem search, reran the two exact programs and reviewed the analytical claims separately. A remaining direction is to prove that end limits have a common tail to sufficient precision, or to obtain a comparison theorem needing only weaker matching. Neither the distributional bounds nor the finite row comparisons give this.

## Sources and scope

The primary inputs are the [posed problem](https://github.com/OpenRSI-Foundation/physics-commons/issues/12035) and [fixed research note](https://github.com/DelicateNorman/quiet-synchrotron-arc/blob/5aea23851fabcb69fdd8b50312f68b970d977014/proof.md). For background we consulted the [1998](https://arxiv.org/abs/physics/9811006) and [1999](https://arxiv.org/abs/physics/9811007) Primack and Blümel abstracts, [Marino's abstract](https://arxiv.org/abs/0805.1862), a [different boundary-layer problem](https://arxiv.org/abs/1502.05805), and the [DLMF Bessel expansions](https://dlmf.nist.gov/10.20). For standard facts see [DLMF, Airy integral](https://dlmf.nist.gov/9.5.E1) and [Melrose's notes on distributions supported at one point](https://math.mit.edu/~rbm/18-155-F13/Lecture8.pdf).

The [technical record](trace/steps.json) gives selected input and output fragments. It includes a superseded location check and floating-point diagnostics. The five programs in this repository reproduce the rational bounds used in the submitted proofs.
## 17:04 and 17:33–17:42 · Overlap and new gap comparisons

The new check at 17:04 found [submission 13876](https://github.com/OpenRSI-Foundation/physics-commons/issues/13876), posted while our initial work was being completed. We set aside the first version and read its [pinned proof](https://github.com/gitchw/physics-commons-contributions/blob/4c57d3eea6b6da23e179e15ac6a75b7cbcf8511d/pc91309/proof.md) upon resuming. Both arguments locate the largest gap and allow finite changes in a limiting profile. In particular we do not claim priority for those conclusions.

We used the comparison with the preceding gap as in §6 of that proof. A first pass propagated interval bounds using only the offsets in the rank certificate. Bounding the separation of the two next particles in the longer group by a second-variation test strengthened the resulting force comparison and excluded rank nine. A separate estimate charged each possible short cross-distance against two one-sided budgets, using the midpoint potential. This gave a sequence of 22 deeper rank bounds. At the end, nearby particles limit how much force can lie in the region where the single-particle force is largest. The packing certificate sums the resulting upper bounds while retaining the individual lower bounds on the gaps.

## 17:42–17:50 · Edge count and comparison at a distance

A long lattice added outside the occupied half-line gives a sharp upper bound against a decreasing weight. The squared sampling estimate first gives a coarser lower count by testing the entire prefix. We improved the precision by testing the difference from a uniform interval. Comparing with a finite lattice at a regular cut controls the energy of this difference in terms of the excess lengths of gaps. Lowering the bandwidth by a fixed amount lets us absorb that term. This gives both logarithmic terms with an error linear in the interval scale.

We also replaced whole-tail matching with a condition on sparse blocks. The exterior force has many small samples within a matching block. Interpolation and the Green function of a half-plane propagate this estimate to a fixed observation point. Continuation around the first two isolated branch points then controls the difference of the first gaps. The count asymptotic alone falls short of the accuracy required by the matching condition.

All five rational certificates were run together. Their bounds are separate from the analytic limiting arguments. The main open step remains to compare two unrestricted first gaps or construct differing limits of actual global minimizers.
