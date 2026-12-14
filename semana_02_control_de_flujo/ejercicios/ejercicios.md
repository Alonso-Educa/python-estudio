# Batería de ejercicios · Semana 02 · Control de flujo

**Cómo usarla**

- Crea un archivo por ejercicio en esta carpeta, con el nombre indicado (por ejemplo `ej01_hola.py`).
- Empieza todos con la plantilla de `plantillas/ejercicio.py` (función `main()` y bloque `if __name__ == "__main__":`).
- Niveles: **Básico** (aplicar lo visto), **Medio** (combinar varias ideas), **Reto** (requiere pensar el algoritmo).
- Marca la casilla cuando funcione **y** lo hayas probado con al menos tres entradas distintas, incluida una rara (vacío, cero, negativo...).
- No hace falta hacerlos todos de golpe: son una cantera. Si quieres más, rehaz los que fallaste días después.

**Consejo de la semana:** antes de ejecutar un bucle, escribe en papel qué valores tomará la variable en las tres primeras vueltas. Si no lo sabes, no lo ejecutes aún.

## Bloque A · Condicionales

- [X] **01** · `ej01_par_impar.py` · *Básico* · Pide un entero y di si es par o impar.
- [X] **02** · `ej02_mayor_de_tres.py` · *Básico* · Pide tres números y muestra el mayor sin usar `max`.
- [X] **03** · `ej03_calificacion.py` · *Básico* · Convierte una nota (0-10) en calificación: suspenso, aprobado, notable o sobresaliente. Rechaza notas fuera de rango.
- [X] **04** · `ej04_bisiesto.py` · *Básico* · Indica si un año es bisiesto (divisible por 4, salvo los divisibles por 100 que no lo sean por 400).
- [X] **05** · `ej05_triangulo.py` · *Medio* · Con tres lados indica si forman un triángulo (cada lado menor que la suma de los otros dos) y de qué tipo es: equilátero, isósceles o escaleno.
- [X] **06** · `ej06_calculadora.py` · *Medio* · Pide dos números y un operador (`+ - * /`) y calcula con `match`. Controla la división entre cero.
- [X] **07** · `ej07_imc_categoria.py` · *Básico* · Retoma el IMC de la semana 1 y añade la categoría: bajo peso, normal, sobrepeso u obesidad.
- [X] **08** · `ej08_descuento.py` · *Medio* · Una tienda aplica: menos de 50 € sin descuento, de 50 a 100 un 5 %, de 100 a 200 un 10 %, más de 200 un 15 %. Muestra el precio final.

## Bloque B · Bucles `for` y `while`

- [X] **09** · `ej09_tabla.py` · *Básico* · Muestra la tabla de multiplicar de un número, del 1 al 10, con el formato `7 x 3 = 21`.
- [X] **10** · `ej10_suma_factorial.py` · *Básico* · Para un entero `n`, calcula la suma de 1 a n y el factorial de n.
- [X] **11** · `ej11_pares.py` · *Básico* · Muestra los pares del 1 al 100 en una línea, separados por espacios (usa `range` con paso).
- [X] **12** · `ej12_cuenta_atras.py` · *Básico* · Cuenta atrás desde un número hasta 0 con `while`, y al final escribe «¡Despegue!».
- [X] **13** · `ej13_media.py` · *Básico* · Pide cuántos números se van a introducir, pídelos y muestra la media.
- [X] **14** · `ej14_potencias.py` · *Básico* · Muestra las potencias de 2 hasta superar 1000.
- [X] **15** · `ej15_vocales_bucle.py` · *Básico* · Cuenta las vocales de una frase recorriéndola con `for` (sin usar `count`).
- [X] **16** · `ej16_fizzbuzz.py` · *Básico* · Del 1 al 100: «Fizz» si es múltiplo de 3, «Buzz» si lo es de 5, «FizzBuzz» si lo es de ambos, y el número en otro caso.
- [X] **17** · `ej17_primos.py` · *Medio* · Muestra los números primos hasta 100.
- [X] **18** · `ej18_triangulo_asteriscos.py` · *Medio* · Dibuja un triángulo de asteriscos de altura `n`.
- [X] **19** · `ej19_piramide.py` · *Medio* · Dibuja una pirámide centrada de altura `n` (con espacios a la izquierda).
- [X] **20** · `ej20_fibonacci.py` · *Medio* · Muestra los `n` primeros términos de la sucesión de Fibonacci.

## Bloque C · Validación, menús y retos

- [X] **21** · `ej21_max_min_fin.py` · *Medio* · Pide números hasta que se escriba «fin». Muestra cuántos fueron, el mayor, el menor y la media.
- [X] **22** · `ej22_menu.py` · *Medio* · Haz un menú que se repita hasta elegir «Salir». Debe tener tres opciones que muestren mensajes distintos y avisar si la opción no es válida.
- [X] **23** · `ej23_edad_valida.py` · *Medio* · Pide una edad hasta que sea un entero entre 0 y 120 (usa `isdigit` o `try/except`).
- [X] **24** · `ej24_contrasena.py` · *Medio* · Pide una contraseña hasta que tenga al menos 8 caracteres, una mayúscula, una minúscula y un dígito. Indica qué le falta.
- [X] **25** · `ej25_collatz.py` · *Reto* · Dado un entero positivo, aplica: si es par divide entre 2; si es impar multiplica por 3 y suma 1. Cuenta cuántos pasos hacen falta para llegar a 1.
- [X] **26** · `ej26_cesar.py` · *Reto* · Cifra una frase con el cifrado César (desplazamiento 3) solo en letras minúsculas, usando `ord` y `chr`. Después, descífrala.
- [X] **27** · `ej27_mcd.py` · *Reto* · Calcula el máximo común divisor con el algoritmo de Euclides usando `while`.
- [X] **28** · `ej28_cajero.py` · *Reto* · Simula un cajero con saldo inicial. Menú: consultar, ingresar, retirar (sin pasar del saldo) y salir.

**Total: 28 ejercicios.**
