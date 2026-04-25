# Relatório do Projeto

## 1. Identificação

**Projeto:** Sistema de recomendação de carros por conteúdo  
**Disciplina:** Introdução à Inteligência Artificial  
**Tema escolhido:** loja de carros / catálogo de veículos  
**Integrantes:** Luidgi Varela Carneiro - 231011669

## 2. Objetivo

O objetivo deste projeto é desenvolver um sistema inteligente de recomendação por conteúdo para uma loja de carros. O sistema recebe o perfil desejado por um novo usuário e retorna os carros mais compatíveis com esse perfil.

A recomendação é feita a partir das características dos produtos, sem utilizar filtragem colaborativa. Para isso, o projeto usa TF-IDF para transformar os perfis dos carros em vetores numéricos e similaridade do cosseno para comparar esses vetores com o perfil informado pelo usuário.

## 3. Ramo de negócio

O ramo de negócio escolhido foi uma loja de carros, representada por um catálogo de veículos. Cada produto disponível no catálogo corresponde a um carro.

Esse tema foi escolhido porque permite definir características claras e objetivas para cada produto. Além disso, é um cenário fácil de entender em uma apresentação: um usuário informa o tipo de carro que deseja, o uso principal e a faixa de preço, e o sistema retorna recomendações compatíveis.

## 4. Base de produtos

A base de produtos está armazenada no arquivo:

```text
data/carros.csv
```

A base contém 50 carros cadastrados. Cada carro possui exatamente 3 características principais:

- `tipo`
- `uso_principal`
- `faixa_preco`

As demais colunas, como `id_carro`, `nome` e `perfil_textual`, são colunas auxiliares. Elas servem para identificação do produto e execução do modelo, mas não acrescentam novas características ao perfil do carro.

Os valores usados nas características são:

```text
tipo: hatch, sedan, suv, picape, esportivo
uso_principal: cidade, familia, trabalho, viagem, desempenho
faixa_preco: economico, intermediario, premium
```

A coluna `perfil_textual` é formada pela junção das 3 características do carro. Por exemplo:

```text
suv familia intermediario
```

Esse texto é usado como entrada para o modelo TF-IDF.

## 5. Padrão de avaliação

O padrão de avaliação definido para a matriz de utilidade utiliza notas inteiras de 1 a 5:

- 1: muito pouco interessado
- 2: pouco interessado
- 3: interesse médio
- 4: interessado
- 5: muito interessado

Esse padrão é simples, comum em sistemas de recomendação e fácil de interpretar.

## 6. Matriz de utilidade

A matriz de utilidade está armazenada no arquivo:

```text
data/matriz_utilidade.csv
```

Ela possui 500 linhas, representando 500 usuários de treinamento. Cada linha contém:

- `id_usuario`
- `id_carro`
- `nota`

A matriz foi gerada artificialmente de forma simples, mantendo notas entre 1 e 5 e distribuindo avaliações entre os 50 carros cadastrados.

Embora o sistema principal utilize recomendação por conteúdo, a matriz de utilidade foi incluída para cumprir a exigência de organização dos dados do projeto.

## 7. Modelo de recomendação

O modelo implementado é um sistema de recomendação baseado em conteúdo.

A ideia principal é comparar o perfil desejado pelo usuário com o perfil textual de cada carro. Como os perfis são textos curtos, foi usado o método TF-IDF para transformar esses textos em vetores numéricos.

O fluxo do modelo é:

1. Carregar a base `data/carros.csv`.
2. Garantir que cada carro possui as 3 características obrigatórias.
3. Criar ou atualizar a coluna `perfil_textual`.
4. Receber o perfil do usuário.
5. Filtrar os candidatos pelo tipo de carro escolhido pelo usuário.
6. Aplicar TF-IDF sobre os perfis textuais dos carros candidatos.
7. Transformar o perfil do usuário em vetor usando o mesmo TF-IDF.
8. Calcular a similaridade do cosseno entre o usuário e cada carro candidato.
9. Ordenar os carros pela maior quantidade de características iguais e, em caso de empate, pela maior similaridade.
10. Retornar os carros mais compatíveis.

