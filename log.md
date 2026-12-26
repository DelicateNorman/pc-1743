# PC-1743 work log

## Scope and status checked on 26 December 2026

The [official question](https://openrsi.foundation/openrsi-physics/commons/p/PC-001743/) permits arbitrary mixed states, probabilities and responses. It asks about optimized common ensembles. The answer requires only one visibility in the stated range.

[Zhang and Chitambar](https://arxiv.org/abs/2309.09960) treat unrestricted steering. [Zhang, Zhang and Chitambar](https://arxiv.org/abs/2302.09060v4), Section 3 and Appendix G, ask about the different costs. Their Eq. (94) prints the vectors in an order that needs care when matched to the weights. We give the assignments explicitly and verify the vanishing mean and projective coverage from first principles. The failure of an individual parent for some POVMs leaves other five-state ensembles available in principle. Our proof rules them all out.

A second issue-index search found [Qian's submission 9390](https://github.com/OpenRSI-Foundation/physics-commons/issues/9390). The [pinned proof](https://github.com/QingyunQian/OpenProblemHunter/blob/249259536a207ce75cfe5e660919950e2fef4f75/problems/PC-001743/proof.md) addresses equality sufficiently close to one half without specifying how far that interval extends. Our argument does not assume that result. Searches for the visibility problem, finite shared randomness and Werner steering produced no earlier resolution at the visibility used here. Search coverage is necessarily limited.

## Mathematical checks

- The exact projective support was checked at all ten planes through triples. The minimum equals 0.34 plus 0.144 times 12/55. The two-pole plane and the planes through two latitude points give larger values. A direct weighted-median argument supplies responses.
- The strict slack between 0.3714 and 0.371 allows radial extension, splitting labels and arbitrary degeneracies to be treated by containment. The stochastic replacement is fixed across all tests. Positive weights on all labels are unnecessary. The chord-midpoint case at the origin uses only the nonnegative directional second moment.
- The projected ellipse was checked by completing the tangent quadratic with eigenvalues equal to the two squared radius differences in Section 4. The height estimate was also checked by direct rational subdivision. Both pole cones contain the entire hull since the pole chord crosses the triangle.
- In the convex minimization in Section 5 a positive minimum excludes any nonsmooth active branch. Its minimizing gradients give an actual finite centered test. The second-moment estimate follows by the two eigenvector Cauchy inequalities, including the case of a zero label mass. In Section 6 uniqueness of the weights on three noncollinear vertices is essential. The same argument would require care with additional labels.
- The scalar test uses the endpoint minimum in the height variable, then an upper bound on the triangle probability. For the fraction subtracted in (6), the derivative in the half-height is positive because the lower-pole height is at most one, strictly smaller than 0.779 plus 0.371. The analytic estimates exclude general-position models at 0.371. We use the slightly larger visibility to include all degeneracies.

## Computational checks

[verify.py](submission/verify.py) uses rational arithmetic and integer square roots. It checks the degree-four height identity at five distinct inputs and checks positivity of all coefficients. Its scalar bound is 0.13553333 after upward rounding.

[test.py](submission/test.py) uses a rational coordinate metric for the ten planes. For height it bounds the two sides directly on 5,000 intervals in the square-root variable. In the adaptive scalar test it bounds the upper half-height by Cauchy using separate interval endpoints throughout. It evaluates the two original pole fractions at maximum height by bounding each numerator down and denominator up, thereby avoiding the monotonicity calculation for (6). The retained 1,559 boxes all give a bound below 0.136. Discarded boxes have an impossible upper half-height. Splitting is exact and a depth cap fails the check if any box remains unresolved. Raising the claimed projective radius to 0.37142, swapping the pole weights, raising the height constant to 0.780 and requiring a stronger scalar bound of 1/9 were all rejected. The last control tests inability to certify an overstrong bound within the given depth.

Independent reviews also checked the ellipse identity, the plane distances, the minimization and the directional moment estimate. An additional calculation using half-angle parameters found upper bounds below 0.136. These reviews are corroboration. Only the displayed inequalities and the reproducible arithmetic of the submission are needed.
