# Con tres lados indica si forman un triángulo (cada lado menor que la suma de los otros dos) y de qué tipo es: equilátero, isósceles o escaleno.
lado1 = (int)(input("Introduce los grados del lado 1 del triángulo: "))
lado2 = (int)(input("Introduce los grados del lado 2 del triángulo: "))
lado3 = (int)(input("Introduce los grados del lado 3 del triángulo: "))

if lado1 + lado2 + lado3 == 180:
    if lado1 == lado2 == lado3:
        print(f"El triángulo es equilátero")
    elif lado1 != lado2 != lado3:
        print(f"El triángulo es escaleno")
    else:
        print(f"El triángulo es isósceles")
else:
    print("La suma de los ángulos no es 180 grados, no es un triángulo")
