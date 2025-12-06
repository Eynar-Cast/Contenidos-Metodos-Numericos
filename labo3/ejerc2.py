#ejercico 2 : Newton-Raphson
import math

def f(x):
    return x**3 - 2*x**2 - 5

def df(x):
    return 3*x**2 - 4*x

x = 2.5
tol = 1e-6
max_iter = 50

for i in range(max_iter):
    x_next = x - f(x)/df(x)
    if abs(x_next - x) < tol:
        break
    x = x_next

print("Raíz por Newton-Raphson:", x)
print("Iteraciones:", i+1)


