"""Exact polynomial identities for the Family 047 section x=p (SymPy)."""
from sympy import expand, groebner, symbols

p, b, u, g, s, j, f = symbols("p b u g s j f")
ell = b**2 + u**3
d = u - 1
k = 2*b*d + (ell + p*d)**2
kr = p**2*g + ell - p
to_kr = {s: b + p*ell + p**2*d,
         j: -ell - p*d,
         f: (1 + 2*p*b)*g - 2*b - k}

b_old = s + p*j
g_old = ((1 - 2*p*b)*(f + 2*b + k) + 4*b**2*(p - ell)).subs(b, b_old)
to_section = {b: b_old, g: g_old}
section = (s**2 + u**3 + p**2*f - p,
           p**2*f - (1 + 2*s*p)*j - p**2*j**2 - p*u)

def verify(basis, identities):
    for expr in identities:
        assert basis.reduce(expand(expr))[1] == 0

forward = groebner([kr], g, b, u, p, order="grevlex")
backward = groebner(section, j, f, s, u, p, order="grevlex")
verify(forward, [q.xreplace(to_kr) for q in section])
verify(backward, [kr.xreplace(to_section)])
verify(forward, [to_section[v].xreplace(to_kr) - v for v in (b, g)])
verify(backward, [to_kr[v].xreplace(to_section) - v for v in (s, j, f)])
print("PASS: both defining ideals and both compositions; p and u fixed.")
