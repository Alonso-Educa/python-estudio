# Pide tres números y muestra el mayor sin usar `max`.

numeros = []
max = 0
min = 999999999

for i in range(3):
    numero = (float)(input(f"Introduce el número {i}: "))
    numeros.append(numero)
    max = numero if numero>max else max
    min = numero if numero<min else min

# no permite hacer un join de un array si este contiene numeros, debe parsearse a string antes
# map(str,array) convierte todos los valores del array en string
print(f"La lista de numeros es: {", ".join(map(str,numeros))}")
print(f"El mayor de todos los numeros es: {max}")
print(f"El menor de todos los numeros es: {min}")
