# Muestra un título centrado en 40 columnas, entre dos líneas de `=` (usa `center`).

frase = input("Introduce una frase: ").title()

separador = "=" * 40  # lo mismo que usar un for añadiendo los '='

print(separador)
print(frase.center(40))
print(separador)
