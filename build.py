"""Gera data/anime.json: metadados + top-K vizinhos por similaridade do cosseno.
Uso: python build.py anime_dataset.csv
"""
import sys, json, os
import numpy as np, pandas as pd
from scipy.sparse import hstack
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from franchises import get_franchise

K = 12
K_SERIES = 100
K_MOVIES = 100
df = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else "anime_dataset.csv")
df = df[~df.is_adult].drop_duplicates("mal_id").reset_index(drop=True)
for c in ["genres", "tags", "studios", "description"]:
    df[c] = df[c].fillna("")
df["title"] = df.title_english.fillna(df.title_romaji)

# Identifica a franquia de cada anime.
df["franchise"] = df.apply(
    lambda row: get_franchise(
        row["title"],
        row["title_romaji"]
    ),
    axis=1
)

def pipe(col, w, **kw):  # vetoriza listas separadas por "|" e aplica peso
    v = TfidfVectorizer(tokenizer=lambda s: [t.strip().lower() for t in s.split("|") if t.strip()],
                        token_pattern=None, lowercase=False, **kw)
    return v.fit_transform(df[col]) * w

desc = TfidfVectorizer(stop_words="english", max_features=20000, ngram_range=(1, 2),
                       min_df=2, sublinear_tf=True).fit_transform(df.description) * 0.8
X = hstack([pipe("genres", 1.0), pipe("tags", 0.7), pipe("studios", 0.3), desc]).tocsr()


# Calcula a similaridade do cosseno entre os animes.
S = cosine_similarity(X)
np.fill_diagonal(S, -1)

franchises = df["franchise"].tolist()

# Ordena os candidatos por similaridade.
ranked = np.argsort(-S, axis=1)

top = []

for i in range(len(df)):
    selected = []

    # Impede recomendações da própria franquia.
    seen = {franchises[i]}

    for j in ranked[i]:
        franchise = franchises[j]

        # Ignora franquias que já foram consideradas.
        if franchise in seen:
            continue

        selected.append(int(j))
        seen.add(franchise)

        if len(selected) == K:
            break

    top.append(selected)


# Listas específicas de recomendações por formato.
formats = df["format"].fillna("").tolist()

top_series = []
top_movies = []
top_franchise_movies = []

for i in range(len(df)):
    series = []
    movies = []
    franchise_movies = []

    # Permite recomendar a série principal para quem gostou de um filme.
    seen_series = set() if formats[i] == "Movie" else {franchises[i]}

    for j in ranked[i]:
        j = int(j)

        # Não recomenda a própria obra.
        if i == j:
            continue

        franchise = franchises[j]
        same_franchise = franchise == franchises[i]

        # Filmes mantêm sua individualidade.
        if formats[j] == "Movie":
            if same_franchise:
                franchise_movies.append(j)

            elif len(movies) < K_MOVIES:
                count = sum(
                    franchises[m] == franchise
                    for m in movies
                )

                if count < 2:
                    movies.append(j)

        # Séries são agrupadas por franquia.
        elif formats[j] == "TV":
            if franchise not in seen_series:
                if len(series) < K_SERIES:
                    series.append(j)
                    seen_series.add(franchise)

    top_series.append(series)
    top_movies.append(movies)
    top_franchise_movies.append(franchise_movies)

def clean(x): return None if pd.isna(x) else x
items = []
for i, r in df.iterrows():
    items.append({
        "id": int(r.mal_id), "t": r.title, "n": clean(r.title_native),
        "franchise": r.franchise,
        "img": r.cover_image, "url": r.site_url, "f": clean(r.format),
        "y": None if pd.isna(r.start_year) else int(r.start_year),
        "s": None if pd.isna(r.score) else float(r.score),
        "g": [g for g in r.genres.split("|") if g], "tg": [g for g in r.tags.split("|") if g][:6],
        "d": (r.description.split("[Written")[0].strip()[:260]),
        "r": [[int(j), round(float(S[i, j]), 3)] for j in top[i]],  # índice, similaridade
        "rs": [
            [int(j), round(float(S[i, j]), 3)]
            for j in top_series[i]
        ],

        "rm": [
            [int(j), round(float(S[i, j]), 3)]
            for j in top_movies[i]
        ],

        "rf": [
            [int(j), round(float(S[i, j]), 3)]
            for j in top_franchise_movies[i]
        ],
    })
os.makedirs("data", exist_ok=True)
json.dump(items, open("data/anime.json", "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
print(len(items), "animes ->", "data/anime.json")
