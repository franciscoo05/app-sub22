import pandas as pd
import streamlit as st

st.set_page_config(page_title="GDA Performance e Treinos", layout="centered")
st.markdown("""
    <style>
  /* Fundo principal da página */
    html body [data-testid="stApp"],
    html body [data-testid="stAppViewContainer"],
    html body [data-testid="stHeader"] {
        background-color: #007A18 !important;
    }

    /* Margem extra no fundo para compensar a barra oculta */
    html body .block-container {
        padding-bottom: 65px !important;
    }

    /* Título principal e etiquetas ("Objetivo:", "Pesquisar exercício:", "Seleciona o teu nome:") em branco */
    html body h1,
    html body [data-testid="stWidgetLabel"],
    html body [data-testid="stWidgetLabel"] * {
        color: #FFFFFF !important;
        -webkit-text-fill-color: #FFFFFF !important;
    }

    /* Caixas de seleção ("Todas" / Nome) e pesquisa em branco com letra e seta pretas */
    html body [data-baseweb="select"] > div,
    html body [data-baseweb="input"] > div,
    html body [data-baseweb="base-input"] {
        background-color: #FFFFFF !important;
        border-radius: 10px !important;
        border: none !important;
    }
    html body [data-baseweb="select"],
    html body [data-baseweb="select"] *,
    html body [data-baseweb="input"] input,
    html body [data-baseweb="base-input"],
    html body [data-baseweb="base-input"] * {
        color: #111111 !important;
        -webkit-text-fill-color: #111111 !important;
        caret-color: #111111 !important;
    }
    html body [data-baseweb="select"] svg,
    html body [data-baseweb="select"] svg * {
        color: #111111 !important;
        fill: #111111 !important;
    }

    /* Menu suspenso aberto (Força, Mobilidade, Prevenção, Jogadores...) em branco com letra preta */
    html body div[data-baseweb="popover"],
    html body div[data-baseweb="popover"] > div,
    html body [data-testid="stSelectboxVirtualDropdown"],
    html body [role="listbox"] {
        background-color: #FFFFFF !important;
        border-radius: 10px !important;
    }
    html body div[data-baseweb="popover"] *,
    html body [data-testid="stSelectboxVirtualDropdown"] *,
    html body [role="listbox"] *,
    html body [role="option"],
    html body [role="option"] * {
        color: #111111 !important;
        -webkit-text-fill-color: #111111 !important;
    }
    html body [role="option"]:hover,
    html body [role="option"][aria-selected="true"] {
        background-color: #E5E7EB !important;
    }

    /* Cartões da Biblioteca de Exercícios em branco com letra preta */
    html body div[data-testid="stExpander"] {
        background-color: #FFFFFF !important;
        border-radius: 10px !important;
        border: none !important;
    }
    html body div[data-testid="stExpander"] summary,
    html body div[data-testid="stExpander"] summary *,
    html body div[data-testid="stExpanderDetails"],
    html body div[data-testid="stExpanderDetails"] * {
        color: #111111 !important;
        -webkit-text-fill-color: #111111 !important;
    }
    html body div[data-testid="stExpander"] svg,
    html body div[data-testid="stExpander"] svg * {
        fill: #111111 !important;
    }

/* Cartões do Plano Individual (quadrado inteiro) em branco sólido com letra preta */
    html body div[role="tabpanel"] div[data-testid="stLayoutWrapper"]:has(h3):not(:has([data-testid="stSelectbox"])) {
        background-color: #FFFFFF !important;
        border-radius: 12px !important;
        border: none !important;
        padding: 0 !important;
    }
    html body div[role="tabpanel"] div[data-testid="stVerticalBlock"]:has(h3):not(:has([data-testid="stSelectbox"])) {
        background-color: #FFFFFF !important;
        border-radius: 12px !important;
        border: none !important;
        padding: 18px !important;
    }
    html body div[role="tabpanel"] div[data-testid="stVerticalBlock"]:has(h3):not(:has([data-testid="stSelectbox"])) * {
        color: #111111 !important;
        -webkit-text-fill-color: #111111 !important;
    }

    /* Caixa do "Foco técnico" destacada dentro do cartão branco */
    html body div[data-testid="stAlert"] div[data-baseweb="notification"],
    html body [data-testid="stAlert"] > div,
    html body div[data-baseweb="notification"] {
        background-color: #F3F4F6 !important;
        border: 1px solid #E5E7EB !important;
        border-left: 4px solid #007A18 !important;
        border-radius: 8px !important;
    }
    html body div[data-testid="stAlert"] *,
    html body div[data-baseweb="notification"] * {
        color: #111111 !important;
        -webkit-text-fill-color: #111111 !important;
    }
    /* Limitar a altura dos vídeos verticais locais (.mp4) e centrá-los no cartão */
    html body [data-testid="stVideo"]:has(video) {
        height: auto !important;
        display: flex !important;
        justify-content: center !important;
    }
    html body [data-testid="stVideo"] video {
        max-height: 420px !important;
        width: auto !important;
        max-width: 100% !important;
        height: auto !important;
        border-radius: 8px !important;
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
    st.image("logo.png", width=120)
with col_titulo:
    st.title("GDA Performance e Treinos")

aba_biblioteca, aba_plano = st.tabs(["Biblioteca de Exercícios", "Planos de Treino"])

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
            video_link = str(linha["video_url"]).strip() if pd.notna(linha["video_url"]) else ""
            if video_link.startswith("videos/"):
                _, col_vid, _ = st.columns([1, 1.3, 1])
                with col_vid:
                    st.video(video_link)
            elif video_link.startswith("http"):
                st.video(video_link)

# --- ABA 2: PLANOS DE TREINO ---
with aba_plano:
    if planos.empty:
        st.info("Ainda não existem planos de treino carregados.")
    else:
        jogadores = sorted(planos["jogador"].unique())
        jogador_selecionado = st.selectbox(
            "Seleciona o plano:",
            jogadores,
            index=None,
            placeholder="Escolhe um plano..."
        )

        if jogador_selecionado is None:
            st.info("Nenhum plano selecionado.")
        else:
            treino_jogador = planos[planos["jogador"] == jogador_selecionado]
            dados_completos = pd.merge(treino_jogador, exercicios, on="exercicio", how="left")

            for _, linha in dados_completos.iterrows():
                with st.container(border=True):
                    st.subheader(linha["exercicio"])
                    st.markdown(f"**Prescrição:** {linha['series_reps']} | **Descanso:** {linha['descanso']}")
                    if pd.notna(linha["notas"]):
                        st.info(f"Foco técnico: {linha['notas']}")
                    video_link = str(linha["video_url"]).strip() if pd.notna(linha["video_url"]) else ""
                    if video_link.startswith("videos/"):
                        _, col_vid, _ = st.columns([1, 1.3, 1])
                        with col_vid:
                            st.video(video_link)
                    elif video_link.startswith("http"):
                        st.video(video_link)
                    else:
                        st.caption("Vídeo de demonstração em breve.")
