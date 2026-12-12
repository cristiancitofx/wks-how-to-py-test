"""Sección 9.5: reemplazar un cliente que se crea internamente."""
from unittest.mock import MagicMock, patch

import resumidor


def test_resumir_limpia_espacios(monkeypatch, crear_llm):
    llm = crear_llm("  Un resumen.  ")
    monkeypatch.setattr(resumidor, "crear_cliente", lambda: llm)

    assert resumidor.resumir("texto largo") == "Un resumen."


def test_resumir_con_patch():
    llm = MagicMock()
    llm.invoke.return_value = "Resumen."

    with patch("resumidor.crear_cliente", return_value=llm):
        assert resumidor.resumir("texto") == "Resumen."

    llm.invoke.assert_called_once()
