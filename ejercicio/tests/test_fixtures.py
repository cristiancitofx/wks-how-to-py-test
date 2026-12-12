"""Ejercicios de la sección 8: preparar el escenario con fixtures.

Aquí también debes escribir las fixtures, no solo los tests.
"""
import sqlite3

import pytest


# TODO: crea una fixture `cliente_ejemplo` que devuelva
#       {"nombre": "Ana", "saldo": 1000}.


def test_cliente_tiene_saldo():
    """El cliente de ejemplo tiene saldo mayor que 0.

    Pista: recibe la fixture `cliente_ejemplo` como parámetro.
    """
    pytest.fail("TODO: escribir este test")


# TODO: crea una fixture `conexion` que abra sqlite3.connect(":memory:"),
#       la entregue con `yield` y la cierre después (setup + teardown).


def test_conexion_responde():
    """La consulta "SELECT 1" sobre la conexión devuelve (1,).

    Pista: recibe la fixture `conexion` y usa .execute(...).fetchone().
    """
    pytest.fail("TODO: escribir este test")
