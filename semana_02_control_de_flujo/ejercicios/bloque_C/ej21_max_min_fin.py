import math

# Pide números hasta que se escriba «fin». Muestra cuántos fueron, el mayor, el menor y la media.

entrada = ""
numeros = []
while entrada != "fin":
    entrada = input("Introduce un numero ('fin' para salir): ")

    if entrada != "fin":
        if entrada.isdigit():
            entrada = (float)(entrada)
            numeros.append(entrada)


print(f"La cantidad de números introducidos ha sido: {len(numeros)}")
print(f"El mayor de los números introducidos ha sido: {max(numeros):.2f}")
print(f"El menor de los números introducidos ha sido: {min(numeros):.2f}")
print(f"La suma de los números introducidos ha sido: {sum(numeros):.2f}")
print(f"La media de los números introducidos ha sido: {sum(numeros)/len(numeros):.2f}")
