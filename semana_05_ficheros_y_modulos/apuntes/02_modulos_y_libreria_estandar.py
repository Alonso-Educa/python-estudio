"""Semana 5 · Apuntes 2: módulos y librería estándar.

Para practicar la importación de módulos propios, crea al lado de este archivo
un `utilidades.py` y escribe `from utilidades import saludar`.
"""
import logging
import re
import random
import statistics
from collections import Counter, deque, namedtuple
from datetime import date, datetime, timedelta
from itertools import combinations, permutations, product, islice

# ------------------------------------------------------------- formas de importar
import math                      # math.sqrt(9)
import datetime as dt            # alias
from math import pi, sqrt        # nombres sueltos
print(math.sqrt(9), sqrt(16), round(pi, 3), dt.date(2026, 12, 12).strftime("%d/%m/%Y"))

# ------------------------------------------------------------- datetime
hoy = date(2026, 12, 12)         # fecha fija para que el resultado sea reproducible
navidad = date(2026, 12, 25)
print("Días hasta Navidad:", (navidad - hoy).days)
print(hoy + timedelta(days=30), hoy.strftime("%A %d de %B"), hoy.weekday())
nacimiento = date(1999, 5, 20)
edad = hoy.year - nacimiento.year - ((hoy.month, hoy.day) < (nacimiento.month, nacimiento.day))
print("Edad:", edad)
print(datetime.strptime("25/12/2026 18:30", "%d/%m/%Y %H:%M"))

# ------------------------------------------------------------- random
random.seed(42)                  # con semilla, resultados repetibles
print(random.randint(1, 6), random.choice(["a", "b", "c"]), random.sample(range(1, 50), 3))
lista = [1, 2, 3, 4, 5]
random.shuffle(lista)
print(lista)

# ------------------------------------------------------------- collections
print(Counter("abracadabra").most_common(3))
ultimos = deque(maxlen=3)
for n in range(6):
    ultimos.append(n)
print(list(ultimos))
Punto = namedtuple("Punto", ["x", "y"])
p = Punto(3, 4)
print(p.x, p.y, p)

# ------------------------------------------------------------- statistics
datos = [4, 8, 6, 5, 3, 8, 9]
print(statistics.mean(datos), statistics.median(datos), statistics.mode(datos),
      round(statistics.stdev(datos), 2))

# ------------------------------------------------------------- re (expresiones regulares)
texto = "Contacta con ana@correo.es o luis.g@mail.com. Teléfonos: 600123456 y 911222333."
print(re.findall(r"[\w.]+@[\w.]+\.\w+", texto))
print(re.findall(r"\b\d{9}\b", texto))
print(re.sub(r"\d", "#", "Tel 600123456"))
m = re.search(r"(\d{2})/(\d{2})/(\d{4})", "Fecha: 25/12/2026")
if m:
    print(m.group(0), m.groups())

# ------------------------------------------------------------- itertools
print(list(combinations("ABC", 2)))
print(list(permutations("ABC", 2))[:4])
print(list(product([0, 1], repeat=2)))
print(list(islice(range(100), 5, 10)))

# ------------------------------------------------------------- logging
logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s", force=True)
logging.debug("No se muestra: nivel por debajo de INFO")
logging.info("Programa iniciado")
logging.warning("Esto es un aviso")

# ------------------------------------------------------------- cuándo se ejecuta cada cosa
print("__name__ vale:", __name__)   # '__main__' si ejecutas este archivo directamente

if __name__ == "__main__":
    print("Solo se imprime al ejecutar el archivo, no al importarlo")
