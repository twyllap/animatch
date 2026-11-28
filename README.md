# AniMatch – recomendador de animes (similaridade do cosseno)

1. `python build.py anime_dataset.csv` → gera `data/anime.json` (TF-IDF + `cosine_similarity` + top-12 vizinhos).
2. Publicar: suba a pasta no GitHub → Settings → Pages → branch `main` / root.
   Teste local: `python -m http.server` e abra http://localhost:8000.

Vetor de cada anime = [gêneros×1.0 | tags×0.7 | estúdio×0.3 | sinopse TF-IDF×0.8].
Com vários animes curtidos, soma-se (e tira-se a média) das similaridades dos vizinhos de cada um.
