import os

import pytest


class LLMFalso:
    """Simula un LLM que devuelve siempre la respuesta indicada."""

    def __init__(self, respuesta: str):
        self.respuesta = respuesta
        self.ultimo_prompt = None
        self.llamadas = 0

    def invoke(self, prompt: str) -> str:
        self.ultimo_prompt = prompt
        self.llamadas += 1
        return self.respuesta


@pytest.fixture
def crear_llm():
    """Fábrica de LLM falsos: crear_llm('{"categoria": "normal"}')."""
    return LLMFalso


@pytest.fixture
def llm_real():
    if not os.getenv("API_KEY"):
        pytest.skip("Requiere API_KEY")
    from resumidor import crear_cliente
    return crear_cliente()
