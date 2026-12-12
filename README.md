# Python: de cero a competente

Repositorio personal de estudio y repaso de Python 3. Está pensado para recuperar el nivel perdido y llegar, en **8 semanas**, a un nivel competente: escribir programas de varios cientos de líneas, organizarlos en módulos, manejar errores, trabajar con ficheros y bases de datos, usar objetos y escribir pruebas.

## Cómo está organizado

```
python-estudio/
├── README.md                  ← este archivo
├── requirements.txt           ← librerías externas (al principio, vacío)
├── .gitignore
├── .vscode/settings.json
├── chuleta/                   ← teoría de referencia para repasar
├── docs/
│   ├── guia_de_trabajo.md     ← cómo atacar un ejercicio y depurar en VS Code
│   └── registro_de_progreso.md← diario de estudio y errores frecuentes
├── plantillas/                ← esqueletos para empezar ejercicios y proyectos
├── repaso_continuo/           ← retos mixtos para cuando termines una semana
├── semana_01_fundamentos/
├── semana_02_control_de_flujo/
├── semana_03_colecciones/
├── semana_04_funciones_y_errores/
├── semana_05_ficheros_y_modulos/
├── semana_06_objetos/
├── semana_07_avanzado/
└── semana_08_pruebas_y_sqlite/
```

Dentro de **cada carpeta de semana** hay siempre lo mismo:

```
semana_0X_nombre/
├── README.md                  ← objetivos, plan de 5 sesiones y criterio de superación
├── apuntes/                   ← archivos .py para ejecutar y leer + errores típicos
├── ejercicios/
│   └── ejercicios.md          ← batería de ejercicios; tus soluciones van aquí (ejNN_nombre.py)
└── proyecto/
    └── ENUNCIADO.md           ← proyecto de cierre; tu código va aquí
```

## Plan de 8 semanas

| Semana | Tema | Proyecto de cierre |
| --- | --- | --- |
| [1](semana_01_fundamentos/README.md) | Sintaxis, tipos, operadores y cadenas | Calculadora de cuentas y propinas |
| [2](semana_02_control_de_flujo/README.md) | Condiciones y bucles | Adivina el número |
| [3](semana_03_colecciones/README.md) | Listas, tuplas, conjuntos, diccionarios y comprensiones | Agenda de contactos |
| [4](semana_04_funciones_y_errores/README.md) | Funciones y excepciones | Gestor de notas |
| [5](semana_05_ficheros_y_modulos/README.md) | Ficheros, JSON, CSV, módulos y librería estándar | Lista de tareas persistente |
| [6](semana_06_objetos/README.md) | Programación orientada a objetos | Biblioteca con préstamos |
| [7](semana_07_avanzado/README.md) | Generadores, decoradores, tipado y asincronía | Analizador de registros (logs) |
| [8](semana_08_pruebas_y_sqlite/README.md) | Pruebas, SQLite y calidad de código | Gestor de alumnos con base de datos y tests |

## Rutina de cada semana (1 hora al día, 5 días)

1. **Sesión 1 · Teoría.** Lee la sección de la chuleta y ejecuta `apuntes/01_*.py`.
2. **Sesión 2 · Teoría + práctica.** `apuntes/02_*.py` y los primeros ejercicios.
3. **Sesión 3 · Práctica.** Ejercicios de nivel Básico y Medio.
4. **Sesión 4 · Práctica y revisión.** Más ejercicios, uno de nivel Reto y lectura de `apuntes/errores_y_trucos.md`.
5. **Sesión 5 · Proyecto.** Lee `proyecto/ENUNCIADO.md` y constrúyelo por fases.

Al empezar cada sesión, dedica **10 minutos a repasar** dos ejercicios de semanas anteriores. Revisar a intervalos es lo que evita volver a olvidarlo todo.

## Reglas de oro

- **Escribe tú el código.** Copiar y pegar da sensación de aprender, pero no sirve. Teclea incluso los ejemplos de los apuntes.
- **Prueba cada ejercicio con varias entradas**, sobre todo con las raras.
- **Si te atascas más de 20 minutos**, escribe qué esperabas y qué ocurre, y pide ayuda con el código y el mensaje de error completo.
- **Rehaz sin mirar.** Si un ejercicio solo te sale con la chuleta abierta, todavía no lo sabes.
- **Sube cada semana a GitHub** con un mensaje de commit claro, por ejemplo `semana 03: ejercicios 1-12 y agenda fase 1`.

## Entorno

1. Instala Python 3 desde python.org y la extensión **Python** de VS Code.
2. Abre esta carpeta en VS Code (`Archivo → Abrir carpeta`).
3. Crea el entorno virtual con `Ctrl+Shift+P → Python: Create Environment → Venv`.
4. Ejecuta cualquier archivo con el botón ▶ de la esquina superior derecha.
5. En la semana 8 instalarás `pytest`; después anótalo en `requirements.txt`.

Detalles de depuración y trabajo diario en [`docs/guia_de_trabajo.md`](docs/guia_de_trabajo.md).

## ¿Qué significa «nivel competente»?

Al terminar deberías poder, sin ayuda externa más allá de la documentación:

- [ ] Escribir un programa de 200-400 líneas dividido en varios módulos.
- [ ] Elegir bien entre lista, tupla, conjunto y diccionario.
- [ ] Leer y guardar datos en texto, CSV, JSON y SQLite.
- [ ] Manejar errores con excepciones concretas y propias.
- [ ] Diseñar clases con herencia, propiedades y métodos especiales.
- [ ] Usar generadores, decoradores y gestores de contexto.
- [ ] Escribir pruebas con `pytest` y depurar con puntos de interrupción.
- [ ] Leer un mensaje de error y localizar la causa.

## Progreso

Lleva el diario en [`docs/registro_de_progreso.md`](docs/registro_de_progreso.md).
