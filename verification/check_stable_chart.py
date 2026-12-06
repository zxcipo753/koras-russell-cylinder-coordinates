"""Test constant-direction triangular changes in Family 047's five-coordinate chart."""

import sympy as sp


def field(point):
    p, s, u, M, e = map(sp.Integer, point)
    assert p != 0
    q = s**2 + u**3
    K = 2*q + 6*s*q**2 + 4*s**2*q**3 - q**4
    C = M**2*K
    L = p*u - p**2*C + p**3*e
    F = 4*s**2*L + (1 + 2*s*q)*M
    J = -(1 - 2*s*q)*L + q**2*M
    x = q + p**2*F

    du = p**2
    ds = 3*p**2*x*u**2
    dF = -(6*s*x + 3)*u**2
    dJ = -3*x**2*u**2
    dq = 2*s*ds + 3*u**2*du
    dM = ((1-2*s*q)*dF - 2*(q*ds+s*dq)*F
          + 8*s*ds*J + 4*s**2*dJ)
    dL = 2*q*dq*F + q**2*dF - 2*(q*ds+s*dq)*J - (1+2*s*q)*dJ
    dK = ((2 + 12*s*q + 12*s**2*q**2 - 4*q**3)*dq
          + (6*q**2 + 8*s*q**3)*ds)
    dC = 2*M*dM*K + M**2*dK
    de = (dL - p*du + p**2*dC)/p**3
    return [ds, du, dM, de]


origin = (2, 1, 1, 1, 1)
for axis, name in enumerate(("p", "s", "u", "M", "e")):
    rows = []
    for value in (1, 2, 3, 4):
        point = list(origin)
        point[axis] = value
        rows.append(field(point))
    matrix = sp.Matrix(rows)
    determinant = matrix.det()
    if axis != 4:
        assert determinant != 0
    print(f"{name}: rank {matrix.rank()}, exact determinant {determinant}")

v0 = sp.Matrix(field((1, 0, 1, 1, 0)))
v1 = sp.Matrix(field((1, 0, 1, 1, 1)))
assert v1 - v0 == sp.Matrix([0, 0, 0, 12])
print("e-line difference is 12 times the e-direction")
