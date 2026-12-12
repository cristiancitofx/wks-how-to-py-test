"""Sección 9.6: test de integración con el LLM real (se salta sin API_KEY)."""
import json

import pytest


@pytest.mark.integracion
def test_llm_real_responde_json_valido(llm_real):
    respuesta = llm_real.invoke('Responde solo con {"categoria": "normal"}')
    datos = json.loads(respuesta)
    assert "categoria" in datos
