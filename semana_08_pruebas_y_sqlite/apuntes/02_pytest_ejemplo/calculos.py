"""Módulo de ejemplo para practicar pruebas con pytest."""


def media(numeros):
    """Devuelve la media de una lista. Lanza ValueError si está vacía."""
    if not numeros:
        raise ValueError("La lista no puede estar vacía")
    return sum(numeros) / len(numeros)


def es_primo(n):
    """Indica si n es primo."""
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


def slugify(texto):
    """Convierte un texto en un identificador para URL (versión sencilla)."""
    return "-".join(texto.lower().split())


class Cuenta:
    def __init__(self, saldo=0):
        self.saldo = saldo

    def retirar(self, cantidad):
        if cantidad > self.saldo:
            raise ValueError("Saldo insuficiente")
        self.saldo -= cantidad
