# Verification notes for PC-91543

This is a second check by the drafting agent. It adds a rational polynomial certificate for Section 4.2 of the [paper](Article.pdf). No formal proof assistant or external reviewer was involved.

## Normalization and projection

The collision matrix projects onto the plane perpendicular to the separation and divides by its length. Writing the projection norm via a cross product costs a further inverse square. This gives the denominator $|v-w|^3$ in the paper. The factor $1/2$ from ordered pairs is retained. The bound by the product weight follows from

$$
(1+|v|^2)(1+|w|^2)-|v-w|^2=(1+v\cdot w)^2+|v\times w|^2.
$$

The covariance $Q$ uses $hf\,dv$ without division by its mass. Only centering uses the normalized mean. Half the squared norm of the doubly centered tensor sums to the diagonal covariance contribution plus $\|J\|_{\mathrm F}^2-(\operatorname{tr}J)^2$. The orthogonal projection removes the trace. The other projection $P$ fixes the fitted fields because $\mathbb E v=0$ and $\mathbb E|v|^2=3$. For the block matrix in Section 4.1, the only nonzero block of $PP^*$ is $I+LL^*$ and the only nonzero block of $(I-P)^*(I-P)$ is $I+L^*L$. This explains the equality of norms.

For the determinant bound, $K=Q^{-1}/2$ gives $\operatorname{tr}(KQ)=3/2$ and $\det(K)^{-1/2}=\sqrt{8\det Q}$. Substitution gives $4\det Q\ge e^{-5-8b}/(2A^2)$. The certificate in [check.py](check.py) uses the fourth power of the bound for $A$ so that no fractional powers need floating-point evaluation. The pointwise estimate for the field $B$ in Section 4.2 concerns $h|B|^2$. The script now makes that weight explicit in its comment and labels the corresponding norm.

## A second check of the full small-T interval

This calculation avoids the subdivision in the manuscript. Set $l=0.00046$, $r=0.00325$, $d=8.5\cdot10^{-8}$ and take $l\le t\le r$. Define

$$
a=80t-1/32,\quad p=t(t^3+d),\quad N=(4d-5t^3)a-(169a+11)p,\quad H=N^2-26^2\cdot11\,a p^2.
$$

Here $a,p>0$. If $N,H>0$, then $N>26\sqrt{11a}\,p$. Consequently

$$
\frac4t-\frac{9}{t+d/t^2}=\frac{4d-5t^3}{p}>
\left(13+\sqrt{\frac{11}{a}}\right)^2.
$$

This proves $R(t)>0$ and $1/32+11/R(t)^2<80t$ simultaneously. It avoids any reversal from squaring an expression of unknown sign.

For $P=N,H$ of degrees at most $j=5,10$, respectively, form the polynomial

$$
(1+z)^j P\left(\frac{l+rz}{1+z}\right).
$$

The script interpolates it from $z=0,1,\ldots,j$ by rational arithmetic. All six coefficients for $N$ and all eleven for $H$ are strictly positive. This covers $z\ge0$. The leading coefficient equals $P(r)$, covering the right endpoint separately. See the [recorded output](check_output.txt).

## Localized oscillations and the upper bound

The limit in frequency is taken for each fixed smooth cutoff. Its derivative can depend on the ball radius. No uniform gradient estimate as the radius shrinks is required. The perturbing multiplier is bounded below by $1-n^{-1/2}>0$, and its normalizing factor tends to one. The rescaled density has mass one, zero mean by symmetry and second moment three. The strict entropy slack survives for large $n$. The positive limit in (12) then guarantees $I(f_n)>0$.

For the singular kernel, splitting at unit distance gives $\sup_v\int |v-w|^{-1}F(w)\,dw\le 2\pi\|F\|_\infty+1$. Thus the difference map estimate holds, and the oscillatory mixed term has an integrable amplitude. In $D(f_n)/n$ the two diagonal terms each contribute half their nonoscillating integral before the outside factor of $1/2$. The final factor of $1/2$ cancels the one in (12).

For an additional moment check, write $r_j=\mathbb E|V|^j$ under $F_0$ and $c=2\rho$. Conditional exponential moments give

$$
r_2=3+c\mu_3,\quad
r_4=\mu_4+2c\mu_5+2c^2\mu_6,\quad
r_6=\mu_6+3c\mu_7+6c^2\mu_8+6c^3\mu_9.
$$

Then $M_4=1+2r_2+r_4$ and $M_6=1+3r_2+3r_4+r_6$. The rounded bounds of the paper yield $2\rho(1.003)\sqrt{18.65\cdot97.5}<0.12$. The endpoint is a bound on the infimum. The unperturbed axial density serves as a background for the limiting construction.
