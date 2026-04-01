import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def analisar_planta(caminho_imagem: str) -> dict:
    with open(caminho_imagem, "rb") as f:
        image_bytes = f.read()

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

    response = client.models.generate_content(
        model="gemini-1.5-flash-latest",
        contents=[
            types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg"),
            prompt
        ]
    )

    text = response.text.strip()
    if text.startswith("```"):
        text = text.split("```")[1]
        if text.startswith("json"):
            text = text[4:]

    return json.loads(text.strip())
