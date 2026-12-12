"""Semana 2 · Apuntes 1: condiciones.

Cambia los valores de las variables de prueba y comprueba qué rama se ejecuta.
"""

# ------------------------------------------------------------- if / elif / else
nota = 7.5

if nota >= 9:
    print("Sobresaliente")
elif nota >= 7:
    print("Notable")
elif nota >= 5:
    print("Aprobado")
else:
    print("Suspenso")
# Solo se ejecuta la PRIMERA rama cuya condición sea verdadera.

# ------------------------------------------------------------- operadores lógicos
edad = 20
tiene_carnet = True

if edad >= 18 and tiene_carnet:
    print("Puede conducir")

if edad < 18 or not tiene_carnet:
    print("No puede conducir")

# Comparaciones encadenadas
if 18 <= edad < 65:
    print("Edad laboral")

# in con colecciones
dia = "sábado"
if dia in ("sábado", "domingo"):
    print("Fin de semana")

# ------------------------------------------------------------- trampas habituales
x = 2
print(x == 1 or 2)        # ¡Siempre verdadero! Equivale a (x == 1) or 2 -> 2
print(x == 1 or x == 2)   # Correcto
print(x in (1, 2))        # Más claro todavía

# ------------------------------------------------------------- verdadero / falso
nombre = ""
if not nombre:
    print("El nombre está vacío (cadena vacía es falsa)")

lista = []
if not lista:
    print("Lista vacía: falsa")

# ------------------------------------------------------------- operador ternario
estado = "mayor" if edad >= 18 else "menor"
print(estado)

# Con None se usa 'is', no '=='
resultado = None
if resultado is None:
    print("Aún no hay resultado")

# ------------------------------------------------------------- match
def describir(comando):
    match comando.split():
        case ["salir"]:
            return "Saliendo"
        case ["sumar", a, b]:
            return f"Suma: {int(a) + int(b)}"
        case ["saludar", nombre]:
            return f"Hola, {nombre}"
        case [("ayuda" | "help")]:
            return "Comandos: salir, sumar a b, saludar nombre"
        case _:
            return "No entiendo"


for c in ["salir", "sumar 2 3", "saludar Ana", "help", "bailar"]:
    print(f"{c!r:>14} -> {describir(c)}")

# match con valores simples
def tipo_dia(n):
    match n:
        case 1 | 2 | 3 | 4 | 5:
            return "laborable"
        case 6 | 7:
            return "fin de semana"
        case _:
            return "no válido"


print(tipo_dia(3), tipo_dia(7), tipo_dia(9))
