# F u n c i n de i n t e r p o l a c i n lineal
def interpolacion_lineal ( x0 , y0 , x1 , y1 , x ) :
# Calcular la pendiente
    pendiente = ( y1 - y0 ) / ( x1 - x0 )
# Usar la f r m u l a de i n t e r p o l a c i n
    y = y0 + pendiente * ( x - x0 )
    return y
print ( interpolacion_lineal ( 1 , 2 , 3 , 4 , 2 ) )  # Deber a imprimir 3.0

