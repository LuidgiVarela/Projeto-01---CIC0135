import sys
from pathlib import Path

import streamlit as st

RAIZ_PROJETO = Path(__file__).resolve().parents[1]
sys.path.append(str(RAIZ_PROJETO))

from src.interface_utils import (
    FAIXAS_PRECO,
    TIPOS_CARRO,
    USOS_PRINCIPAIS,
    formatar_percentual_similaridade,
    formatar_rotulo,
)
from src.recomendador import recomendar_carros


st.set_page_config(page_title="Recomendador de Carros", layout="centered")

st.title("Recomendador de Carros")
st.caption("Sistema de recomendação por conteúdo usando TF-IDF")

st.subheader("Cadastro do usuário")

# O cadastro é simples porque o objetivo do trabalho é demonstrar a recomendação.
# Não usamos banco de dados: os dados servem apenas para simular um novo usuário.
nome_usuario = st.text_input("Nome")
email_usuario = st.text_input("E-mail (opcional)")

st.subheader("Perfil do usuário")

coluna_tipo, coluna_uso, coluna_preco = st.columns(3)

with coluna_tipo:
    tipo = st.selectbox(
        "Tipo",
        TIPOS_CARRO,
        index=TIPOS_CARRO.index("suv"),
        format_func=formatar_rotulo,
    )

with coluna_uso:
    uso_principal = st.selectbox(
        "Uso principal",
        USOS_PRINCIPAIS,
        index=USOS_PRINCIPAIS.index("familia"),
        format_func=formatar_rotulo,
    )

with coluna_preco:
    faixa_preco = st.selectbox(
        "Faixa de preço",
        FAIXAS_PRECO,
        index=FAIXAS_PRECO.index("intermediario"),
        format_func=formatar_rotulo,
    )

quantidade = st.slider("Quantidade de recomendações", min_value=3, max_value=10, value=5)
perfil_textual = f"{tipo} {uso_principal} {faixa_preco}"

st.info(f"Perfil textual usado pelo modelo: `{perfil_textual}`")

if st.button("Gerar recomendações", type="primary"):
    if not nome_usuario.strip():
        st.warning("Informe o nome do usuário antes de gerar recomendações.")
    else:
        caminho_carros = RAIZ_PROJETO / "data" / "carros.csv"
        recomendacoes = recomendar_carros(
            tipo=tipo,
            uso_principal=uso_principal,
            faixa_preco=faixa_preco,
            caminho_csv=caminho_carros,
            quantidade=quantidade,
        )

        # A similaridade é convertida para percentual apenas para facilitar a leitura.
        # Mostra a quantidade de caracteristicas iguais de um jeito simples.
        recomendacoes["caracteristicas_iguais"] = recomendacoes["caracteristicas_iguais"].apply(lambda valor: f"{valor}/3")
        recomendacoes["similaridade"] = recomendacoes["similaridade"].apply(formatar_percentual_similaridade)

        # Renomeia as colunas somente na interface, mantendo os dados originais do projeto.
        recomendacoes = recomendacoes.rename(
            columns={
                "id_carro": "ID",
                "nome": "Carro",
                "tipo": "Tipo",
                "uso_principal": "Uso principal",
                "faixa_preco": "Faixa de preço",
                "caracteristicas_iguais": "Caracteristicas iguais",
                "similaridade": "Compatibilidade",
            }
        )

        st.subheader(f"Recomendações para {nome_usuario.strip()}")
        st.dataframe(recomendacoes, use_container_width=True, hide_index=True)