O filtro por `tipo` foi usado porque essa característica representa uma escolha estrutural do usuário. Assim, se o usuário escolhe `hatch`, o sistema evita recomendar uma `picape` apenas porque ela possui outras palavras em comum com o perfil informado.

O arquivo principal do recomendador é:

```text
src/recomendador.py
```

## 8. TF-IDF

TF-IDF é uma técnica usada para transformar textos em números. No projeto, cada texto representa o perfil de um carro.

Por exemplo:

```text
hatch cidade economico
suv familia intermediario
esportivo desempenho premium
```

O TF-IDF identifica os termos presentes nos perfis e gera uma representação numérica para cada carro. Dessa forma, o sistema consegue comparar perfis textuais usando operações matemáticas.

## 9. Similaridade do cosseno

Depois que os textos são transformados em vetores, o sistema calcula a similaridade do cosseno entre o vetor do usuário e os vetores dos carros.

Quanto maior a similaridade, mais compatível o carro é com o perfil informado.

Na interface, esse valor aparece como compatibilidade. Ele não deve ser entendido como uma probabilidade exata de o usuário gostar do carro. Ele indica apenas a proximidade matemática entre os textos comparados pelo modelo.

Para deixar a recomendação mais fácil de interpretar, a interface também mostra quantas das 3 características escolhidas pelo usuário são iguais às características do carro recomendado.

Exemplo de perfil informado pelo usuário:

```text
suv familia intermediario
```

Nesse caso, carros com perfil igual ou parecido tendem a aparecer no topo da recomendação.

## 10. Interface do usuário

A interface foi construída com Streamlit e está no arquivo:

```text
app/app.py
```

Na interface, o usuário escolhe:

- nome;
- e-mail opcional;
- tipo de carro;
- uso principal;
- faixa de preço.

Depois de preencher o cadastro simples e o perfil, o usuário clica no botão para gerar recomendações. O sistema monta o perfil textual, executa o recomendador e exibe uma tabela com os carros mais compatíveis.

O cadastro não é salvo em banco de dados, pois o objetivo do projeto é demonstrar o funcionamento do sistema de recomendação para um novo usuário.

## 11. Notebook principal

O notebook principal está em:

```text
notebooks/projeto_recomendacao_carros.ipynb
```

Ele contém a explicação passo a passo do projeto, incluindo:

- carregamento da base de carros;
- verificação dos requisitos;
- carregamento da matriz de utilidade;
- explicação do TF-IDF;
- cálculo de similaridade;
- exemplos de recomendações;
- conclusão.

Esse notebook é o principal arquivo de apresentação acadêmica do projeto.

## 12. Como executar

Para instalar as dependências:

```bash
pip install -r requirements.txt
```

Para executar o recomendador pelo terminal:

```bash
python3 src/recomendador.py
```

Para abrir a interface:

```bash
streamlit run app/app.py
```

Para abrir o notebook:

```bash
jupyter notebook notebooks/projeto_recomendacao_carros.ipynb
```

## 13. Conclusão

O projeto atende ao enunciado ao implementar um sistema de recomendação por conteúdo para uma loja de carros. A base possui 50 produtos, cada um com exatamente 3 características. A matriz de utilidade possui 500 linhas com avaliações no padrão de 1 a 5.

O modelo usa TF-IDF para representar os perfis dos carros e similaridade do cosseno para comparar esses perfis com o perfil informado por um novo usuário. A interface permite que o usuário preencha suas preferências e receba recomendações de forma simples.

A solução foi mantida propositalmente simples e didática para facilitar a compreensão, a manutenção do código e a apresentação do projeto.

## 14. Referências

- Documentação do scikit-learn sobre `TfidfVectorizer`.
- Documentação do scikit-learn sobre `cosine_similarity`.
- Documentação do Streamlit para construção da interface.
