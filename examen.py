def interpolacion_lineal ( x0 , y0 , x1 , y1 , x ) :

    pendiente = ( y1 - y0 ) / ( x1 - x0 )

    y = y0 + pendiente * ( x - x0 )
    return y
print ( interpolacion_lineal ( 1 , 2 , 4, 5, 2.5 ) )  
