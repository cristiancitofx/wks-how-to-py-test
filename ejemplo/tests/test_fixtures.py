"""Sección 8: preparar el escenario con fixtures."""
import sqlite3

import pytest


@pytest.fixture
def cliente_ejemplo():
    return {"nombre": "Ana", "saldo": 1000}


def test_cliente_tiene_saldo(cliente_ejemplo):
    assert cliente_ejemplo["saldo"] > 0


@pytest.fixture
def conexion():
    con = sqlite3.connect(":memory:")   # setup
    yield con                           # aquí se ejecuta el test
    con.close()                         # teardown: limpieza


def test_conexion_responde(conexion):
    assert conexion.execute("SELECT 1").fetchone() == (1,)
