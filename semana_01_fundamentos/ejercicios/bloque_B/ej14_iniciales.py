# Pide un nombre de tres palabras y muestra las iniciales en mayúscula.

nombre = input("Introduce un nombre para ver sus iniciales en mayúscula: ")

iniciales = nombre.split(" ")

for i in range(0, len(iniciales)):
    print(f"Inicial {i+1}: {iniciales[i][0].upper()}")
