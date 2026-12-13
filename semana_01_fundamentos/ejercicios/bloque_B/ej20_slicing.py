# Con `"programacion"` muestra: las 4 primeras letras, las 3 últimas, de 2 en 2, invertida y sin la primera ni la última.

palabra = "programacion"

print(f"4 primeras letras: {palabra[:4]}")
print(f"3 últimas letras: {palabra[-3:]}")
print(f"De 2 en 2: {palabra[::2]}")
print(f"Invertida: {palabra[::-1]}")
print(f"Sin la primera ni la última: {palabra[1:-1]}")
