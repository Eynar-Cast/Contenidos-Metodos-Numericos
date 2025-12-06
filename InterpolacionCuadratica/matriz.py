import numpy as np

# Datos del problema
x0, y0 = 1, 2
x1, y1 = 3, 1
x2, y2 = 4, 3

print("=== PROBLEMA 1: ANÁLISIS TEÓRICO ===\n")

# ------------------------------------------------------------
# 1) Determinante para demostrar no colinealidad
# ------------------------------------------------------------
matriz = np.array([
    [x0, y0, 1],
    [x1, y1, 1],
    [x2, y2, 1]
])

det = np.linalg.det(matriz)
print("1) Determinante = ", det)

if abs(det) < 1e-10:
    print("Los puntos SON colineales.")
else:
    print("Los puntos NO son colineales.\n")


# ------------------------------------------------------------
# 2) Construcción del sistema para a, b, c
#    P(x) = a(x - 1)^2 + b(x - 1) + c
# ------------------------------------------------------------
print("2) Sistema para a, b, c:")

# Ecuación en x0: c = y0
# Ecuación en x1:
A1 = (x1 - x0)**2
B1 = (x1 - x0)
C1 = y1 - y0  # = a*A1 + b*B1

# Ecuación en x2:
A2 = (x2 - x0)**2
B2 = (x2 - x0)
C2 = y2 - y0

print(f"  c = {y0}")
print(f"  {A1}*a + {B1}*b = {C1}")
print(f"  {A2}*a + {B2}*b = {C2}\n")


# ------------------------------------------------------------
# 3) Cálculo manual usando la fórmula de Lagrange
# ------------------------------------------------------------
print("3) Cálculo de coeficientes con Lagrange:")

def lagrange_coeffs(x0, y0, x1, y1, x2, y2):
    # Expansión del polinomio cuadrático Lagrange para obtener a, b, c
    # L0, L1, L2 se expanden en forma ax^2 + bx + c

    # L0(x) = (x-x1)(x-x2) / ((x0-x1)(x0-x2))
    A0 = 1 / ((x0 - x1)*(x0 - x2))
    # expansión: (x-x1)(x-x2) = x^2 - (x1+x2)x + x1*x2
    a0 = A0
    b0 = -A0 * (x1 + x2)
    c0 = A0 * (x1 * x2)

    # L1(x)
    A1 = 1 / ((x1 - x0)*(x1 - x2))
    a1 = A1
    b1 = -A1 * (x0 + x2)
    c1 = A1 * (x0 * x2)

    # L2(x)
    A2 = 1 / ((x2 - x0)*(x2 - x1))
    a2 = A2
    b2 = -A2 * (x0 + x1)
    c2 = A2 * (x0 * x1)

    # P(x) = y0*L0 + y1*L1 + y2*L2
    a = y0*a0 + y1*a1 + y2*a2
    b = y0*b0 + y1*b1 + y2*b2
    c = y0*c0 + y1*c1 + y2*c2

    return a, b, c

a, b, c = lagrange_coeffs(x0, y0, x1, y1, x2, y2)

print("   a =", a)
print("   b =", b)
print("   c =", c)
