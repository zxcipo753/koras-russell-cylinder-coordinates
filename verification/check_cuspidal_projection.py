"""Check the normalized special plane map in the Russell cubic example."""

import sympy as sp


s, w, u, v = sp.symbols("s w u v")
image = {u: s**3 + w**2, v: w - s**2}
quartic = s**4 + s**3 + 2*v*s**2 + v**2 - u
restored_w = v + s**2

assert sp.expand(quartic.subs(image, simultaneous=True)) == 0
assert sp.expand(restored_w.subs(image, simultaneous=True) - w) == 0
assert sp.expand(image[v].subs(w, restored_w) - v) == 0
assert sp.expand(image[u].subs(w, restored_w) - u - quartic) == 0

specialization = sp.Poly(quartic.subs({u: 1, v: 0}), s)
assert specialization.degree() == 4
assert specialization.gcd(specialization.diff()).degree() == 0
assert specialization.eval(0) != 0

jacobian = sp.Matrix([image[u], image[v]]).jacobian([s, w]).det()
assert sp.expand(jacobian - (3*s**2 + 4*s*w)) == 0
assert jacobian.subs(s, 0) == 0

# The coordinate pair (w, z+w*t**2) gives a generically finite map
# that loses a sheet over w=0. Both sample fibers are reduced.
nonfinite = w*s**4 + s**3 - 1
for value, degree in [(1, 4), (0, 3)]:
    fiber = sp.Poly(nonfinite.subs(w, value), s)
    assert fiber.degree() == degree
    assert fiber.gcd(fiber.diff()).degree() == 0
print("Quartic presentation, inverse, cusp Jacobian, finite and nonfinite fibers: PASS")
