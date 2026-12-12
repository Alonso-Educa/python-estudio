# Errores típicos y trucos · Semana 5

## Errores que vas a ver

| Problema | Causa | Arreglo |
| --- | --- | --- |
| `FileNotFoundError` | La ruta es relativa al directorio de ejecución, no al archivo | Usa `Path(__file__).parent / "datos.json"` |
| Se borra el contenido del fichero | Abriste con `"w"` | Usa `"a"` para añadir o lee antes de escribir |
| Caracteres raros (`Ã±`) | Codificación distinta | `encoding="utf-8"` al leer y escribir |
| `json.decoder.JSONDecodeError` | JSON mal formado o fichero vacío | Controla el caso `FileNotFoundError` y fichero vacío |
| `TypeError: Object of type set is not JSON serializable` | JSON no admite conjuntos, fechas ni objetos | Convierte a lista / texto antes de guardar |
| `ModuleNotFoundError` con tu módulo | El archivo no está en la misma carpeta o el nombre no es válido | Ejecuta desde la carpeta correcta, sin guiones ni espacios en el nombre |
| `import random` falla o se comporta raro | Tienes un archivo propio llamado `random.py` | Renombra tu archivo |
| `ImportError: cannot import name` | Importación circular | Reorganiza: el módulo común va en un tercero |
| Líneas en blanco extra en CSV (Windows) | Falta `newline=""` | `open(ruta, newline="", encoding="utf-8")` |

## Trucos

- `with` cierra el fichero aunque haya un error; nunca uses `open` sin `with`.
- Leer un fichero grande: `for linea in f:` (una línea cada vez) en lugar de `f.read()`.
- JSON: `json.dumps(obj, indent=2, ensure_ascii=False)` para ver el resultado con tildes y formato.
- `Path.home()`, `Path.cwd()` y `Path(__file__)` te sitúan en el sistema de archivos.
- `Path("a") / "b" / "c.txt"` une rutas correctamente en cualquier sistema operativo.
- Antes de sobrescribir datos importantes, escribe en un fichero temporal y renómbralo (`Path.replace`).
- `datetime.now().isoformat(timespec="seconds")` es perfecto para guardar fechas en JSON.
- Los datos de ejemplo van en `datos/` y no se suben si contienen información personal: añádelos a `.gitignore`.

## Autotest

1. ¿Qué diferencia hay entre los modos `"w"`, `"a"` y `"r+"`?
2. ¿Por qué se usa `with open(...)`?
3. ¿Qué devuelve `json.load(f)` y qué recibe `json.loads(texto)`?
4. ¿Para qué sirve `if __name__ == "__main__":`?
5. ¿Qué pasa si llamas a tu archivo `json.py`?

Respuestas: 1) `w` trunca, `a` añade al final, `r+` lee y escribe sin truncar; 2) cierra el fichero aunque haya errores; 3) `load` lee desde un fichero, `loads` desde una cadena; 4) ejecuta ese código solo si el archivo se lanza directamente, no al importarlo; 5) tu archivo sombrea al módulo estándar y fallan los `import json`.
