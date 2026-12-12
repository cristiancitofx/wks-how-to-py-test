import json


def clasificar_ticket(texto: str, llm) -> str:
    prompt = (
        "Clasifica este ticket como 'urgente' o 'normal'. "
        f"Responde en JSON con la clave 'categoria': {texto}"
    )
    respuesta = llm.invoke(prompt)
    datos = json.loads(respuesta)
    categoria = datos.get("categoria", "").lower()

    if categoria not in ("urgente", "normal"):
        return "revisar_manual"
    return categoria
