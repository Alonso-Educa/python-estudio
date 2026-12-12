"""Semana 8 · Apuntes 1: sqlite3.

Usa una base de datos en memoria (":memory:"): no crea ficheros y desaparece
al terminar. Para una base persistente, cambia por sqlite3.connect("escuela.db").
"""
import sqlite3

conn = sqlite3.connect(":memory:")
conn.row_factory = sqlite3.Row            # acceso a columnas por nombre
conn.execute("PRAGMA foreign_keys = ON")  # SQLite no lo activa por defecto

# ------------------------------------------------------------- crear tablas
conn.executescript("""
CREATE TABLE cursos (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL UNIQUE
);
CREATE TABLE alumnos (
    id       INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre   TEXT NOT NULL,
    nota     REAL CHECK (nota BETWEEN 0 AND 10),
    curso_id INTEGER NOT NULL REFERENCES cursos(id)
);
""")

# ------------------------------------------------------------- insertar (SIEMPRE con parámetros)
conn.executemany("INSERT INTO cursos (nombre) VALUES (?)", [("1A",), ("1B",)])
conn.executemany(
    "INSERT INTO alumnos (nombre, nota, curso_id) VALUES (?, ?, ?)",
    [("Ana", 7.5, 1), ("Luis", 4.0, 1), ("Eva", 9.0, 2), ("Mario", 6.0, 2)],
)
conn.commit()

# ------------------------------------------------------------- consultar
for fila in conn.execute("SELECT * FROM alumnos ORDER BY nota DESC"):
    print(fila["id"], fila["nombre"], fila["nota"])

una = conn.execute("SELECT * FROM alumnos WHERE id = ?", (3,)).fetchone()
print(dict(una))                          # una fila como diccionario

print(conn.execute("SELECT * FROM alumnos WHERE nombre LIKE ?", ("%a%",)).fetchall().__len__(), "con 'a'")

# ------------------------------------------------------------- actualizar y borrar
cur = conn.execute("UPDATE alumnos SET nota = ? WHERE nombre = ?", (5.0, "Luis"))
print("filas modificadas:", cur.rowcount)
cur = conn.execute("DELETE FROM alumnos WHERE nombre = ?", ("Mario",))
print("filas borradas:", cur.rowcount)

# ------------------------------------------------------------- JOIN y GROUP BY
print("--- JOIN")
for fila in conn.execute("""
    SELECT a.nombre AS alumno, c.nombre AS curso, a.nota
    FROM alumnos a JOIN cursos c ON c.id = a.curso_id
    ORDER BY c.nombre, a.nombre
"""):
    print(f"{fila['alumno']:<6} {fila['curso']}  {fila['nota']}")

print("--- GROUP BY")
for fila in conn.execute("""
    SELECT c.nombre AS curso, COUNT(*) AS alumnos, ROUND(AVG(a.nota), 2) AS media
    FROM alumnos a JOIN cursos c ON c.id = a.curso_id
    GROUP BY c.id ORDER BY media DESC
"""):
    print(dict(fila))

# ------------------------------------------------------------- transacciones
try:
    with conn:                            # commit al salir; rollback si hay excepción
        conn.execute("UPDATE alumnos SET nota = 10 WHERE nombre = 'Ana'")
        conn.execute("INSERT INTO alumnos (nombre, nota, curso_id) VALUES ('X', 11, 1)")  # viola CHECK
except sqlite3.IntegrityError as e:
    print("Transacción deshecha:", e)
print("Nota de Ana (sigue igual):", conn.execute("SELECT nota FROM alumnos WHERE nombre='Ana'").fetchone()[0])

try:
    conn.execute("INSERT INTO alumnos (nombre, nota, curso_id) VALUES ('Y', 5, 99)")
except sqlite3.IntegrityError as e:
    print("Clave foránea:", e)

# ------------------------------------------------------------- INYECCIÓN SQL
def buscar_mal(nombre):
    consulta = f"SELECT nombre FROM alumnos WHERE nombre = '{nombre}'"   # ¡NUNCA!
    return conn.execute(consulta).fetchall()


def buscar_bien(nombre):
    return conn.execute("SELECT nombre FROM alumnos WHERE nombre = ?", (nombre,)).fetchall()


malicioso = "' OR '1'='1"
print("Con f-string devuelve", len(buscar_mal(malicioso)), "filas (¡todas!)")
print("Con parámetros devuelve", len(buscar_bien(malicioso)), "filas")

conn.close()
