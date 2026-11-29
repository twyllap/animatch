
import re
import unicodedata


def normalize_title(title):
    """Normaliza um título para facilitar comparações."""
    title = unicodedata.normalize("NFKD", str(title))
    title = title.encode("ascii", "ignore").decode("ascii")
    title = title.lower()
    title = re.sub(r"[^a-z0-9\s]", " ", title)
    return " ".join(title.split())


# Franquias com continuações ou títulos alternativos.
FRANCHISE_ALIASES = {
    "naruto": ["naruto", "boruto"],
    "one piece": ["one piece"],
    "my hero academia": ["my hero academia", "boku no hero academia"],
    "attack on titan": ["attack on titan", "shingeki no kyojin"],
    "demon slayer": ["demon slayer", "kimetsu no yaiba"],
    "dragon ball": ["dragon ball", "dragonball"],
    "hunter x hunter": ["hunter x hunter"],
    "jujutsu kaisen": ["jujutsu kaisen"],
    "fullmetal alchemist": ["fullmetal alchemist", "hagane no renkinjutsushi"],
    "sword art online": ["sword art online"],
    "tokyo ghoul": ["tokyo ghoul"],
    "pokemon": ["pokemon", "pocket monsters"],
    "bleach": ["bleach"],
    "fairy tail": ["fairy tail"],
    "mob psycho 100": ["mob psycho 100"],
    "one punch man": ["one punch man"],
    "steins gate": ["steins gate"],
}


def get_franchise(title, romaji=""):
    """Identifica a franquia por aliases e padrões de títulos."""
    titles = [normalize_title(title), normalize_title(romaji)]

    for franchise, aliases in FRANCHISE_ALIASES.items():
        for alias in aliases:
            for name in titles:
                if name == alias or name.startswith(alias + " "):
                    return franchise

    name = titles[0] or titles[1]

    # Remove sufixos de temporadas, filmes e especiais.
    name = re.sub(
        r"\s+(?:(?:\d+(?:st|nd|rd|th)\s+)?season"
        r"|part|movie|film|ova|ona|special|"
        r"final season)(?:\s.*)?$",
        "",
        name
    )

    # Remove numerações de continuações.
    name = re.sub(r"\s+(?:\d+|ii|iii|iv|v)$", "", name)

    return name.strip() or titles[0]
