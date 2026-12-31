"""Supplementary numerical cross-checks. The proof uses no quadrature."""
import numpy as np
from numpy.polynomial.legendre import leggauss

# A nonuniform finite measure to test the tensor identity by double centering.
rng = np.random.default_rng(91543)
worst = 0.0
for n in range(5, 65):
    v = rng.normal(size=(n, 3)) * [1, .2, .03]
    p = rng.random(n)
    p /= p.sum()
    w = p*(1+(v*v).sum(axis=1))**(-1.5)
    prob = w/w.sum()
    u = v-prob@v
    s, axes = np.linalg.eigh((u.T*w)@u)
    u = u@axes
    g = rng.normal(size=u.shape)
    g -= prob@g
    g -= u * ((g*u).sum(axis=1)@w)/s.sum()
    cross = np.cross(u[:, None]-u, g[:, None]-g)
    center = np.einsum('ijk,j->ik', cross, prob)
    z = cross-center[:, None]-center+prob@center
    lhs = .5*w@(z*z).sum(axis=2)@w
    rhs = (s.sum()-s)@(w@(g*g))+(((u.T*w)@g)**2).sum()
    worst = max(worst, abs(lhs-rhs))
    assert np.isclose(lhs, rhs, rtol=1e-12, atol=1e-14)
print("Finite-measure identity, 60 trials, max absolute error %.3g" % worst)

# Integrate the upper example without using its moment recurrence.
# t=sqrt(beta) X^2, l=|Y|^2/(2 rho |X|^3). Densities 2t exp(-t^2), exp(-l).
rho = 7/5000
beta = np.pi/36
for n in (80, 160, 320):
    z, w = leggauss(n)
    t = (4*(z+1))[:, None]
    l = 40*(z+1)
    p = (4*w[:, None])*(40*w)*2*t*np.exp(-t*t-l)
    x2 = t/np.sqrt(beta)
    y2 = 2*rho*x2**1.5*l
    r2 = x2+y2
    energy = (p*r2).sum()
    scale = np.sqrt(3/energy)
    entropy = (p*(np.log(beta/(np.pi*rho))-t*t-l)).sum()-3*np.log(scale)
    m5 = (p*(1+scale**2*r2)**2.5).sum()
    a11 = (p*y2/r2**1.5).sum()/scale
    print("n=%3d mass=%.10f E2=%.9f H=%.9f M5=%.9f A11=%.9f product=%.9f"
          % (n, p.sum(), energy, entropy, m5, a11, m5*a11))
    assert abs(p.sum()-1)<1e-9 and 3 < energy < 3.0165
    assert entropy<1 and m5*a11 < .12
