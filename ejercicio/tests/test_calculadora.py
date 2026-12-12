"""Ejercicios de las secciones 3, 5, 6 y 7.

Reemplaza cada `pytest.fail(...)` por el test real. El docstring de cada
función describe el comportamiento que debes verificar.
"""
import pytest
from calculadora import sumar, dividir


# --- Sección 3: tu primer test ---

def test_sumar_dos_positivos():
    """sumar(2, 3) devuelve 5. Escríbelo con el patrón AAA."""
    pytest.fail("TODO: escribir este test")


def test_sumar_negativos():
    """sumar(-1, -1) devuelve -2."""
    pytest.fail("TODO: escribir este test")


# --- Sección 5: el ciclo de trabajo (TDD) ---

def test_dividir_dos_numeros():
    """dividir(10, 2) devuelve 5. Escríbelo con el patrón AAA."""
    pytest.fail("TODO: escribir este test")


# --- Sección 6: pytest.raises ---

def test_dividir_por_cero_lanza_error():
    """dividir(10, 0) lanza ValueError con un mensaje que contiene "dividir por cero".

    Pista: pytest.raises(..., match=...).
    """
    pytest.fail("TODO: escribir este test")


# --- Sección 7: parametrize ---

# TODO: agrega @pytest.mark.parametrize con al menos 4 casos (a, b, esperado)
#       y recibe esos valores como parámetros de la función.
def test_sumar_varios_casos():
    """sumar(a, b) devuelve `esperado` para cada caso de la tabla.

    Incluye positivos, ceros, negativos y decimales.
    """
    pytest.fail("TODO: escribir este test")
