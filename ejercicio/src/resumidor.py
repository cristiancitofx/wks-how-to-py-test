def crear_cliente():
    """Devuelve el cliente del proveedor real (OpenAI, Anthropic, etc.)."""
    from mi_sdk import Cliente   # reemplazar por el SDK que uses
    return Cliente()


def resumir(texto: str) -> str:
    llm = crear_cliente()
    respuesta = llm.invoke(f"Resume en una frase: {texto}")
    return respuesta.strip()
