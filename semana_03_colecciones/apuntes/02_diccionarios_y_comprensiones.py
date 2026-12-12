"""Semana 3 · Apuntes 2: diccionarios, comprensiones y estructuras anidadas."""
from collections import Counter, defaultdict

# ------------------------------------------------------------- diccionarios
persona = {"nombre": "Ana", "edad": 30}
persona["ciudad"] = "Salamanca"       # añadir
persona["edad"] += 1                  # modificar
print(persona)

print(persona.get("telefono"))               # None (sin error)
print(persona.get("telefono", "sin datos"))  # valor por defecto
print("edad" in persona)                     # busca claves

for clave in persona:
    print(clave, "->", persona[clave])
for clave, valor in persona.items():
    print(f"{clave}: {valor}")
print(list(persona.keys()), list(persona.values()))

del persona["ciudad"]
print(persona.pop("edad"), persona)

# setdefault y agrupar
grupos = {}
for palabra in ["sol", "luna", "mar", "cielo", "paz"]:
    grupos.setdefault(len(palabra), []).append(palabra)
print(grupos)

# Contar: a mano, con defaultdict y con Counter
texto = "uno dos tres dos tres tres"
cuenta = {}
for p in texto.split():
    cuenta[p] = cuenta.get(p, 0) + 1
print(cuenta)

cuenta2 = defaultdict(int)
for p in texto.split():
    cuenta2[p] += 1
print(dict(cuenta2))

cuenta3 = Counter(texto.split())
print(cuenta3, cuenta3.most_common(2))

# Ordenar un diccionario por valores
puntos = {"ana": 7, "luis": 9, "eva": 5}
orden = sorted(puntos.items(), key=lambda kv: kv[1], reverse=True)
print(orden)
print(max(puntos, key=puntos.get))

# Unir diccionarios
a = {"x": 1, "y": 2}
b = {"y": 20, "z": 3}
print(a | b)            # los valores de b ganan en caso de choque

# ------------------------------------------------------------- comprensiones
cuadrados = [n ** 2 for n in range(1, 8)]
pares = [n for n in range(20) if n % 2 == 0]
etiqueta = ["par" if n % 2 == 0 else "impar" for n in range(5)]
print(cuadrados, pares, etiqueta)

longitudes = {p: len(p) for p in ["sol", "luna", "cielo"]}
iniciales = {p[0] for p in ["sol", "sombra", "luna"]}
print(longitudes, iniciales)

# Comprensión con dos bucles (se lee igual que los bucles anidados)
pares_de_coordenadas = [(x, y) for x in range(2) for y in range(3)]
print(pares_de_coordenadas)

# Generador: no crea la lista completa en memoria
total = sum(n * n for n in range(1000))
print(total)

# ------------------------------------------------------------- estructuras anidadas
alumnos = [
    {"nombre": "Ana", "notas": [7, 9, 8]},
    {"nombre": "Luis", "notas": [4, 5, 6]},
    {"nombre": "Eva", "notas": [10, 9, 10]},
]
for alumno in alumnos:
    media = sum(alumno["notas"]) / len(alumno["notas"])
    print(f"{alumno['nombre']:<6} {media:5.2f}")

mejor = max(alumnos, key=lambda a: sum(a["notas"]) / len(a["notas"]))
print("Mejor:", mejor["nombre"])
aprobados = [a["nombre"] for a in alumnos if min(a["notas"]) >= 5]
print("Aprobados en todo:", aprobados)
