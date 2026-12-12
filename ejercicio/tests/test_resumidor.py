"""Ejercicios de la sección 9.5: reemplazar un cliente que se crea internamente.

`resumidor.resumir()` llama a `crear_cliente()` por dentro. Reemplázala
para que devuelva un LLM falso.
"""
from unittest.mock import MagicMock, patch

import pytest
import resumidor


def test_resumir_limpia_espacios(monkeypatch, crear_llm):
    """Si el LLM responde "  Un resumen.  ", resumir() devuelve "Un resumen.".

    Pista: monkeypatch.setattr(resumidor, "crear_cliente", ...).
    """
    pytest.fail("TODO: escribir este test")


def test_resumir_con_patch():
    """Lo mismo, pero con unittest.mock: un MagicMock que responde "Resumen.".

    Verifica también que el LLM se llamó una sola vez (assert_called_once).
    Pista: with patch("resumidor.crear_cliente", return_value=...).
    """
    pytest.fail("TODO: escribir este test")
