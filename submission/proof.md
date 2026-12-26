---
title: "Five hidden qubit states separate projective measurements from POVMs"
author: "Xinglang Zhang and Zhiqing Cui"
date: "Physics Commons PC-1743"
---

# Result

For the two-qubit Werner state of visibility $R=0.3714$,
$$
 C_{\rm PVM}(R)\le 5 < C_{\rm POVM}(R).
$$
This answers [PC-1743](https://openrsi.foundation/openrsi-physics/commons/p/PC-001743/) affirmatively. All terminating decimals below are exact. We use the five-state projective construction of [1, Appendix G] with explicit labels. Our main result is the exclusion of **every** five-state POVM model. A new restriction comes from the second moments of a triangle obtained by projecting the hidden states along a chord. The last step is a small rational interval check.

With the Bloch convention $(I+w\cdot\sigma)/2$, write Alice's effects as $\mu_j(I-u_j\cdot\sigma)$, where $|u_j|\le1$, $\mu_j>0$, $\sum\mu_j=1$, $\sum\mu_j u_j=0$. By the singlet correlations Bob must receive states at $x_j=R u_j$ with probabilities $\mu_j$. For hidden states $w_i$ of probabilities $p_i$, write $q_{ji}$ for the conditional probability of label $i$ given outcome $j$. The requirement is
$$
 q_{ji}\ge0,\quad \sum_i q_{ji}=1,\quad \sum_i q_{ji} w_i=x_j,\quad
 \sum_j\mu_j q_{ji}=p_i. \tag{1}
$$
Conversely the responses are $\mu_j q_{ji}/p_i$ for positive $p_i$. Thus $\sum p_i w_i=0$. Projective tests correspond to equiprobable antipodal pairs on the target sphere, apart from trivial tests. To exclude all POVM models it suffices to use finite lists in (1).

# The projective ensemble

Take three vertices of an equilateral triangle on the unit sphere at height $-t=-12/55$ with masses $0.22$ each, plus the north and south poles with masses $0.242,0.098$ respectively. These explicit assignments resolve the label ordering in [1, Eq. (94)]. The mean vanishes.

The body of projective differences is
$$
 \left\{\sum p_i s_i w_i:\ |s_i|\le1,\ \sum p_i s_i=0\right\},
$$
where the two responses are $(1\pm s_i)/2$. Its support in a unit direction $v$ is $\min_b\sum p_i|v\cdot w_i-b|$. Indeed any $b$ gives an upper bound and a weighted median attains it by choosing signs with weighted sum zero, using the ties for adjustment. We need this support at least $R$ in every direction.

It suffices to check planes through three of the five points. The hyperplanes $v\cdot w_i-b=0$ cut $(v,b)$-space into polyhedral cones, pointed since the points affinely span space. On each closed cone the weighted absolute sum is linear. If it dominates $R|v|$ on its extreme rays, it does so throughout by the triangle inequality. An extreme ray has at least three independent active constraints.

Put $D=1-t^2$. The plane of the triangle gives $0.34+0.144t$ and a plane through both poles gives $0.22\sqrt{3D}$. A plane through two triangle vertices and one pole gives
$$
 \frac{\sqrt D(0.33 v_0+w)}{\sqrt{v_0^2+D/4}},
 \qquad (v_0,w)=(1+t,0.098)\ \text{or}\ (1-t,0.242).
$$
Indeed the edge is horizontally $\sqrt D/2$ from the axis, the opposite triangle vertex is $3\sqrt D/2$ from the edge, and the poles are two apart. All four values exceed $R$ by squaring.

# Reduction to a triangular bipyramid

Suppose five or fewer states work for every POVM at $R$. Their convex hull contains the centered radius-$R$ ball by projective tests. We can enlarge each nonzero vector radially to unit length. The enlarged hull contains zero by reweighting an original zero mean by the lengths, and thus contains every original vector. Zero vectors may be dropped, since a full-dimensional hull containing a neighborhood of zero still contains zero after deleting that interior point. Replacing each old label by a fixed mixture of new labels preserves (1). Pad to five sphere points if necessary.

Write $r=0.371$. Perturb the five unit vectors on the sphere into general position (every four affinely independent), moving each by less than $R-r$. In every unit direction the new support is at least the old support minus $R-r$, hence at least $r/R$ times the old support. Consequently each old vector scaled by $r/R$ is a fixed mixture of the new ones. This gives (1) at $r$ with five unit vectors in general position.

The unique affine dependence up to scale has nonzero coefficients, and its two sign classes must have sizes three and two since each point is extreme. Thus the triangle on three points meets the segment between the other two, called poles, in a point interior to both in their affine spans. Use a unit normal $n$ so the triangle lies at height $h\ge0$. Call the pole heights $-a,b$ where $b>h$. The lower pole has $a>r$. Indeed the ball requires $a\ge r$ and equality would put the ball tangent at the unique lowest vertex, which is impossible for a polytope containing a ball. At any contact point every supporting plane must also support the ball there, so that point cannot be a vertex. Similarly $b>r$.

# A height bound from the lower pole

We prove
$$
                         0\le h\le a-c,\qquad c=0.779. \tag{2}
$$
The cone from the lower pole through the triangle contains the other pole, hence the ball. Central projection of the ball onto the triangle plane from that pole yields an ellipse inside the triangle. Write $v$ for the horizontal part of the lower pole, $|v|^2=1-a^2$, and $K=a^2-r^2$. Its center and semiaxes are
$$
 m=-\frac{r^2+ah}{K}v,\qquad
 \frac{(a+h)r}{\sqrt K},\qquad
 \frac{(a+h)r\sqrt{1-r^2}}{K}.
$$
To see this, a ray with direction $(y,1)$ from $(v,-a)$ meets the ball when
$(a-v\cdot y)^2\ge(1-r^2)(1+|y|^2)$ and $a-v\cdot y>0$. Completing squares and substituting the projected point $v+(a+h)y$ gives the ellipse. The positive branch covers it since the quadratic region is connected and contains the direction toward zero.

For an ellipse $m+E\mathbb B_2$, $E$ symmetric positive definite, in a triangle with vertices $v_i$ on the radius-$\sqrt{1-h^2}$ circle, its barycentric coordinates at $m+Ey$ are $\lambda_i+g_i\cdot y$ with $|g_i|\le\lambda_i$. Then $\sum\lambda_i v_i=m$ and $\sum(v_i-m)g_i^T=E$. Taking the trace and applying Cauchy gives
$$
 (\operatorname{tr}E)^2\le\sum\lambda_i|v_i-m|^2=1-h^2-|m|^2 .
$$
With $z=\sqrt{K/(1-r^2)}$, substituting the ellipse formulas, multiplying by $K^2$ and dividing by $(a+h)(1-r^2)$ gives
$$
 a^3-a^2h-3ar^2-hr^2\ge 2r^2(a+h)z.
$$
Thus $(1-r^2)z^2\ge2r^2(1+z)$ and $1/2<z\le1$. Also
$$
 a-h\ge \frac{4ar^2(1+z)}{2r^2(1+z)+(1-r^2)z^2}\ge c.
$$
For the last inequality square and set $z=(1+X)/(2+X)$. After clearing $(2+X)^4$ the numerator of the difference of squares has positive coefficients, checked in **verify.py**. The endpoint $z=1$ follows by continuity.

# A matrix forced by general measurements

Let the pole chord have unit direction $e$ from lower to upper, midpoint $P\in e^\perp$ and half-length $\ell$, so $p=|P|=\sqrt{1-\ell^2}$. Write $d=e\cdot n>0$ and $L=(a+b)/2=\ell d$. Let $X_i$ be the orthogonal projections of the three triangle vertices to $e^\perp$ and $p_i$ their original model probabilities. Set $A=\sum_{i=1}^3 p_i$ and $B=1-A$. Projection is invertible on the triangle plane, and $P$ is interior to the projected triangle. Its barycentric coordinates as functions on $e^\perp$ are
$$
                   f_i(x)=\alpha_i+v_i\cdot(x-P),\qquad \alpha_i>0.
$$
A representation of a projected target $x$ has triangle coefficients $f_i(x)-s\alpha_i$ where $s$ is its total pole probability. Hence $p_i=f_i(0)-B\alpha_i$ and every centered finite law on $|x|\le r$ must satisfy
$$
             \mathbb E\min_i (p_i+v_i\cdot x)/\alpha_i\ \ge0. \tag{3}
$$
Indeed use a POVM with targets in $e^\perp$ and average $s\le\min_i f_i(x)/\alpha_i$.

There exists a vector $w\in e^\perp$ with $r|v_i-\alpha_i w|\le p_i$ for all three indices. Otherwise the coercive convex function
$\max_i(r|v_i/\alpha_i-w|-p_i/\alpha_i)$ has a positive minimum. At a minimizer all active branches have nonzero norm arguments, and zero is in the convex hull of their gradients (otherwise a direction decreases them all). The active gradients are vectors of length $r$. With convex weights making their mean zero they violate (3), since the active index at its own gradient $x$ gives $(p_i+v_i\cdot x)/\alpha_i=w\cdot x$ minus the positive minimum.

With $Y_i=X_i-P$ and $g_i=r(v_i-\alpha_i w)$ we therefore have
$$
 \sum_i Y_i g_i^T=r I_2,\qquad |g_i|\le p_i,\qquad \sum_i p_iY_i=-P .
$$
The first identity uses $\sum \alpha_iY_i=0$ and barycentric reconstruction. Define $Q=\sum_i p_i Y_i Y_i^T$, positive definite by the first two relations. Cauchy in each eigenvector direction $u$ gives
$r^2\le (u^T Q u)\sum_{p_i>0}(u\cdot g_i)^2/p_i$.
Summing after division gives
$$
 r^2\operatorname{tr}Q^{-1}\le A,\qquad
 \operatorname{tr}Q\le T(A,\ell):=A+(2-A)(1-\ell^2). \tag{4}
$$
The trace bound follows from $|X_i|\le1$ and $\sum_i p_i X_i=-BP$.

# A directional lower bound

If $p>0$, use the two-dimensional plane spanned by $P$ and $e$, with coordinates along $P/p$ and $e$. The poles have coordinates $(p,\pm\ell)$. The triangle plane cuts this section along a line
$$
                 (p-s,H-gs),\qquad -\ell<H<\ell.
$$
Here the intersection with the chord occurs at $s=0$. Let
$$
 u=\sqrt{1-r^2},\qquad k=\frac{\ell u-pr}{p u+\ell r}>0
$$
since $\ell\ge L\ge(c+r)/2>r$. The rays $(p-s,\pm(\ell-ks))$, $s\ge0$, are tangent to the radius-$r$ disk. Their line distances are $(\ell-pk)/\sqrt{1+k^2}=r$ and the closest points are forward since $p+\ell k>0$. Each pole's cone through the triangle contains the disk, so these rays meet the triangle. Thus
$$
 s_+=\frac{\ell-H}{k-g}>0,\qquad
 s_-=\frac{\ell+H}{k+g}>0 .
$$
The denominators are positive, and $s_*=\max(s_+,s_-)\ge \ell/k$ by summing the numerators and denominators.

The projected triangle, translated by $-P$, now contains both $0$ and $-s_* P/p$. Its vertices $Y_i$ with weights $p_i/A$ have mean $-P/A$. For $m=(P/p)^T Q(P/p)$ this implies
$$
                      m\ \ge\ p s_* \ \ge\ p\ell/k . \tag{5}
$$
Indeed if $p/A\ge s_*$ use Jensen directly. Otherwise express the mean as a mixture of the two indicated points with mass $p/(A s_*)$ on the latter. Replace each by its unique vertex mixture. The resulting vertex weights are exactly $p_i/A$ by uniqueness, so Jensen for the squared coordinate gives (5). For $p=0$ use the trivial bound $m\ge0$ in any unit direction.

# Scalar test

Use the projective pair $\pm r n$. In the negative outcome the conditional mass on the lower pole is at least $(r+h)/(a+h)$ since all other heights are at least $h$. Likewise the other outcome needs at least $(r-h)/(b-h)$ on the upper pole. Thus
$$
 B\ \ge\ \frac{r+h}{2(a+h)}+\frac{r-h}{2(b-h)} .
$$
Here $h\le a-c\le0.221<r$ by (2). This expression is concave in $h$, as is clear by writing it as $1-(a-r)/(2(a+h))-(b-r)/(2(b-h))$. At $h=0$ it is at least $r/L\ge r/\ell$. At $h=a-c$ it equals
$$
 \frac14\left(2+\frac{2r-c}{2a-c}-\frac{2L-2r-c}{2L-2a+c}\right). \tag{6}
$$
Use the smaller of the two lower bounds.

For $a>\ell$ we have $L\le\ell(\ell a+p\sqrt{1-a^2})$. Indeed the unit vector pointing from the lower pole to zero has scalar products $a,\ell$ with $n,e$ respectively. Cauchy gives the bound on $d$. This upper bound for $L$ is nonincreasing in $a$ and nondecreasing in $\ell$ when $a>\ell$, as is seen by writing the parenthesis as $\cos(\arccos\ell-\arccos a)$. Extend it by $\ell$ when $a\le\ell$.

We detail the entire finite computation in **verify.py**. Use $N=400$ and cover $0.57\le\ell\le1$ by intervals $[x,y]=[i/N,(i+1)/N]$. This suffices since $\ell\ge(c+r)/2$. For each such interval:

1. Subdivide $[c,1]$ for $a$ into $N$ equal intervals $[a_0,a_1]$. Let $U$ be the preceding upper bound on $L$ at $(a_0,y)$, rounding the square root of the product $(1-y^2)(1-a_0^2)$ upward at $10^{-8}$. Bound (6) below by substituting $a_0$ in the first fraction and replacing the subtracted fraction by
$$
 0\quad\text{if }2U\le2r+c,\qquad
 \frac{2U-2r-c}{2U-2a_1+c}\quad\text{otherwise}.
$$
Indeed $2r-c<0$, and a positive subtracted fraction increases in $a$ and $L$ (use $a\le1<c+r$ for the derivative in $L$). The displayed denominator in the second case is positive, also checked directly. Take the minimum of all these lower bounds and $r/y$, and subtract it from one to obtain $A_0\ge A$.

2. Set $T_0=T(A_0,x)\ge\operatorname{tr}Q$, and $p_0=\sqrt{1-y^2}$ rounded downward at $10^{-8}$. Since $0.928<u<0.929$, (5) ensures
$$
 m\ge m_0=\frac{p_0 x(928p_0+371x)}{929y-371p_0}.
$$

3. In an orthonormal basis starting with the chosen direction, $\det Q\le m(\operatorname{tr}Q-m)$. Hence (4) implies
$$
 r^2\le A\frac{\det Q}{\operatorname{tr}Q}
 \le A_0\frac{M(T_0-M)}{T_0},\qquad M=\max(T_0/2,m_0).
$$
For fixed $m$ the bound increases with the trace, and the parabola in $m$ peaks at half the trace. If $m_0>T_0$ the interval is already impossible.

All 68,800 boxes are covered. The upper bounds in the last step are at most $0.13553333$, strictly below $r^2=0.137641$. This contradiction proves the claim.

# Scope and references

The argument separates the two optimized costs. It does not compute the exact five-label thresholds. The five-label example in [1] excluded particular POVMs for a specified ensemble and left optimization over ensembles open. The equality for unrestricted steering [2] concerns a different resource question. Qian [3] addresses equality in a left neighborhood of $1/2$ without a specified width. Our separation at $0.3714$ is independent of that result.

1. Y. Zhang, J. Zhang and E. Chitambar, [Cost of Simulating Entanglement in Steering Scenarios](https://arxiv.org/abs/2302.09060v4), Sec. 3, Conjecture 1 and Appendix G.
2. Y. Zhang and E. Chitambar, [Exact Steering Bound for Two-Qubit Werner States](https://arxiv.org/abs/2309.09960).
3. Q. Qian, [Physics Commons submission 9390](https://github.com/OpenRSI-Foundation/physics-commons/issues/9390), [fixed manuscript](https://github.com/QingyunQian/OpenProblemHunter/blob/249259536a207ce75cfe5e660919950e2fef4f75/problems/PC-001743/proof.md).

