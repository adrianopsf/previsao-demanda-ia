from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib
import shap
from datetime import datetime

app = FastAPI(title="API de Previsão Simplificada", version="1.0")

# Carrega modelo e dados
model = joblib.load("src/model/modelo_xgb.pkl")
df = pd.read_csv("data/dataset_tratado.csv")
df_raw = pd.read_csv("data/dataset_vendas_sintetico.csv")  # para buscar média móvel

# Mapas para codificação
mapa_produto = {v: k for k, v in enumerate(df_raw["produto"].astype("category").cat.categories)}
mapa_categoria = {
    p["nome"]: p["categoria"] for p in [
        {"nome": "Shampoo X", "categoria": "Higiene"},
        {"nome": "Condicionador Y", "categoria": "Higiene"},
        {"nome": "Sabonete Z", "categoria": "Higiene"},
        {"nome": "Creme Facial", "categoria": "Cosmético"},
        {"nome": "Protetor Solar", "categoria": "Cosmético"}
    ]
}
mapa_categoria_cod = {v: k for k, v in enumerate(set(mapa_categoria.values()))}

class EntradaSimples(BaseModel):
    produto: str
    data: str  # formato ISO: "2024-05-20"
    preco_unitario: float
    campanha_ativa: int
    feriado: int

@app.post("/prever/")
def prever(dados: EntradaSimples):
    produto = dados.produto
    data = datetime.strptime(dados.data, "%Y-%m-%d")

    # Codificações
    produto_cod = mapa_produto[produto]
    categoria = mapa_categoria[produto]
    categoria_cod = mapa_categoria_cod[categoria]

    # Cálculo de features temporais
    dia_da_semana_num = data.weekday()
    mes = data.month
    semana_do_ano = data.isocalendar()[1]

    # Cálculo da média móvel com base nos 3 últimos dias do produto
    historico = df_raw[df_raw["produto"] == produto]
    historico = historico[historico["data"] < data.strftime("%Y-%m-%d")]
    historico = historico.sort_values("data").tail(3)
    media_movel_3dias = historico["vendas"].mean() if not historico.empty else 25.0  # fallback

    # Monta input final para o modelo
    entrada = pd.DataFrame([{
        "produto_cod": produto_cod,
        "categoria_cod": categoria_cod,
        "preco_unitario": dados.preco_unitario,
        "campanha_ativa": dados.campanha_ativa,
        "feriado": dados.feriado,
        "dia_da_semana_num": dia_da_semana_num,
        "mes": mes,
        "semana_do_ano": semana_do_ano,
        "media_movel_3dias": media_movel_3dias
    }])

    # SHAP
    explainer = shap.Explainer(model, df.drop(columns=["vendas"]))
    shap_values = explainer(entrada)

    explicacao = {
        feature: float(round(shap_value, 2))
        for feature, shap_value in zip(entrada.columns, shap_values.values[0])
    }

    previsao = float(round(model.predict(entrada)[0], 2))

    return {
        "previsao_vendas": previsao,
        "explicacao": explicacao
    }
