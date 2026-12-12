"""Semana 5 · Apuntes 1: ficheros de texto, CSV, JSON y pathlib.

Todos los ficheros se crean en una carpeta temporal para no ensuciar tu repo.
Cambia TEMPORAL por una ruta tuya si quieres ver los ficheros después.
"""
import csv
import json
import tempfile
from datetime import datetime
from pathlib import Path

TEMPORAL = Path(tempfile.mkdtemp(prefix="apuntes_python_"))
print("Carpeta de trabajo:", TEMPORAL)

# ------------------------------------------------------------- texto
ruta = TEMPORAL / "saludos.txt"

with open(ruta, "w", encoding="utf-8") as f:      # "w" crea o BORRA y escribe
    f.write("Primera línea\n")
    f.write("Segunda línea con tildes: canción, niño\n")
    f.writelines(["Tercera\n", "Cuarta\n"])

with open(ruta, "a", encoding="utf-8") as f:      # "a" añade al final
    f.write("Quinta (añadida)\n")

with open(ruta, encoding="utf-8") as f:           # "r" por defecto
    contenido = f.read()
print(contenido)

with open(ruta, encoding="utf-8") as f:
    for numero, linea in enumerate(f, start=1):   # una línea cada vez
        print(f"{numero}: {linea.rstrip()}")

lineas = ruta.read_text(encoding="utf-8").splitlines()
print(len(lineas), "líneas")

# ------------------------------------------------------------- CSV
ruta_csv = TEMPORAL / "alumnos.csv"
alumnos = [
    {"nombre": "Ana", "curso": "1A", "nota": 7.5},
    {"nombre": "Luis", "curso": "1B", "nota": 4.0},
    {"nombre": "Eva", "curso": "1A", "nota": 9.0},
]
with open(ruta_csv, "w", newline="", encoding="utf-8") as f:
    escritor = csv.DictWriter(f, fieldnames=["nombre", "curso", "nota"])
    escritor.writeheader()
    escritor.writerows(alumnos)

with open(ruta_csv, newline="", encoding="utf-8") as f:
    filas = list(csv.DictReader(f))
print(filas[0])        # todo se lee como texto: hay que convertir
notas = [float(fila["nota"]) for fila in filas]
print("Media:", sum(notas) / len(notas))

# ------------------------------------------------------------- JSON
datos = {
    "titulo": "Pedido 17",
    "lineas": [{"producto": "Café", "unidades": 2, "precio": 3.5}],
    "pagado": False,
    "notas": None,
    "creado": datetime(2026, 12, 12, 10, 30).isoformat(),
}
ruta_json = TEMPORAL / "pedido.json"
ruta_json.write_text(json.dumps(datos, indent=2, ensure_ascii=False), encoding="utf-8")
print(ruta_json.read_text(encoding="utf-8"))

with open(ruta_json, encoding="utf-8") as f:
    recuperado = json.load(f)
print(recuperado["lineas"][0]["producto"], datetime.fromisoformat(recuperado["creado"]).year)

# JSON no admite conjuntos ni fechas directamente
try:
    json.dumps({"etiquetas": {"a", "b"}})
except TypeError as e:
    print("Error esperado:", e)
print(json.dumps({"etiquetas": sorted({"a", "b"})}))

# ------------------------------------------------------------- pathlib
carpeta = TEMPORAL / "informes" / "2026"
carpeta.mkdir(parents=True, exist_ok=True)
(carpeta / "enero.txt").write_text("datos", encoding="utf-8")

print(carpeta.exists(), carpeta.is_dir(), (carpeta / "enero.txt").stat().st_size)
print((carpeta / "enero.txt").name, (carpeta / "enero.txt").suffix, (carpeta / "enero.txt").stem)
print([p.name for p in TEMPORAL.iterdir()])
print([str(p.relative_to(TEMPORAL)) for p in TEMPORAL.rglob("*.txt")])
print("Ruta de este archivo:", Path(__file__).resolve().name)   # base para rutas robustas

# ------------------------------------------------------------- manejo de errores
try:
    (TEMPORAL / "no_existe.txt").read_text(encoding="utf-8")
except FileNotFoundError as e:
    print("No existe:", e.filename.split("/")[-1].split("\\")[-1])
