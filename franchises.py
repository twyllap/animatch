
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
    "naruto": [
        "naruto",
        "boruto",
        "road of naruto",
        "rock lee",
        "road to ninja"
    ],
    "one piece": ["one piece", "the one piece"],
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
    "magi": ["magi"],
    "the seven deadly sins": [
        "the seven deadly sins",
        "nanatsu no taizai",
        "mokushiroku no yonkishi"
    ],
    "dragon quest": ["dragon quest"],
    "black clover": ["black clover"],
    "haikyuu": ["haikyuu", "haikyu"],
    "blue lock": ["blue lock"],
    "code geass": ["code geass"],
    "re zero": ["re zero"],
    "no game no life": ["no game no life"],
    "bungou stray dogs": ["bungou stray dogs", "bungo stray dogs"],
    "spy x family": ["spy x family"],
    "chainsaw man": ["chainsaw man"],
    "jojo": ["jojo", "jojo s bizarre adventure"],
    "death note": ["death note"],
    "gintama": ["gintama"],
    "tokyo revengers": ["tokyo revengers"],
    "vinland saga": ["vinland saga"],
    "dr stone": ["dr stone"],
    "overlord": ["overlord"],
    "konosuba": ["konosuba", "kono subarashii sekai"],
    "fate": ["fate"],
    "inuyasha": ["inuyasha", "yashahime"],
    "digimon": ["digimon"],
    "sailor moon": ["sailor moon", "bishoujo senshi sailor moon"],
    "evangelion": ["neon genesis evangelion", "evangelion"],
    "tegami bachi": ["tegami bachi", "letter bee"],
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
