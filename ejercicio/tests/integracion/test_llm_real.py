"""Ejercicio de la sección 9.6: test de integración con el LLM real.

Se salta automáticamente si no hay API_KEY (ver la fixture `llm_real`).
"""
import json

import pytest


@pytest.mark.integracion
def test_llm_real_responde_json_valido(llm_real):
    """El LLM real, al pedirle 'Responde solo con {"categoria": "normal"}',
    devuelve un JSON válido que contiene la clave "categoria".

    Valida la forma de la respuesta, no el texto exacto.
    """
    pytest.fail("TODO: escribir este test")
