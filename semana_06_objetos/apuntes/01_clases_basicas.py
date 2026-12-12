"""Semana 6 · Apuntes 1: clases y objetos."""


# ------------------------------------------------------------- una clase sencilla
class Persona:
    especie = "Homo sapiens"           # atributo de CLASE: lo comparten todos

    def __init__(self, nombre, edad):  # constructor
        self.nombre = nombre           # atributos de INSTANCIA
        self.edad = edad

    def cumplir_anios(self):
        self.edad += 1

    def __str__(self):                 # lo que ve el usuario con print()
        return f"{self.nombre} ({self.edad} años)"

    def __repr__(self):                # lo que ve el programador
        return f"Persona(nombre={self.nombre!r}, edad={self.edad!r})"


ana = Persona("Ana", 30)
luis = Persona("Luis", 25)
ana.cumplir_anios()
print(ana)
print(repr(luis))
print(ana.especie, Persona.especie)
print(vars(ana))                       # atributos del objeto como diccionario


# ------------------------------------------------------------- encapsulación y propiedades
class CuentaBancaria:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self._saldo = saldo            # _ = uso interno

    @property
    def saldo(self):                   # se usa como atributo: cuenta.saldo
        return self._saldo

    def ingresar(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser positiva")
        self._saldo += cantidad

    def retirar(self, cantidad):
        if cantidad > self._saldo:
            raise ValueError("Saldo insuficiente")
        self._saldo -= cantidad


cuenta = CuentaBancaria("Ana", 100)
cuenta.ingresar(50)
cuenta.retirar(30)
print(cuenta.saldo)
try:
    cuenta.saldo = 1000                # no hay setter
except AttributeError as e:
    print("No se puede asignar:", e)


class Termometro:
    def __init__(self, celsius=0):
        self.celsius = celsius         # usa el setter

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, valor):
        if valor < -273.15:
            raise ValueError("Temperatura imposible")
        self._celsius = valor

    @property
    def fahrenheit(self):              # atributo calculado
        return self._celsius * 9 / 5 + 32


t = Termometro(25)
print(t.fahrenheit)
t.celsius = 0
print(t.fahrenheit)


# ------------------------------------------------------------- classmethod y staticmethod
class Fecha:
    def __init__(self, dia, mes, anio):
        self.dia, self.mes, self.anio = dia, mes, anio

    @classmethod
    def desde_texto(cls, texto):       # constructor alternativo
        dia, mes, anio = (int(p) for p in texto.split("/"))
        return cls(dia, mes, anio)

    @staticmethod
    def es_bisiesto(anio):             # no necesita ni self ni cls
        return anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0)

    def __str__(self):
        return f"{self.dia:02d}/{self.mes:02d}/{self.anio}"


f = Fecha.desde_texto("5/3/2026")
print(f, Fecha.es_bisiesto(2028))


# ------------------------------------------------------------- métodos especiales
class Vector:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __add__(self, otro):
        return Vector(self.x + otro.x, self.y + otro.y)

    def __mul__(self, k):
        return Vector(self.x * k, self.y * k)

    def __eq__(self, otro):
        return (self.x, self.y) == (otro.x, otro.y)

    def __abs__(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"


a, b = Vector(1, 2), Vector(3, 4)
print(a + b, a * 3, a == Vector(1, 2), abs(b))
