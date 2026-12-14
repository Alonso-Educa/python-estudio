# Cuenta las vocales de una frase recorriéndola con `for` (sin usar `count`).

frase = input("Introduce una frase: ")

vocales = {
    "total": 0,
    "a": 0,
    "e": 0,
    "i": 0,
    "o": 0,
    "u": 0,
}

for i in range(len(frase)):
    for clave in vocales.keys():
        if clave != "total" and frase[i] == clave:
            vocales[clave] += 1
            vocales["total"] += 1


for clave, valor in vocales.items():
    if clave == "total":
        print(f"En la frase introducida hay {valor} vocales")
    else:
        print(f"La vocal {clave} está repetida {valor} veces")
