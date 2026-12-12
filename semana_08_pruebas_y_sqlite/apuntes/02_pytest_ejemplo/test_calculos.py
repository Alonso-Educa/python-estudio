"""Pruebas de ejemplo con pytest.

Cómo ejecutarlas:
  - Terminal:  pytest -v
  - VS Code:   paleta de comandos → «Python: Configure Tests» → pytest,
               y después el panel Pruebas (icono del matraz).
"""
import pytest

from calculos import Cuenta, es_primo, media, slugify


# ------------------------------------------------------------- prueba simple
def test_media_basica():
    assert media([2, 4, 6]) == 4


def test_media_un_elemento():
    assert media([5]) == 5


# ------------------------------------------------------------- excepciones
def test_media_lista_vacia_lanza_error():
    with pytest.raises(ValueError, match="vacía"):
        media([])


# ------------------------------------------------------------- parametrizar
@pytest.mark.parametrize(
    "numero, esperado",
    [(0, False), (1, False), (2, True), (9, False), (17, True), (97, True)],
)
def test_es_primo(numero, esperado):
    assert es_primo(numero) is esperado


@pytest.mark.parametrize(
    "texto, esperado",
    [("Hola Mundo", "hola-mundo"), ("  Muchos   espacios ", "muchos-espacios")],
)
def test_slugify(texto, esperado):
    assert slugify(texto) == esperado


# ------------------------------------------------------------- fixtures
@pytest.fixture
def cuenta():
    """Cada prueba recibe una cuenta nueva con saldo 100."""
    return Cuenta(100)


def test_retirar_reduce_saldo(cuenta):
    cuenta.retirar(30)
    assert cuenta.saldo == 70


def test_retirar_de_mas_lanza_error(cuenta):
    with pytest.raises(ValueError):
        cuenta.retirar(500)
    assert cuenta.saldo == 100        # no debe cambiar si falla
