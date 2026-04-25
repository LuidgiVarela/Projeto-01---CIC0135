from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


COLUNAS_OBRIGATORIAS = ["id_carro", "nome", "tipo", "uso_principal", "faixa_preco"]
CARACTERISTICAS_PRODUTO = ["tipo", "uso_principal", "faixa_preco"]


def carregar_dados(caminho_csv: str | Path = "data/carros.csv") -> pd.DataFrame:
    """Carrega o arquivo CSV com os carros cadastrados."""
    df_carros = pd.read_csv(caminho_csv)
    return df_carros


def preparar_base_carros(df_carros: pd.DataFrame) -> pd.DataFrame:
    """Valida a base e garante que exista a coluna perfil_textual."""
    df = df_carros.copy()

    # Conferimos se as colunas principais existem antes de usar o modelo.
    colunas_faltantes = [coluna for coluna in COLUNAS_OBRIGATORIAS if coluna not in df.columns]
    if colunas_faltantes:
        raise ValueError(f"Colunas obrigatórias ausentes: {colunas_faltantes}")

    # O trabalho exige pelo menos 50 produtos.
    if len(df) < 50:
        raise ValueError("A base precisa possuir pelo menos 50 carros.")

    # Cada produto deve ter exatamente estas 3 características preenchidas.
    if df[CARACTERISTICAS_PRODUTO].isna().any().any():
        raise ValueError("As características tipo, uso_principal e faixa_preco não podem estar vazias.")

    # O perfil_textual junta as 3 características em um único texto.
    # Esse texto é a entrada usada pelo TF-IDF.
    df["perfil_textual"] = (
        df["tipo"].astype(str)
        + " "
        + df["uso_principal"].astype(str)
        + " "
        + df["faixa_preco"].astype(str)
    )

    return df


def preparar_modelo_tfidf(df_carros: pd.DataFrame) -> tuple[TfidfVectorizer, object]:
    """Aplica TF-IDF nos perfis textuais dos carros."""
    # O TF-IDF transforma textos em números.
    # Palavras mais importantes no conjunto de perfis recebem maior peso.
    vetorizador = TfidfVectorizer()
    matriz_tfidf_carros = vetorizador.fit_transform(df_carros["perfil_textual"])

    return vetorizador, matriz_tfidf_carros


def criar_perfil_usuario(tipo: str, uso_principal: str, faixa_preco: str) -> str:
    """Monta o perfil textual do usuário usando as mesmas 3 características dos carros."""
    return f"{tipo} {uso_principal} {faixa_preco}"


def contar_caracteristicas_iguais(
    carro: pd.Series,
    tipo: str,
    uso_principal: str,
    faixa_preco: str,
) -> int:
    """Conta quantas caracteristicas do carro batem com o perfil do usuario."""
    total = 0

    if carro["tipo"] == tipo:
        total += 1
    if carro["uso_principal"] == uso_principal:
        total += 1
    if carro["faixa_preco"] == faixa_preco:
        total += 1

    return total


def recomendar_carros(
    tipo: str,
    uso_principal: str,
    faixa_preco: str,
    caminho_csv: str | Path = "data/carros.csv",
    quantidade: int = 5,
) -> pd.DataFrame:
    """Recomenda os carros mais parecidos com o perfil informado pelo usuário."""
    df_carros = carregar_dados(caminho_csv)
    df_carros = preparar_base_carros(df_carros)

    # O tipo do carro é tratado como filtro principal.
    # Isso evita recomendar uma picape quando o usuário escolheu hatch, por exemplo.
    df_candidatos = df_carros[df_carros["tipo"] == tipo].copy()

    # Caso o tipo informado não exista na base, o sistema usa todos os carros como fallback.
    if df_candidatos.empty:
        df_candidatos = df_carros.copy()

    vetorizador, matriz_tfidf_carros = preparar_modelo_tfidf(df_candidatos)

    # O usuário informa as mesmas 3 características usadas nos produtos.
    perfil_usuario = criar_perfil_usuario(tipo, uso_principal, faixa_preco)

    # O perfil do usuário é transformado em vetor usando o mesmo TF-IDF dos carros.
    vetor_usuario = vetorizador.transform([perfil_usuario])

    # A similaridade do cosseno mede o quanto dois vetores são parecidos.
    # Quanto maior o valor, mais compatível o carro é com o perfil do usuário.
    similaridades = cosine_similarity(vetor_usuario, matriz_tfidf_carros).flatten()

    resultado = df_candidatos.copy()
    resultado["similaridade"] = similaridades
    resultado["caracteristicas_iguais"] = resultado.apply(
        contar_caracteristicas_iguais,
        axis=1,
        tipo=tipo,
        uso_principal=uso_principal,
        faixa_preco=faixa_preco,
    )

    colunas_resultado = [
        "id_carro",
        "nome",
        "tipo",
        "uso_principal",
        "faixa_preco",
        "caracteristicas_iguais",
        "similaridade",
    ]

    # Ordenamos primeiro pela quantidade de caracteristicas iguais.
    # Em caso de empate, usamos a similaridade do cosseno.
    return (
        resultado.sort_values(
            by=["caracteristicas_iguais", "similaridade"],
            ascending=False,
        )
        .head(quantidade)
        .loc[:, colunas_resultado]
        .reset_index(drop=True)
    )


if __name__ == "__main__":
    # Exemplo simples de teste para apresentação do funcionamento do recomendador.
    recomendacoes = recomendar_carros(
        tipo="suv",
        uso_principal="familia",
        faixa_preco="intermediario",
        quantidade=5,
    )

    print(recomendacoes)
