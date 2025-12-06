import math

def f(x):
    return math.sin(x)

def fp(x):
    return math.cos(x)

print("h | error forward | error centrado")
for k in range(1, 13):
    h = 10**(-k)
    forward = (f(1+h) - f(1)) / h
    central = (f(1+h) - f(1-h)) / (2*h)
    ef = abs(fp(1) - forward)
    ec = abs(fp(1) - central)
    print("1e-", k, "|", ef, "|", ec)
