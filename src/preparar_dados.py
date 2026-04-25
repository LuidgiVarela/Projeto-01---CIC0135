from pathlib import Path

import pandas as pd


COLUNAS_OBRIGATORIAS = ["id_carro", "nome", "tipo", "uso_principal", "faixa_preco"]
CARACTERISTICAS_PRODUTO = ["tipo", "uso_principal", "faixa_preco"]


def carregar_carros(caminho_csv: str | Path = "data/carros.csv") -> pd.DataFrame:
    """Carrega a base de carros a partir de um arquivo CSV."""
    return pd.read_csv(caminho_csv)


def criar_perfil_textual(df_carros: pd.DataFrame) -> pd.DataFrame:
    """Cria o perfil textual usando exatamente as 3 características dos carros."""
    df = df_carros.copy()
    # A faixa de preço substitui o consumo por representar melhor a preferência do usuário.
    df["perfil_textual"] = (
        df["tipo"].astype(str)
        + " "
        + df["uso_principal"].astype(str)
        + " "
        + df["faixa_preco"].astype(str)
    )
    return df


def validar_base_carros(df_carros: pd.DataFrame) -> None:
    """Valida as regras acadêmicas principais da base de produtos."""
    colunas_faltantes = [coluna for coluna in COLUNAS_OBRIGATORIAS if coluna not in df_carros.columns]

    if colunas_faltantes:
        raise ValueError(f"Colunas obrigatórias ausentes: {colunas_faltantes}")

    if len(df_carros) < 50:
        raise ValueError("A base precisa possuir pelo menos 50 carros.")

    if df_carros[CARACTERISTICAS_PRODUTO].isna().any().any():
        raise ValueError("As 3 características dos carros não podem ter valores vazios.")


def salvar_carros(df_carros: pd.DataFrame, caminho_csv: str | Path = "data/carros.csv") -> None:
    """Salva a base de carros em CSV."""
    Path(caminho_csv).parent.mkdir(parents=True, exist_ok=True)
    df_carros.to_csv(caminho_csv, index=False)
