"""Check the Freudenburg extension and the change of fiber generators."""

from sympy import Matrix, diff, expand, series, symbols

x, y, z, w, j = symbols("x y z w j")
variables = (x, y, z)
F = x*z - y**2
H = x**5 + F**2*y
G = F**4*z + 2*x**4*F**2*y + x**9
q = 1 - F*G
s = q*w + G*H


def differential(poly):
    return Matrix([diff(poly, var) for var in variables])


def zero(poly, label):
    assert expand(poly) == 0, label
    print(label)


delta = -differential(F).cross(differential(G))
zero(x*G - F**5 - H**2, "xG = F^5 + H^2")
zero(delta.dot(differential(H)) - F**2*G, "delta(H) = F^2 G")
zero(delta.dot(differential(F)), "delta(F) = 0")
zero(delta.dot(differential(G)), "delta(G) = 0")
zero(q*(1 + F*G) + G*(F**2*G) - 1, "D(s) = 1")
zero((q*j + H).subs(j, F*w - H) - F*s, "first defining equation")
zero(s.subs(w, G*j) - G*(q*j + H), "second defining equation")
zero(G*(F*w - H) - w + s, "first composition")
zero(F*G*j - H - j + (q*j + H), "second composition")

# Along F=0 use formal parameter e with x invertible and y free.
e = symbols("e")
jet = lambda poly, order: series(poly, e, 0, order).removeO().expand()
h_jet = x**5 + e**2*y
g_jet = jet((e**5 + h_jet**2)/x, 3)
r_jet = jet(h_jet/(1-e*g_jet), 3)
x_jet = jet(x + e*(2-e*g_jet)*r_jet**2, 3)
p_jet = jet(x_jet**5 - 9*e*x_jet**14, 3)
zero(r_jet - p_jet - e**2*(y+198*x**23), "Y modulo F")
