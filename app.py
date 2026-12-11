import pandas as pd
import streamlit as st

st.set_page_config(page_title="GDA Performance e Treinos", layout="centered")
st.markdown("""
    <style>
    /* Fundo principal da página */
    .stApp, [data-testid="stAppViewContainer"] {
        background-color: #007A18 !important;
    }

    /* Margem extra no fundo para compensar a barra oculta */
    .block-container {
        padding-bottom: 65px !important;
    }

    /* Títulos e textos gerais sobre o fundo verde em branco */
    [data-testid="stAppViewContainer"] h1,
    [data-testid="stAppViewContainer"] h2,
    [data-testid="stAppViewContainer"] h3,
    [data-testid="stAppViewContainer"] .stMarkdown p,
    [data-testid="stAppViewContainer"] [data-testid="stWidgetLabel"] p {
        color: #FFFFFF !important;
    }

    /* Separadores (Biblioteca de Exercícios / Plano Individual) em branco */
    [data-testid="stAppViewContainer"] [data-testid="stTabs"] button[role="tab"],
    [data-testid="stAppViewContainer"] [data-testid="stTabs"] button[role="tab"] * {
        color: #FFFFFF !important;
        font-weight: 600 !important;
    }
    [data-testid="stAppViewContainer"] [data-testid="stTabs"] [data-baseweb="tab-highlight"] {
        background-color: #FFFFFF !important;
    }
    [data-testid="stAppViewContainer"] [data-testid="stTabs"] [data-baseweb="tab-border"] {
        background-color: rgba(255, 255, 255, 0.35) !important;
    }

    /* Botões em branco com letra verde */
    [data-testid="stAppViewContainer"] .stButton > button,
    [data-testid="stAppViewContainer"] .stFormSubmitButton > button,
    [data-testid="stAppViewContainer"] a[data-testid="stBaseLinkButton-secondary"] {
        background-color: #FFFFFF !important;
        color: #007A18 !important;
        border: 2px solid #FFFFFF !important;
        border-radius: 10px !important;
        font-weight: 700 !important;
    }
    [data-testid="stAppViewContainer"] .stButton > button *,
    [data-testid="stAppViewContainer"] .stFormSubmitButton > button *,
    [data-testid="stAppViewContainer"] a[data-testid="stBaseLinkButton-secondary"] * {
        color: #007A18 !important;
    }

    /* Caixas de seleção ("Todas") e pesquisa em branco com letra verde */
    [data-testid="stAppViewContainer"] [data-baseweb="select"] > div,
    [data-testid="stAppViewContainer"] [data-baseweb="input"] > div {
        background-color: #FFFFFF !important;
        border-radius: 10px !important;
        border: none !important;
    }
    [data-testid="stAppViewContainer"] [data-baseweb="select"] *,
    [data-testid="stAppViewContainer"] [data-baseweb="input"] input {
        color: #007A18 !important;
        -webkit-text-fill-color: #007A18 !important;
    }

    /* Opções dentro do menu aberto (Força, Mobilidade, Prevenção...) */
    div[data-baseweb="popover"] ul,
    ul[role="listbox"] {
        background-color: #FFFFFF !important;
    }
    div[data-baseweb="popover"] li,
    div[data-baseweb="popover"] li *,
    ul[role="listbox"] li,
    ul[role="listbox"] li * {
        color: #007A18 !important;
        background-color: #FFFFFF !important;
    }
    ul[role="listbox"] li:hover,
    ul[role="listbox"] li[aria-selected="true"] {
        background-color: #E6F4EA !important;
    }

    /* Cartões dos exercícios (expanders) em branco com letra verde */
    [data-testid="stAppViewContainer"] [data-testid="stExpander"] {
        background-color: #FFFFFF !important;
        border-radius: 10px !important;
        border: none !important;
    }
    [data-testid="stAppViewContainer"] [data-testid="stExpander"] summary,
    [data-testid="stAppViewContainer"] [data-testid="stExpander"] summary *,
    [data-testid="stAppViewContainer"] [data-testid="stExpanderDetails"] * {
        color: #007A18 !important;
    }
    </style>
""", unsafe_allow_html=True)
SHEET_ID = "15-eME43HfU43bTaHRmsgWFfq2Rq-Hetd4RZs3Mwh3ME"

URL_EXERCICIOS = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:csv&sheet=Exercicios"
URL_PLANOS = f"https://docs.google.com/spreadsheets/d/{SHEET_ID}/gviz/tq?tqx=out:csv&sheet=Planos"

# Carrega as tabelas diretamente do Google Sheets
exercicios = pd.read_csv(URL_EXERCICIOS).dropna(subset=["exercicio"])
planos = pd.read_csv(URL_PLANOS).dropna(subset=["jogador"])

col_logo, col_titulo = st.columns([1, 5])
with col_logo:
    st.image("logo.png", width=65)
with col_titulo:
    st.title("GDA Performance e Treinos")

aba_biblioteca, aba_plano = st.tabs(["Biblioteca de Exercícios", "Plano Individual"])

# --- ABA 1: BIBLIOTECA DE EXERCÍCIOS ---
with aba_biblioteca:
    col1, col2 = st.columns(2)
    with col1:
        categorias = ["Todas"] + sorted(exercicios["categoria"].dropna().unique().tolist())
        cat_filtro = st.selectbox("Objetivo:", categorias)
    with col2:
        pesquisa = st.text_input("Pesquisar exercício:")

    df_filtrado = exercicios.copy()
    if cat_filtro != "Todas":
        df_filtrado = df_filtrado[df_filtrado["categoria"] == cat_filtro]
    if pesquisa:
        df_filtrado = df_filtrado[df_filtrado["exercicio"].str.contains(pesquisa, case=False, na=False)]

    for _, linha in df_filtrado.iterrows():
        with st.expander(f"{linha['exercicio']} ({linha['categoria']})"):
            st.caption(f"Material: {linha['material']}")
            if pd.notna(linha["notas"]):
                st.write(linha["notas"])
            if pd.notna(linha["video_url"]) and str(linha["video_url"]).startswith("http"):
                st.video(linha["video_url"])

# --- ABA 2: PLANO INDIVIDUAL ---
with aba_plano:
    if planos.empty:
        st.info("Ainda não existem planos individuais carregados.")
    else:
        jogadores = sorted(planos["jogador"].unique())
        jogador_selecionado = st.selectbox("Seleciona o teu nome:", jogadores)

        treino_jogador = planos[planos["jogador"] == jogador_selecionado]
        dados_completos = pd.merge(treino_jogador, exercicios, on="exercicio", how="left")

        for _, linha in dados_completos.iterrows():
            with st.container(border=True):
                st.subheader(linha["exercicio"])
                st.markdown(f"**Prescrição:** {linha['series_reps']} | **Descanso:** {linha['descanso']}")
                if pd.notna(linha["notas"]):
                    st.info(f"Foco técnico: {linha['notas']}")
                if pd.notna(linha["video_url"]) and str(linha["video_url"]).startswith("http"):
                    st.video(linha["video_url"])
                else:
                    st.caption("Vídeo de demonstração em breve.")
