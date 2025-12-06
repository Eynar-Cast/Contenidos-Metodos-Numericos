import numpy as np

# ------------------------------
# Datos del problema
# ------------------------------
x0, y0 = 1, 2
x1, y1 = 3, 1
x2, y2 = 4, 3

# ------------------------------
# 1) Determinante para colinealidad
# ------------------------------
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

# ------------------------------
# 2) Sistema para a, b, c
# ------------------------------
print("2) Sistema para a, b, c:")
A1 = (x1 - x0)**2
B1 = (x1 - x0)
C1 = y1 - y0

A2 = (x2 - x0)**2
B2 = (x2 - x0)
C2 = y2 - y0

print(f"  c = {y0}")
print(f"  {A1}*a + {B1}*b = {C1}")
print(f"  {A2}*a + {B2}*b = {C2}\n")

# ------------------------------
# 3) Calcular coeficientes con Lagrange
# ------------------------------
def lagrange_coeffs(x0, y0, x1, y1, x2, y2):
    # L0(x)
    A0 = 1 / ((x0 - x1)*(x0 - x2))
    a0 = A0
    b0 = -A0*(x1 + x2)
    c0 = A0*(x1*x2)
    
    # L1(x)
    A1 = 1 / ((x1 - x0)*(x1 - x2))
    a1 = A1
    b1 = -A1*(x0 + x2)
    c1 = A1*(x0*x2)
    
    # L2(x)
    A2 = 1 / ((x2 - x0)*(x2 - x1))
    a2 = A2
    b2 = -A2*(x0 + x1)
    c2 = A2*(x0*x1)
    
    # Coeficientes del polinomio P(x)
    a = y0*a0 + y1*a1 + y2*a2
    b = y0*b0 + y1*b1 + y2*b2
    c = y0*c0 + y1*c1 + y2*c2
    
    return a, b, c

a, b, c = lagrange_coeffs(x0, y0, x1, y1, x2, y2)
print("3) Coeficientes:")
print("   a =", a)
print("   b =", b)
print("   c =", c)

# ------------------------------
# 4) Evaluar polinomio en x dado (ej. x = 2.5)
# ------------------------------
def evaluar_pol(x, a, b, c, x0):
    return a*(x - x0)**2 + b*(x - x0) + c

x_eval = 2.5
y_eval = evaluar_pol(x_eval, a, b, c, x0)
print(f"\n4) Valor interpolado en x = {x_eval} → y = {y_eval}")
