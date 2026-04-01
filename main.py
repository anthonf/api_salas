from fastapi  import FastAPI, UploadFile, File, HTTPException
from services.ia import analisar_planta
from services.java_client import enviar_para_java
import shutil
import os

app = FastAPI()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/analisar")
async def analisar(file: UploadFile = File(...)):
    if not file.filename.endswith((".png", ".jpg", ".jpeg")):
        raise HTTPException(status_code=400, detail="Apenas imagens PNG ou JPG")

    caminho = f"{UPLOAD_DIR}/{file.filename}"

    with open(caminho, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    try:
        resultado = analisar_planta(caminho)
        resposta_java = await enviar_para_java(resultado)
        return {"analise": resultado, "java": resposta_java}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
def root():
    return {"status": "API rodando"}
