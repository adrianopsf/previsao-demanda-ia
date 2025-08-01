# 📦 Previsão de Demanda com IA + Explainability

Um projeto de Machine Learning com foco em previsão de vendas para produtos de varejo. Utiliza modelos de regressão com explicabilidade SHAP, API em FastAPI e dashboard interativo com Streamlit.

---

## 🚀 Funcionalidades

- Previsão da quantidade de vendas de produtos
- Interface simples para o usuário final
- Explicações SHAP em tempo real (transparência do modelo)
- API RESTful com FastAPI
- Dados simulados com lógica de negócio (preço, campanha, feriado, etc.)

---

## 🧠 Tecnologias utilizadas

| Camada            | Ferramentas                             |
|-------------------|------------------------------------------|
| Modelagem         | `XGBoost`, `scikit-learn`, `SHAP`        |
| API               | `FastAPI`, `Uvicorn`                     |
| Interface         | `Streamlit`, `requests`                  |
| Dados             | `Pandas`, `NumPy`                        |
| Deploy local      | `venv`, `joblib`                         |

---

## 🧪 Exemplo de uso

1. Usuário seleciona o **produto**, **data**, **preço**, e se há **campanha ativa** e **feriado**
2. O sistema calcula automaticamente:
   - Dia da semana, semana do ano, mês
   - Média móvel de vendas (base histórica)
   - Códigos do produto e categoria
3. O modelo prevê as vendas e retorna a explicação em formato gráfico.

---

## 📷 Screenshots

### 🎛️ Dashboard (Streamlit)
![Streamlit Preview](assets/streamlit_demo.png)

### ⚙️ API (FastAPI - Swagger)
![Swagger Docs](assets/swagger_demo.png)

---

## 🧱 Estrutura do Projeto

```
previsao-demanda/
├── data/                  # Dados CSV (sintético + tratado)
├── notebooks/             # Notebooks de EDA e testes
├── src/
│   ├── model/             # Treinamento e salvamento do modelo
│   ├── features/          # Funções auxiliares (opcional)
│   ├── explainability/    # Scripts SHAP (opcional)
│   ├── api/               # API FastAPI (main.py)
│   └── dashboard/         # App Streamlit (app.py)
├── requirements.txt       # Dependências do projeto
├── README.md              # Este arquivo
└── .gitignore
```

---

## ▶️ Como rodar localmente

### 1. Clone o repositório

```bash
git clone https://github.com/adrianopsf/previsao-demanda-ia.git
cd previsao-demanda-ia
```

### 2. Crie o ambiente virtual

```bash
python -m venv .venv
.venv\Scripts\activate       # Windows
source .venv/bin/activate      # Linux/Mac
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

### 4. Rode a API

```bash
uvicorn src.api.main:app --reload
```

Acesse: [http://localhost:8000/docs](http://localhost:8000/docs)

### 5. Em outro terminal, rode o Streamlit

```bash
streamlit run src/dashboard/app.py
```

---

## 📁 Dataset

Os dados sintéticos foram gerados com regras de negócio realistas:
- Produtos de higiene e cosméticos
- Influência de preço, feriados e campanhas promocionais
- Tendência capturada com média móvel de vendas

---

## 💡 Possíveis melhorias

- Armazenar previsões no banco de dados
- Histórico de previsões por produto
- Deploy em nuvem (Render, Hugging Face, etc.)
- Usar dados reais de vendas (via Kaggle, Mercado Livre etc.)

---

## 👨‍💻 Autor

**Adriano Pereira**  
[🔗 LinkedIn](https://www.linkedin.com/in/adrianopsf) • [📁 Portfólio](https://github.com/adrianopsf)

---

## ⭐ Se te ajudou...

⭐ Deixe uma estrela no repositório  
🍴 Sinta-se livre para contribuir
