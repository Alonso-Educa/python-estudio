"""Semana 7 · Apuntes 2: closures, decoradores y gestores de contexto."""
import time
from contextlib import contextmanager, suppress
from functools import wraps


# ------------------------------------------------------------- closures
def crear_contador():
    cuenta = 0

    def contar():
        nonlocal cuenta       # modifica la variable de la función externa
        cuenta += 1
        return cuenta

    return contar


c = crear_contador()
print(c(), c(), c())


# ------------------------------------------------------------- decorador básico
def cronometrar(func):
    @wraps(func)              # conserva nombre y docstring de la original
    def envoltura(*args, **kwargs):
        inicio = time.perf_counter()
        resultado = func(*args, **kwargs)
        print(f"  {func.__name__} tardó {time.perf_counter() - inicio:.4f} s")
        return resultado
    return envoltura


@cronometrar                 # equivale a: sumar_lento = cronometrar(sumar_lento)
def sumar_lento(n):
    """Suma los primeros n números."""
    return sum(range(n))


print(sumar_lento(1_000_000))
print(sumar_lento.__name__, "-", sumar_lento.__doc__)


# ------------------------------------------------------------- decorador con argumentos
def repetir(veces):
    def decorador(func):
        @wraps(func)
        def envoltura(*args, **kwargs):
            resultado = None
            for _ in range(veces):
                resultado = func(*args, **kwargs)
            return resultado
        return envoltura
    return decorador


@repetir(3)
def saludar(nombre):
    print("  Hola,", nombre)


saludar("Ana")


# ------------------------------------------------------------- decorador reintentar
def reintentar(veces=3):
    def decorador(func):
        @wraps(func)
        def envoltura(*args, **kwargs):
            for intento in range(1, veces + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"  intento {intento} falló: {e}")
                    if intento == veces:
                        raise
        return envoltura
    return decorador


llamadas = {"n": 0}


@reintentar(3)
def inestable():
    llamadas["n"] += 1
    if llamadas["n"] < 3:
        raise ConnectionError("sin conexión")
    return "éxito"


print(inestable())


# ------------------------------------------------------------- orden de decoradores
def a(f):
    def w(*args):
        print("  entra a")
        return f(*args)
    return w


def b(f):
    def w(*args):
        print("  entra b")
        return f(*args)
    return w


@a
@b
def hacer():
    print("  hacer()")


hacer()            # imprime: entra a, entra b, hacer()


# ------------------------------------------------------------- gestor de contexto (clase)
class Temporizador:
    def __enter__(self):
        self.inicio = time.perf_counter()
        return self

    def __exit__(self, tipo, valor, traza):
        self.duracion = time.perf_counter() - self.inicio
        print(f"  bloque terminado en {self.duracion:.4f} s")
        return False       # False: no oculta las excepciones


with Temporizador() as t:
    sum(range(500_000))


# ------------------------------------------------------------- gestor de contexto (función)
@contextmanager
def seccion(titulo):
    print(f"-- inicio {titulo}")
    try:
        yield
    finally:
        print(f"-- fin {titulo}")


with seccion("prueba"):
    print("  trabajando")

try:
    with seccion("con error"):
        raise ValueError("algo falló")
except ValueError as e:
    print("capturado:", e)

with suppress(FileNotFoundError):         # ignora ese error concreto
    open("no_existe.txt").read()
print("sigue el programa")
