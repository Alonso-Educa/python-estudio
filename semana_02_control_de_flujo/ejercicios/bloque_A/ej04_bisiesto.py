# Indica si un año es bisiesto (divisible por 4, salvo los divisibles por 100 que no lo sean por 400).

anio = (int)(input("Introduce un año: "))

if anio % 4 == 0 and not (anio % 100 == 0 and anio % 400 != 0):
    print(f"El año introducido, {anio}, es bisiesto")
else:
    print("El año introducido, {anio}, no es bisiesto")
