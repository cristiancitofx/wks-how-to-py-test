"""Sección 9.4: un test por criterio de aceptación (CA1–CA5)."""
import pytest
from agente import clasificar_ticket


def test_clasifica_urgente_sin_importar_mayusculas(crear_llm):  # CA1
    llm = crear_llm('{"categoria": "URGENTE"}')
    assert clasificar_ticket("El servidor se cayó", llm) == "urgente"


def test_respuesta_inesperada_va_a_revision(crear_llm):  # CA2
    llm = crear_llm('{"categoria": "quizás"}')
    assert clasificar_ticket("algo raro", llm) == "revisar_manual"


def test_json_invalido_lanza_error(crear_llm):  # CA3
    llm = crear_llm("esto no es JSON")
    # json.JSONDecodeError hereda de ValueError
    with pytest.raises(ValueError):
        clasificar_ticket("hola", llm)


def test_el_prompt_incluye_el_ticket(crear_llm):  # CA4
    llm = crear_llm('{"categoria": "normal"}')
    clasificar_ticket("Factura duplicada", llm)
    assert "Factura duplicada" in llm.ultimo_prompt


def test_llama_al_llm_una_sola_vez(crear_llm):  # CA5
    llm = crear_llm('{"categoria": "normal"}')
    clasificar_ticket("Consulta", llm)
    assert llm.llamadas == 1
