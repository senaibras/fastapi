
from fastapi import FastAPI
from pydantic import BaseModel, Field
import pandas as pd
import joblib
import json

app = FastAPI(
    title="API de Inferência - Falhas Industriais",
    description="API demonstrativa para predição de falhas usando modelo de IA.",
    version="1.0"
)

modelo = joblib.load("artefatos_modelo/modelo_mlp_falhas.joblib")
scaler = joblib.load("artefatos_modelo/scaler_falhas.joblib")

with open("artefatos_modelo/metadados_modelo.json", "r", encoding="utf-8") as f:
    metadados = json.load(f)

class EntradaSensores(BaseModel):
    temperatura_motor: float = Field(..., description="Temperatura do motor em graus Celsius")
    vibracao_motor: float = Field(..., description="Vibração do motor")
    corrente_motor: float = Field(..., description="Corrente elétrica do motor")
    pressao_sistema: float = Field(..., description="Pressão do sistema")
    tempo_ciclo: float = Field(..., description="Tempo de ciclo do processo")

@app.get("/")
def raiz():
    return {"mensagem": "API de inferência ativa"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/metadata")
def metadata():
    return metadados

@app.post("/predict")
def predict(entrada: EntradaSensores):
    dados = entrada.model_dump()
    df_entrada = pd.DataFrame([dados])
    df_entrada = df_entrada[metadados["features"]]
    entrada_scaled = scaler.transform(df_entrada.values)
    probabilidade = modelo.predict_proba(entrada_scaled)[0][1]
    classe = int(probabilidade >= metadados["limiar_falha"])
    rotulo = "falha" if classe == 1 else "normal"
    recomendacao = "Acionar equipe de manutenção." if classe == 1 else "Manter monitoramento normal."
    return {
        "classe_prevista": classe,
        "rotulo": rotulo,
        "probabilidade_falha": round(float(probabilidade), 4),
        "recomendacao": recomendacao,
        "entrada_recebida": dados
    }
