"""Semana 1 · Apuntes 2: cadenas y formato.

Ejecuta el archivo y cambia las cadenas de ejemplo para ver cómo reaccionan
los métodos.
"""

s = "Programación en Python"

print("--- indexado y troceado")
print(s[0], s[-1])            # primera y última letra
print(s[0:5], s[:5], s[12:])  # el final del rango no se incluye
print(s[::-1])                # invertida
print(s[::2])                 # de dos en dos
print(len(s))
# s[0] = "p"   # TypeError: las cadenas son inmutables

print("--- métodos que devuelven una cadena nueva (la original no cambia)")
print(s.upper(), s.lower(), s.title(), s.swapcase())
print("   espacios   ".strip() + "|", "xxhixx".strip("x"))
print(s.replace("Python", "Java"))

print("--- búsqueda")
print(s.find("Py"), s.find("zzz"))      # posición o -1
print(s.count("o"), s.startswith("Pro"), s.endswith("on"))
print("Python" in s, "java" not in s)

print("--- dividir y unir")
palabras = s.split()
print(palabras)
print("a,b,,c".split(","))
print("-".join(palabras))
print("línea1\nlínea2".splitlines())

print("--- comprobaciones")
print("123".isdigit(), "abc".isalpha(), "abc123".isalnum(), "ABC".isupper())

print("--- comparar cadenas")
print("a" < "b", "Zeta" < "abeja")     # mayúsculas van antes que minúsculas
print(ord("A"), ord("a"), chr(97))

print("--- caracteres especiales")
print("Tabulador:\tfin")
print("Comillas: \"dobles\" y 'simples'")
print(r"C:\carpeta\nueva")            # cadena cruda: no interpreta \n
print("""Varias
líneas""")

print("--- f-strings y formato numérico")
precio = 1234.5678
unidades = 7
print(f"Precio: {precio:.2f} €")         # dos decimales
print(f"Precio: {precio:,.2f} €")        # separador de miles (estilo inglés)
print(f"Unidades: {unidades:05d}")       # relleno con ceros
print(f"{'izq':<10}|{'der':>10}|{'cen':^10}|")
print(f"{0.256:.1%}")                    # porcentaje
print(f"{unidades=}")                    # nombre y valor, útil para depurar
print(f"{3 + 4 = }")

print("--- tabla alineada")
productos = [("Pan", 2, 0.85), ("Leche", 6, 1.1), ("Queso", 1, 7.45)]
for nombre, cantidad, precio in productos:
    print(f"{nombre:<10}{cantidad:>3} x {precio:>6.2f} = {cantidad * precio:>7.2f}")
