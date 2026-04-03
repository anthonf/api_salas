import base64
import json

import httpx

OLLAMA_URL = "http://localhost:11434/api/generate"


def analisar_planta(caminho_imagem: str) -> dict:
    with open(caminho_imagem, "rb") as f:
        image_b64 = base64.b64encode(f.read()).decode("utf-8")

    prompt = """
    Analise essa planta baixa de uma sala empresarial e extraia TODOS os itens visíveis.
    Retorne APENAS um JSON valido com a seguinte estrutura, sem texto adicional:
    {
        "itens": [
            {
                "nome": "nome do item",
                "tipo": "tipo (computador/cadeira/mesa/impressora/servidor/etc)",
                "quantidade": 1,
                "observacoes": "detalhes adicionais se houver"
            }
        ],
        "total_itens": 0,
        "observacoes_gerais": "qualquer outra informacao relevante da sala"
    }
    """

    response = httpx.post(
        OLLAMA_URL,
        json={
            "model": "llava",
            "prompt": prompt,
            "images": [image_b64],
            "stream": False,
        },
        timeout=120.0,
    )

    text = response.json()["response"].strip()
    if text.startswith("```"):
        text = text.split("```")[1]
        if text.startswith("json"):
            text = text[4:]
    return json.loads(text.strip())
