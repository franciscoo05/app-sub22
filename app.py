import pandas as pd
import streamlit as st

st.set_page_config(page_title="GDA Performance e Treinos", layout="centered")
st.markdown("""
    <style>
    /* Fundo principal da página */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background-color: #007A18 !important;
    }

    /* Margem extra no fundo para compensar a barra oculta */
    .block-container {
        padding-bottom: 65px !important;
    }

    /* Título principal e etiquetas ("Objetivo:", "Pesquisar exercício:") em branco */
    h1,
    [data-testid="stWidgetLabel"],
    [data-testid="stWidgetLabel"] p,
    [data-testid="stWidgetLabel"] label {
        color: #FFFFFF !important;
    }

    /* Separadores (Biblioteca de Exercícios / Plano Individual) e linha ativa em branco */
    div[data-baseweb="tab-list"] button[data-baseweb="tab"],
    div[data-baseweb="tab-list"] button[data-baseweb="tab"] p,
    div[data-baseweb="tab-list"] button[data-baseweb="tab"] span,
    div[data-baseweb="tab-list"] button[data-baseweb="tab"] div {
        color: #FFFFFF !important;
        font-weight: 600 !important;
    }
    div[data-baseweb="tab-highlight"] {
        background-color: #FFFFFF !important;
    }
    div[data-baseweb="tab-border"] {
        background-color: rgba(255, 255, 255, 0.35) !important;
    }

    /* Caixas de seleção e pesquisa em branco com letra preta */
    div[data-baseweb="select"] > div,
    div[data-baseweb="input"] > div {
        background-color: #FFFFFF !important;
        border-radius: 10px !important;
        border: none !important;
    }
    div[data-baseweb="select"] span,
    div[data-baseweb="select"] div,
    div[data-baseweb="select"] svg,
    div[data-baseweb="input"] input {
        color: #111111 !important;
        -webkit-text-fill-color: #111111 !important;
    }

    /* Opções dentro do menu aberto em branco com letra preta */
    div[data-baseweb="popover"] ul,
    ul[role="listbox"] {
        background-color: #FFFFFF !important;
    }
    div[data-baseweb="popover"] li,
    div[data-baseweb="popover"] li *,
    ul[role="listbox"] li,
    ul[role="listbox"] li * {
        color: #111111 !important;
        background-color: #FFFFFF !important;
    }
    ul[role="listbox"] li:hover,
    ul[role="listbox"] li[aria-selected="true"] {
        background-color: #E5E7EB !important;
    }

    /* Cartões da Biblioteca de Exercícios em branco com letra preta */
    div[data-testid="stExpander"] {
        background-color: #FFFFFF !important;
        border-radius: 10px !important;
        border: none !important;
    }
    div[data-testid="stExpander"] summary,
    div[data-testid="stExpander"] summary p,
    div[data-testid="stExpander"] summary span,
    div[data-testid="stExpander"] summary svg,
    div[data-testid="stExpanderDetails"],
    div[data-testid="stExpanderDetails"] p,
    div[data-testid="stExpanderDetails"] span,
    div[data-testid="stExpanderDetails"] li,
    div[data-testid="stExpanderDetails"] strong,
    div[data-testid="stExpanderDetails"] small {
        color: #111111 !important;
    }

    /* Cartões do Plano Individual em branco com letra preta */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #FFFFFF !important;
        border-radius: 10px !important;
        border: none !important;
    }
    div[data-testid="stVerticalBlockBorderWrapper"] h2,
    div[data-testid="stVerticalBlockBorderWrapper"] h3,
    div[data-testid="stVerticalBlockBorderWrapper"] p,
    div[data-testid="stVerticalBlockBorderWrapper"] span,
    div[data-testid="stVerticalBlockBorderWrapper"] strong,
    div[data-testid="stVerticalBlockBorderWrapper"] small {
        color: #111111 !important;
    }

    /* Caixas de nota técnica / aviso */
    div[data-testid="stAlert"] {
        background-color: #F3F4F6 !important;
        border-radius: 8px !important;
    }
    div[data-testid="stAlert"] p {
        color: #111111 !important;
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
