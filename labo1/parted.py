import math

def g_directa(x):
    return math.sqrt(x+1) - math.sqrt(x)

def g_racionalizada(x):
    return 1 / (math.sqrt(x+1) + math.sqrt(x))

print("x | g_directa | g_racionalizada | error relativo directa")
for k in range(1, 13):
    x = 10**k
    gd = g_directa(x)
    gr = g_racionalizada(x)
    err = abs((gd - gr) / gr)
    print("1e", k, "|", gd, "|", gr, "|", err)
