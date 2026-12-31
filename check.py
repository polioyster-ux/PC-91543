"""Exact rational checks for the constants in Article.tex. Python 3, stdlib."""
from fractions import Fraction as Q
from math import comb, factorial

if not __debug__:
    raise RuntimeError("Run without -O so that assertions are enabled.")


def report(name, test):
    if not test:
        raise ArithmeticError(name)
    print("PASS  " + name)


def atan_bounds(d, n=10):
    # The n-term alternating sum ends in a negative term for even n.
    assert n % 2 == 0
    s = sum(Q((-1)**i, (2*i+1)*d**(2*i+1)) for i in range(n))
    return s, s + Q(1, (2*n+1)*d**(2*n+1))


# Machin identity for pi and a geometric majorant for the tail of exp(1).
a, b = atan_bounds(5)
c, d = atan_bounds(239)
pi_lo, pi_hi = Q('3.14'), Q(22, 7)
report("3.14 < pi < 22/7", pi_lo < 16*a-4*d < 16*b-4*c < pi_hi)
p = sum(Q(1, factorial(i)) for i in range(11))
e_lo, e_hi = Q('2.718'), Q('2.7183')
report("2.718 < e < 2.7183", e_lo < p < p+Q(12, 11*factorial(11)) < e_hi)

# Weighted covariance.  Gamma(15/4)^4 <= Gamma(3) Gamma(4)^3 = 432.
# A=5*pi*Gamma(15/4)*c^(-15/4), c=(15/16)*(8/3)^(2/5).
# The fourth power clears both the gamma bound and the fractional powers.
D0 = Q(85, 10**9)
A4_hi = (5*pi_hi)**4 * 432 * Q(16, 15)**15 * Q(3, 8)**6
report("4 det(Q) > 8.5e-8", (2*D0)**2 * A4_hi * e_hi**19 < 1)
tmax = Q('0.385')
report("t <= 0.385 and T > 0.00046", 4 < 27*tmax**2 and
       D0 > tmax*Q('0.00046')**2)

# Large T. Write x=M3/M5.  Bound the two square roots separately.
a0 = Q('2.47')
report("coefficient > 2.47", a0**3 * 4**2 < 3**5)
report("x <= 0.1", 1-2*a0/10 > 0 and
       (1-a0/10)/10 < Q('0.275')**2 and tmax/9 < Q('0.207')**2 and
       (Q('0.275')+Q('0.207'))**2 < Q('0.26'))
report("x >= 0.1", 1/(4*a0*Q(16, 15)) < Q('0.309')**2 and
       tmax/10 < Q('0.197')**2 and (Q('0.309')+Q('0.197'))**2 < Q('0.26'))
report("large-T threshold", Q('0.26') == 80*Q('0.00325'))

# Small T. The pointwise maximum of h|B|^2 occurs at |v|^2 = sqrt(57)-7.
u, v = Q('0.54'), Q('0.55')
report("weighted L2 norm of B < 13/8", (u+7)**2 < 57 < (v+7)**2 and
       v**2*(v+4)**4 < Q(13, 8)**4*(1+u)**7)
report("(1+13/sqrt(32))^2 < 11", Q('5.65')**2 < 32 and
       (1+13/Q('5.65'))**2 < 11)
steps = ['0.00046', '0.001', '0.0025', '0.003', '0.00325']
assert 2*D0 > Q(steps[-1])**3
upper = ['0.0361', '0.0618', '0.1222', '0.2269']
for l, r, k, bound in zip(steps, steps[1:], [48, 19, 11, Q(15, 2)], upper):
    L, R = Q(l), Q(r)
    report("T in [%s, %s], residual factor > %s" % (l, r, k),
           4/R - 9/(R + D0/R**2) > (13+k)**2 and
           Q(1, 32)+Q(11)/k**2 < Q(bound) < 80*L)


# A second certificate for the whole interval at once. See audit.md.
def numerator(t):
    a = 80*t-Q(1, 32)
    return (4*D0-5*t**3)*a - (169*a+11)*t*(t**3+D0)


def squared_gap(t):
    return numerator(t)**2 - 26**2*11*(80*t-Q(1, 32))*(t*(t**3+D0))**2


def positive_on_interval(poly, degree):
    # Interpolate (1+z)^degree * poly((lo+hi*z)/(1+z)) over Q.
    lo, hi = Q(steps[0]), Q(steps[-1])
    coefficients = [Q(0)]*(degree+1)
    for k in range(degree+1):
        value = (1+k)**degree * poly((lo+hi*k)/(1+k))
        term = [value]
        for i in range(degree+1):
            if i != k:
                # Multiply by (z-i)/(k-i), low degree first.
                term = [(x-i*y)/(k-i) for x, y in zip([0]+term, term+[0])]
        coefficients = [x+y for x, y in zip(coefficients, term)]
    assert coefficients[0] == poly(lo) and coefficients[-1] == poly(hi)
    return all(x > 0 for x in coefficients)


report("full interval, 6 positive coefficients", positive_on_interval(numerator, 5))
report("full interval, 11 positive coefficients", positive_on_interval(squared_gap, 10))

# Upper endpoint. mu[j] bounds E|X|^j in the unscaled model.
mu = {0: Q(1), 2: Q(3), 3: Q('5.87'), 4: Q('11.47'), 5: Q('24.34'),
      6: Q('51.6'), 7: Q(117), 8: Q(264), 9: Q(626), 10: Q(1480)}
for j in [0, 2, 4, 6]:
    assert mu[j]*(j+4)*9/pi_lo < mu[j+4]
for j in [3, 5, 7, 9]:
    assert mu[j-1]*mu[j+1] < mu[j]**2
report("longitudinal moment table", True)
rho = Q(7, 5000)


def bracket_even(j):
    return sum(comb(j, k)*factorial(k)*(2*rho)**k *
               sum(comb(j-k, i)*mu[3*k+2*i] for i in range(j-k+1))
               for k in range(j+1))


report("energy < 3.0165", bracket_even(1)-1 < Q('3.0165'))
report("M4 < 18.65, M6 < 97.5",
       bracket_even(2) < Q('18.65') and bracket_even(3) < Q('97.5'))
s = Q('1.003')
report("inverse scaling < 1.003", Q('3.0165') < 3*s**2)
report("normalized entropy < 1", s**3 < 36*rho*e_lo**3)
report("upper endpoint < 3/25", (2*rho*s)**2*Q('18.65')*Q('97.5') < Q(3, 25)**2)
report("endpoint ratio = 48/5 < 10", Q(3, 25)*80 == Q(48, 5) < 10)
print("All scalar checks passed. The analytic arguments are in Article.tex.")
