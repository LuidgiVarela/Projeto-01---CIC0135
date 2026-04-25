# Projeto de Recomendação de Carros

Sistema acadêmico de recomendação por conteúdo para uma loja de carros.

## Objetivo

Recomendar carros para um novo usuário com base em três características informadas:

- `tipo`
- `uso_principal`
- `faixa_preco`

O modelo usa TF-IDF para transformar os perfis textuais dos carros e do usuário em vetores. Em seguida, usa similaridade por cosseno para encontrar os carros mais compatíveis.

## Estrutura

```text
data/
  carros.csv
  matriz_utilidade.csv
notebooks/
  projeto_recomendacao_carros.ipynb
src/
  preparar_dados.py
  gerar_matriz.py
  recomendador.py
  interface_utils.py
app/
  app.py
docs/
  relatorio.md
requirements.txt
README.md
```

## Dados

A base `data/carros.csv` possui 50 carros. Cada carro possui exatamente 3 características:

- `tipo`
- `uso_principal`
- `faixa_preco`

A matriz `data/matriz_utilidade.csv` possui 500 linhas com avaliações no padrão de notas de 1 a 5.

## Instalação

```bash
pip install -r requirements.txt
```

## Executar a interface

```bash
streamlit run app/app.py
```

A interface possui um cadastro simples para o novo usuário, com nome e e-mail opcional.
Depois disso, o usuário informa o perfil desejado e recebe as recomendações.
Na tabela final, a coluna de compatibilidade mostra a similaridade calculada pelo modelo,
e a coluna de características iguais mostra quantas das 3 escolhas bateram com cada carro.

## Executar o notebook

```bash
jupyter notebook notebooks/projeto_recomendacao_carros.ipynb
```
