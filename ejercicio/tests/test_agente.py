"""Ejercicios de la sección 9.4: un test por criterio de aceptación.

Usa la fixture `crear_llm` de conftest.py para crear un LLM falso con la
respuesta que necesites: llm = crear_llm('{"categoria": "normal"}').
"""
import pytest
from agente import clasificar_ticket


def test_clasifica_urgente_sin_importar_mayusculas(crear_llm):
    """CA1: si el LLM responde "URGENTE", el resultado es "urgente"."""
    pytest.fail("TODO: escribir este test")


def test_respuesta_inesperada_va_a_revision(crear_llm):
    """CA2: si el LLM responde una categoría desconocida, el resultado es "revisar_manual"."""
    pytest.fail("TODO: escribir este test")


def test_json_invalido_lanza_error(crear_llm):
    """CA3: si el LLM no responde JSON válido, se lanza ValueError."""
    pytest.fail("TODO: escribir este test")


def test_el_prompt_incluye_el_ticket(crear_llm):
    """CA4: el prompt enviado al LLM incluye el texto del ticket.

    Pista: LLMFalso guarda el último prompt en `ultimo_prompt`.
    """
    pytest.fail("TODO: escribir este test")


def test_llama_al_llm_una_sola_vez(crear_llm):
    """CA5: se llama al LLM una sola vez por ticket.

    Pista: LLMFalso cuenta las llamadas en `llamadas`.
    """
    pytest.fail("TODO: escribir este test")
