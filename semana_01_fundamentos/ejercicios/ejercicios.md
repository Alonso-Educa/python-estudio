# Batería de ejercicios · Semana 01 · Fundamentos

**Cómo usarla**

- Crea un archivo por ejercicio en esta carpeta, con el nombre indicado (por ejemplo `ej01_hola.py`).
- Empieza todos con la plantilla de `plantillas/ejercicio.py` (función `main()` y bloque `if __name__ == "__main__":`).
- Niveles: **Básico** (aplicar lo visto), **Medio** (combinar varias ideas), **Reto** (requiere pensar el algoritmo).
- Marca la casilla cuando funcione **y** lo hayas probado con al menos tres entradas distintas, incluida una rara (vacío, cero, negativo...).
- No hace falta hacerlos todos de golpe: son una cantera. Si quieres más, rehaz los que fallaste días después.

**Consejo de la semana:** no avances hasta entender por qué `input()` devuelve texto y qué ocurre si lo sumas a un número. Es el error más común de esta semana.

## Bloque A · Calentamiento con números

- [X] **01** · `ej01_hola.py` · *Básico* · Muestra «Hola, mundo» y después tu nombre en la misma línea usando `print` con `sep` y `end`.
- [X] **02** · `ej02_operaciones.py` · *Básico* · Pide dos enteros y muestra suma, resta, producto, división real, división entera y resto.
- [X] **03** · `ej03_edad.py` · *Básico* · Pide el año de nacimiento y muestra la edad que se cumple este año.
- [X] **04** · `ej04_temperatura.py` · *Básico* · Convierte de Celsius a Fahrenheit y a Kelvin, con dos decimales.
- [X] **05** · `ej05_circulo.py` · *Básico* · Pide el radio y muestra el área y el perímetro con `math.pi`, a dos decimales.
- [X] **06** · `ej06_segundos.py` · *Medio* · Convierte un número de segundos a formato `hh:mm:ss` (por ejemplo, 3725 → `01:02:05`).
- [X] **07** · `ej07_intercambio.py` · *Básico* · Pide dos valores e intercámbialos sin usar una variable auxiliar.
- [X] **08** · `ej08_propina.py` · *Básico* · Pide el importe, el porcentaje de propina y el número de personas. Muestra cuánto paga cada una.
- [X] **09** · `ej09_imc.py` · *Básico* · Calcula el índice de masa corporal (peso / altura²) con un decimal. Reto cuando llegues a la semana 2: añade la categoría.
- [X] **10** · `ej10_tipos.py` · *Básico* · Crea una variable de cada tipo y muestra su `type()`. Después prueba `"12" + 3` y anota en un comentario el error y por qué ocurre.
- [X] **11** · `ej11_interes.py` · *Medio* · Dado capital, interés anual (%) y años, calcula el capital final con interés compuesto.
- [X] **12** · `ej12_iva.py` · *Medio* · Pide un precio sin IVA y muestra base, IVA (21 %) y total en tres líneas alineadas a la derecha.

## Bloque B · Cadenas

- [X] **13** · `ej13_longitud.py` · *Básico* · Pide una frase y muestra su longitud, en mayúsculas, en minúsculas, al revés, la primera y la última letra.
- [X] **14** · `ej14_iniciales.py` · *Básico* · Pide un nombre de tres palabras y muestra las iniciales en mayúscula.
- [X] **15** · `ej15_vocales.py` · *Básico* · Cuenta cuántas veces aparece cada vocal en una frase (usa `count` y `lower`).
- [X] **16** · `ej16_censura.py` · *Medio* · Pide una frase y una palabra. Sustituye la palabra por asteriscos de la misma longitud.
- [X] **17** · `ej17_centrado.py` · *Básico* · Muestra un título centrado en 40 columnas, entre dos líneas de `=` (usa `center`).
- [X] **18** · `ej18_email.py` · *Medio* · Dado `nombre.apellido@dominio.es`, extrae el usuario y el dominio con `split` o `find`.
- [X] **19** · `ej19_limpiar.py` · *Medio* · Limpia `"   hOLA   mUNDO   "` y devuelve `Hola Mundo` (strip, title, replace/split y join).
- [X] **20** · `ej20_slicing.py` · *Básico* · Con `"programacion"` muestra: las 4 primeras letras, las 3 últimas, de 2 en 2, invertida y sin la primera ni la última.
- [X] **21** · `ej21_palindromo.py` · *Medio* · Indica si una frase es palíndromo ignorando mayúsculas y espacios.
- [X] **22** · `ej22_ticket.py` · *Medio* · Con tres productos (nombre, cantidad, precio) muestra un ticket con columnas alineadas y total, usando f-strings con `:<15` y `:>8.2f`.

## Bloque C · Retos

- [X] **23** · `ej23_digitos.py` · *Reto* · Dado un entero de cuatro dígitos, calcula la suma de sus dígitos usando solo `//` y `%` (sin convertirlo a texto).
- [X] **24** · `ej24_binario.py` · *Medio* · Muestra un entero en binario, octal y hexadecimal con `bin`, `oct`, `hex` y con formato `:b`, `:o`, `:x`.
- [X] **25** · `ej25_cambio.py` · *Reto* · Dado un importe en céntimos, desglósalo en billetes y monedas de euro con el menor número posible (`//` y `%`).

**Total: 25 ejercicios.**
