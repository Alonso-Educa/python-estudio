# Indica si una frase es palíndromo ignorando mayúsculas y espacios.

cadena = input("Introduce una cadena: ")

nueva = cadena.replace(" ", "")
palindromo = True if nueva == nueva[::-1] else False

print(f"La cadena {cadena} es palindromo? {palindromo}")
