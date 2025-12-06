n =int(input("Ingrese un número entero no negativo: "))

a = 0
b = 1
c = a + b
for i in range(n):
    print(a)
    a = b
    b = c
    c = a + b
