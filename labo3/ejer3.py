#ejercico 3 : Secante
import math

def f(x):
    return x**2 - math.exp(-x)
 
x0 = 0.0
x1 = 1.0
tol = 1e-6
max_iter = 50

for i in range(max_iter):
    x2 = x1 - f(x1)*(x1 - x0)/(f(x1) - f(x0))
    if abs(x2 - x1) < tol:
        break
    x0, x1 = x1, x2

print("Raíz por Secante:", x2)
print("Iteraciones:", i+1)


