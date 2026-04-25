from pathlib import Path

import pandas as pd


def gerar_matriz_utilidade(
    quantidade_usuarios: int = 500,
    quantidade_carros: int = 50,
) -> pd.DataFrame:
    """Gera uma matriz de utilidade simples com 500 usuários e notas de 1 a 5."""
    registros = []

    for id_usuario in range(1, quantidade_usuarios + 1):
        # Distribui os usuários entre os 50 carros cadastrados.
        id_carro = ((id_usuario - 1) % quantidade_carros) + 1

        # Gera notas no padrão acadêmico de avaliação: 1 a 5.
        nota = (id_usuario % 5) + 1

        registros.append(
            {
                "id_usuario": id_usuario,
                "id_carro": id_carro,
                "nota": nota,
            }
        )

    return pd.DataFrame(registros)


def salvar_matriz_utilidade(
    df_matriz: pd.DataFrame,
    caminho_csv: str | Path = "data/matriz_utilidade.csv",
) -> None:
    """Salva a matriz de utilidade em CSV."""
    Path(caminho_csv).parent.mkdir(parents=True, exist_ok=True)
    df_matriz.to_csv(caminho_csv, index=False)


if __name__ == "__main__":
    matriz = gerar_matriz_utilidade()
    salvar_matriz_utilidade(matriz)
    print("Matriz de utilidade gerada em data/matriz_utilidade.csv")
