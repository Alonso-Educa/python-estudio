"""Semana 4 · Apuntes 2: excepciones."""


# ------------------------------------------------------------- try / except
def dividir(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("No se puede dividir entre cero")
        return None


print(dividir(10, 2), dividir(1, 0))

# Varias excepciones y acceso al mensaje
for dato in ["5", "abc", None]:
    try:
        print(10 / int(dato))
    except ValueError as e:
        print("Valor inválido:", e)
    except TypeError as e:
        print("Tipo inválido:", e)

# Capturar varias en un solo except
try:
    {"a": 1}["b"]
except (KeyError, IndexError) as e:
    print("No existe:", repr(e))

# ------------------------------------------------------------- else y finally
def leer_numero(texto):
    try:
        n = int(texto)
    except ValueError:
        print("  no es un entero")
    else:
        print("  conversión correcta")     # solo si no hubo error
        return n
    finally:
        print("  fin del intento")         # se ejecuta SIEMPRE


print(leer_numero("42"))
print(leer_numero("x"))

# ------------------------------------------------------------- raise
def validar_nota(nota):
    if not isinstance(nota, (int, float)):
        raise TypeError("La nota debe ser un número")
    if not 0 <= nota <= 10:
        raise ValueError(f"Nota fuera de rango: {nota}")
    return nota


for n in (7, 11, "a"):
    try:
        print("OK", validar_nota(n))
    except (TypeError, ValueError) as e:
        print("Error:", e)

# ------------------------------------------------------------- excepciones propias
class ErrorBanco(Exception):
    """Base de los errores del banco."""


class SaldoInsuficiente(ErrorBanco):
    def __init__(self, saldo, cantidad):
        super().__init__(f"Saldo {saldo} insuficiente para retirar {cantidad}")
        self.saldo = saldo
        self.cantidad = cantidad


def retirar(saldo, cantidad):
    if cantidad > saldo:
        raise SaldoInsuficiente(saldo, cantidad)
    return saldo - cantidad


try:
    retirar(50, 80)
except ErrorBanco as e:          # captura también las hijas
    print("Error del banco:", e)

# ------------------------------------------------------------- patrón de validación
def pedir_entero(simulado):
    """Versión que usa una lista en lugar de input() para poder ejecutarse sola."""
    respuestas = iter(simulado)
    while True:
        texto = next(respuestas)
        try:
            return int(texto)
        except ValueError:
            print(f"  '{texto}' no es un entero, inténtalo de nuevo")


print(pedir_entero(["hola", "3.5", "12"]))

# ------------------------------------------------------------- assert
def media(lista):
    return sum(lista) / len(lista)


assert media([2, 4]) == 3
assert media([5]) == 5
print("Todas las comprobaciones han pasado")
# assert media([1, 2]) == 2, "la media debería ser 1.5"   # prueba a quitar el #
