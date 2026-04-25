TIPOS_CARRO = ["hatch", "sedan", "suv", "picape", "esportivo"]
USOS_PRINCIPAIS = ["cidade", "familia", "trabalho", "viagem", "desempenho"]
FAIXAS_PRECO = ["economico", "intermediario", "premium"]


def formatar_percentual_similaridade(valor: float) -> str:
    """Formata a similaridade como percentual para exibição na interface."""
    return f"{valor * 100:.1f}%"


def formatar_rotulo(valor: str) -> str:
    """Transforma valores do CSV em rótulos mais claros para a interface."""
    rotulos = {
        "familia": "Família",
        "economico": "Econômico",
        "intermediario": "Intermediário",
        "suv": "SUV",
    }

    return rotulos.get(valor, valor.capitalize())
