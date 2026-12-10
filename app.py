import pandas as pd
import streamlit as st

st.set_page_config(page_title="Sub-22 | Treino e Exercícios", layout="centered")

# Carrega as tabelas
exercicios = pd.read_csv("exercicios.csv")
planos = pd.read_csv("planos.csv")

st.title("Plano Físico Sub-22")

aba_biblioteca, aba_plano = st.tabs(["Biblioteca de Exercícios", "Plano Individual"])

# --- ABA 1: PLANO INDIVIDUAL ---
with aba_plano:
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
                st.caption("Cola um link do YouTube na tabela para o vídeo aparecer aqui.")

# --- ABA 2: BIBLIOTECA DE EXERCÍCIOS ---
with aba_biblioteca:
    col1, col2 = st.columns(2)
    with col1:
        categorias = ["Todas"] + sorted(exercicios["categoria"].unique().tolist())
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
