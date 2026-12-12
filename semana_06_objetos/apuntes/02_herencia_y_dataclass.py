"""Semana 6 · Apuntes 2: herencia, composición y dataclass."""
from abc import ABC, abstractmethod
from dataclasses import dataclass, field, asdict


# ------------------------------------------------------------- herencia y polimorfismo
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    def hablar(self):
        return "..."

    def presentarse(self):
        return f"Soy {self.nombre} y hago: {self.hablar()}"


class Perro(Animal):
    def hablar(self):                  # sobrescribe el método
        return "Guau"


class Gato(Animal):
    def __init__(self, nombre, interior=True):
        super().__init__(nombre)       # reutiliza el constructor del padre
        self.interior = interior

    def hablar(self):
        return "Miau"


for animal in [Perro("Rex"), Gato("Misi"), Animal("Bicho")]:
    print(animal.presentarse())        # polimorfismo: cada uno responde a su manera

print(isinstance(Perro("a"), Animal), issubclass(Gato, Animal))


# ------------------------------------------------------------- clase abstracta
class Figura(ABC):
    @abstractmethod
    def area(self):
        ...

    def describir(self):
        return f"{type(self).__name__} de área {self.area():.2f}"


class Cuadrado(Figura):
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado ** 2


class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio

    def area(self):
        return 3.14159 * self.radio ** 2


for fig in (Cuadrado(3), Circulo(2)):
    print(fig.describir())

try:
    Figura()
except TypeError as e:
    print("No se puede instanciar:", e)


# ------------------------------------------------------------- composición
class Motor:
    def __init__(self, potencia):
        self.potencia = potencia

    def arrancar(self):
        return f"Motor de {self.potencia} CV en marcha"


class Coche:
    def __init__(self, marca, potencia):
        self.marca = marca
        self.motor = Motor(potencia)   # un coche TIENE un motor

    def arrancar(self):
        return f"{self.marca}: {self.motor.arrancar()}"


print(Coche("Seat", 110).arrancar())


# ------------------------------------------------------------- comparar y recorrer
class Libro:
    def __init__(self, titulo, paginas):
        self.titulo, self.paginas = titulo, paginas

    def __lt__(self, otro):            # permite sorted() y min()/max()
        return self.titulo < otro.titulo

    def __repr__(self):
        return f"Libro({self.titulo!r})"


print(sorted([Libro("Zeta", 1), Libro("Alfa", 2), Libro("Mu", 3)]))


class Estanteria:
    def __init__(self):
        self._libros = []

    def agregar(self, libro):
        self._libros.append(libro)

    def __len__(self):
        return len(self._libros)

    def __getitem__(self, i):
        return self._libros[i]

    def __iter__(self):
        return iter(self._libros)


e = Estanteria()
e.agregar(Libro("A", 10))
e.agregar(Libro("B", 20))
print(len(e), e[0], [l.titulo for l in e])


# ------------------------------------------------------------- dataclass
@dataclass
class Producto:
    nombre: str
    precio: float
    stock: int = 0
    etiquetas: list = field(default_factory=list)   # nunca [] directo

    @property
    def valor(self):
        return self.precio * self.stock


p1 = Producto("Teclado", 25.0, 4)
p2 = Producto("Teclado", 25.0, 4)
print(p1, p1 == p2, p1.valor)
print(asdict(p1))                      # a diccionario (útil para JSON)


@dataclass(frozen=True, order=True)
class Version:
    mayor: int
    menor: int


print(Version(1, 2) < Version(1, 10))
try:
    Version(1, 2).mayor = 5
except Exception as e:
    print("Inmutable:", type(e).__name__)
