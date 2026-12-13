import datetime

# Pide el año de nacimiento y muestra la edad que se cumple este año.

anio = (int)(input("Introduce tu año de nacimiento: "))
actual = datetime.datetime.now()

print(f"Has nacido en el año: {anio}")
print(f"Este año cumples {actual.year - anio}")
