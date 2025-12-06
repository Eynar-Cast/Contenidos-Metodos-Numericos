import math

x = 0.5
valor_real = math.exp(x)

print("n | aproximacion | error absoluto | error relativo")
for n in range(1, 6):  
    suma = 0
    for k in range(n):
        suma += x**k / math.factorial(k)
    err_abs = abs(valor_real - suma)
    err_rel = err_abs / valor_real
    print(n, "|", suma, "|", err_abs, "|", err_rel)
