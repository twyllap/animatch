# AniMatch

**Descubra seu próximo anime favorito.**
**Site:** https://twyllap.github.io/animatch/

AniMatch é um recomendador de animes baseado em conteúdo, desenvolvido como projeto acadêmico. A aplicação utiliza técnicas de processamento de texto e álgebra linear para identificar obras semelhantes às preferências do usuário.

## Funcionalidades

- Pesquisa de animes por título e franquia.
- Seleção de múltiplas obras favoritas.
- Recomendações ordenadas por similaridade do cosseno.
- Agrupamento de temporadas e diversificação por franquia.
- Seleção individual de filmes e recomendações de filmes relacionados às franquias favoritas.
- Filtros por formato, gênero e período de lançamento nas recomendações principais.
- Indicadores de similaridade, expansão progressiva de resultados e interface responsiva.

## Tecnologias

Python, pandas, NumPy, SciPy, scikit-learn, HTML, CSS, JavaScript e JSON.

## Como funciona

### 1. Preparação dos dados

O arquivo `anime_dataset.csv` contém metadados provenientes do MyAnimeList. O script `build.py` remove registros adultos e identificadores duplicados, trata valores ausentes nas características textuais e prepara os títulos e metadados para o catálogo.

### 2. Vetorização TF-IDF

TF-IDF (Term Frequency–Inverse Document Frequency) representa características textuais como vetores numéricos, valorizando termos relevantes e reduzindo a influência de termos muito comuns no conjunto de documentos.

Cada anime é representado pela concatenação de quatro blocos de características:

| Característica | Peso aplicado ao vetor |
| --- | ---: |
| Gêneros | 1,0 |
| Tags | 0,7 |
| Estúdios | 0,3 |
| Sinopse | 0,8 |

Os pesos são multiplicadores dos blocos vetoriais, não porcentagens de contribuição. A sinopse utiliza unigramas e bigramas.

### 3. Similaridade do cosseno

A similaridade entre dois vetores não nulos é definida por:

$$\operatorname{sim}(u,v)=\frac{u\cdot v}{\|u\|_2\|v\|_2}$$

Como os vetores TF-IDF utilizados possuem componentes não negativas, as similaridades ficam entre 0 e 1. A interface apresenta esse valor em porcentagem; ele não representa uma probabilidade de o usuário gostar da obra.

A matriz de similaridade é calculada previamente pelo Python, excluindo a própria obra dos candidatos. Os vizinhos são armazenados em `data/anime.json`, permitindo que o navegador apresente recomendações sem recalcular a matriz.

### 4. Franquias e diversificação

O módulo `franchises.py` utiliza normalização de títulos e regras heurísticas para identificar franquias. A interface prioriza uma série de TV como representante, normalmente a mais antiga, reduzindo a repetição de temporadas.

Os filmes preservam sua identidade individual. A seleção de um filme pode recomendar a série da mesma franquia, caso ela ainda não esteja selecionada. Filmes das franquias favoritas são apresentados em uma seção opcional separada.

A similaridade exibida para uma série representa a franquia candidata, podendo corresponder a outra temporada mais semelhante à preferência do usuário.

### 5. Múltiplas preferências e filtros

Para cada preferência, o sistema seleciona a maior similaridade disponível por chave de recomendação (franquia para séries, obra individual para filmes). Os valores disponíveis são somados e divididos pela quantidade de preferências selecionadas; a ausência de um candidato nas listas pré-calculadas equivale a contribuição zero nessa agregação.

Os filtros refinam as recomendações principais antes da limitação de resultados. Filmes das franquias favoritas são independentes desses filtros. A seção principal apresenta até 12 resultados, exibidos progressivamente de quatro em quatro.

## Evolução do projeto

| Versão inicial | Versão aprimorada |
| --- | --- |
| Vizinhos individuais por similaridade | Diversificação por franquia |
| Busca de obras individuais | Busca agrupada de séries e individual de filmes |
| Recomendações gerais | Recomendações por formato e filmes relacionados |
| Sem filtros de gênero e período | Filtros combináveis |
| Interface básica | Interface responsiva com identidade visual própria |

## Estrutura

```text
animatch/
├── data/
│   └── anime.json
├── anime_dataset.csv
├── build.py
├── franchises.py
├── index.html
├── styles.css
├── requirements.txt
├── test_recommendations.py
└── README.md
```

## Executar localmente

Com Python instalado, abra um terminal na pasta do projeto:

```bash
pip install -r requirements.txt
python build.py anime_dataset.csv
python -m http.server 8000
```

Abra http://localhost:8000 no navegador. Se o JSON atualizado já estiver presente, não é necessário regenerá-lo a cada execução.

## Testes

Após gerar o JSON atualizado:

```bash
python -m unittest test_recommendations -v
```

Os testes verificam integridade dos registros, índices, ordenação e intervalo das similaridades, exclusão de autorrecomendações, diversidade de franquias, formatos e relacionamento entre filmes e séries. Os controles visuais e filtros devem ser validados adicionalmente no navegador.

## Limitações

- O agrupamento de franquias é heurístico e pode exigir ajustes para títulos alternativos e exceções.
- As recomendações dependem da qualidade e cobertura dos metadados.
- Os filtros operam sobre listas de candidatos pré-calculadas, não sobre todo o catálogo.
- O método é baseado em conteúdo, não em histórico coletivo de usuários.
- A similaridade não mede diretamente satisfação ou qualidade de recomendação.
- O cálculo da matriz completa tem custo de memória quadrático em relação ao número de obras.

## Publicação

A interface pode ser hospedada no GitHub Pages, utilizando a branch `main` e a pasta raiz, após a integração das alterações e a inclusão do JSON atualizado.

## Créditos

Projeto acadêmico desenvolvido em equipe. Metadados provenientes do MyAnimeList, conforme o dataset utilizado no projeto.
