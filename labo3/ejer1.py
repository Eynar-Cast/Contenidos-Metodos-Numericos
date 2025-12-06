#ejercico 1: Punto Fijo
import math

def g(x):
    return math.exp(-x)

x = 0.5
tol = 1e-6
max_iter = 50

for i in range(max_iter):
    x_next = g(x)
    if abs(x_next - x) < tol:
        break
    x = x_next

print("Raíz por Punto Fijo:", x)
print("Iteraciones:", i+1)


