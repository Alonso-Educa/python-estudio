# Cuenta cuántas veces aparece cada vocal en una frase (usa `count` y `lower`).

frase = input("Introduce una frase: ").lower()

vocales = {
    "a": frase.count("a") + frase.count("á"),
    "e": frase.count("e") + frase.count("é"),
    "i": frase.count("i") + frase.count("í"),
    "o": frase.count("o") + frase.count("ó"),
    "u": frase.count("u") + frase.count("ú"),
}

for clave, valor in vocales.items():
    print(f"Vocal {clave}: {valor} veces")
