import streamlit as st
import requests
import datetime
import pandas as pd

st.set_page_config(page_title="Previsão de Vendas", layout="centered")
st.title("📦 Previsão de Vendas com IA")

# Entradas simplificadas
produto = st.selectbox("Produto", [
    "Shampoo X", "Condicionador Y", "Sabonete Z", "Creme Facial", "Protetor Solar"
])

data = st.date_input("Data da previsão", value=datetime.date.today())

preco_unitario = st.number_input("Preço Unitário (R$)", min_value=0.0, step=0.1)
campanha_ativa = st.selectbox("Campanha Ativa?", ["Não", "Sim"])
feriado = st.selectbox("É feriado?", ["Não", "Sim"])

if st.button("Prever"):
    with st.spinner("Calculando..."):
        payload = {
            "produto": produto,
            "data": data.isoformat(),
            "preco_unitario": preco_unitario,
            "campanha_ativa": 1 if campanha_ativa == "Sim" else 0,
            "feriado": 1 if feriado == "Sim" else 0
        }

        try:
            r = requests.post("http://127.0.0.1:8000/prever/", json=payload)
            res = r.json()

            st.success(f"🧮 Previsão de Vendas: **{res['previsao_vendas']} unidades**")

            st.subheader("🔍 Impacto de cada variável (SHAP)")
            df = pd.DataFrame.from_dict(res["explicacao"], orient="index", columns=["Impacto"])
            df = df.sort_values("Impacto", key=abs)
            st.bar_chart(df)

        except Exception as e:
            st.error("Erro ao obter a previsão.")
            st.exception(e)
