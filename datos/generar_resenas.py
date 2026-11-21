"""Textos de reseñas para el nivel 7 (y el RAG del 8): 6.000 reseñas escritas, en castellano y en inglés.

    uv run python datos/generar_resenas.py

Salida: {es,en}/review_texts.csv con review_id, movie_id, stars, sentiment (positive / negative / neutral) y text.
Son las 6.000 primeras valoraciones de reviews.csv cuya película existe, y el texto concuerda con las estrellas:
4-5 estrellas → positive, 1-2 → negative, 3 → neutral. Un 4 % son irónicas: dicen cosas «positivas» con
estrellas bajas («Genial, dos horas de mi vida que no voy a recuperar»), para enseñar los límites del modelo.
Las frases se combinan a partir de plantillas por aspecto (guion, actores, música, efectos, ritmo, final...).
"""
from __future__ import annotations

import random
from pathlib import Path

import pandas as pd

AQUI = Path(__file__).parent

ASPECTOS = {
    "es": [("el guion", "o"), ("la interpretación", "a"), ("la banda sonora", "a"), ("el apartado visual", "o"),
           ("el ritmo", "o"), ("el final", "o"), ("la fotografía", "a"), ("el montaje", "o"), ("el reparto", "o"),
           ("la dirección", "a")],
    "en": [("the script", ""), ("the acting", ""), ("the soundtrack", ""), ("the visual design", ""),
           ("the pacing", ""), ("the ending", ""), ("the cinematography", ""), ("the editing", ""), ("the cast", ""),
           ("the direction", "")],
}
POS = {
    "es": ["{a} es una maravilla", "me encantó {a}", "{a} está a un nivel altísimo", "{a} me emocionó de verdad",
           "{a} es brillante", "qué bien funciona {a}", "{a} es lo mejor que he visto este año",
           "{a} te atrapa desde el principio"],
    "en": ["{a} is wonderful", "I loved {a}", "{a} is top-notch", "{a} really moved me", "{a} is brilliant",
           "{a} works so well", "{a} is the best I've seen this year", "{a} grabs you from the start"],
}
NEG = {
    "es": ["{a} es un desastre", "no me gustó nada {a}", "{a} se hace etern{o}", "{a} no tiene ni pies ni cabeza",
           "{a} es flojísim{o}", "{a} me dejó frí{o}", "{a} es lo peor de la película", "{a} es un horror"],
    "en": ["{a} is a mess", "I didn't like {a} at all", "{a} drags on forever", "{a} makes no sense",
           "{a} is incredibly weak", "{a} left me cold", "{a} is the worst part of the movie",
           "{a} is a total letdown"],
}
NEU = {
    "es": ["{a} cumple sin más", "{a} está bien, aunque no sorprende", "{a} es correct{o}", "{a} tiene altibajos",
           "{a} no está mal"],
    "en": ["{a} does the job", "{a} is fine, if unsurprising", "{a} is decent", "{a} has its ups and downs",
           "{a} isn't bad"],
}
CIERRE = {
    "positive": {"es": ["Muy recomendable.", "La volvería a ver mañana.", "Imprescindible.", "Un diez.",
                        "Salí del cine con una sonrisa."],
                 "en": ["Highly recommended.", "I'd watch it again tomorrow.", "A must-see.", "A perfect ten.",
                        "I left the theater smiling."]},
    "negative": {"es": ["No la recomiendo.", "Una pérdida de tiempo.", "Me salí a mitad.", "Muy decepcionante.",
                        "No volvería a verla."],
                 "en": ["Not recommended.", "A waste of time.", "I walked out halfway through.",
                        "Very disappointing.", "I wouldn't watch it again."]},
    "neutral": {"es": ["Para pasar la tarde.", "Ni fu ni fa.", "Entretenida sin más.", "Se deja ver."],
                "en": ["Fine for a lazy afternoon.", "Meh.", "Entertaining enough.", "Watchable."]},
}
IRONIA = {
    "es": ["Genial, dos horas de mi vida que no voy a recuperar.", "Perfecta para dormir la siesta, de verdad.",
           "Qué maravilla de final: lo vi venir desde el minuto cinco.",
           "Me encantó cuando por fin salieron los créditos.", "Una obra maestra del aburrimiento."],
    "en": ["Great, two hours of my life I'll never get back.", "Perfect for a nap, honestly.",
           "What a wonderful ending: I saw it coming from minute five.",
           "I loved the moment the credits finally rolled.", "A masterpiece of boredom."],
}


def frase(plantillas, idioma, rnd):
    a, o = rnd.choice(ASPECTOS[idioma])
    t = rnd.choice(plantillas[idioma]).format(a=a, o=o)
    return t[0].upper() + t[1:] + "."


def resena(sent: str, idioma: str, rnd: random.Random) -> str:
    if sent == "positive":
        partes = [frase(POS, idioma, rnd) for _ in range(rnd.randint(1, 2))]
        if rnd.random() < 0.3:
            partes.append(frase(NEU, idioma, rnd))
    elif sent == "negative":
        partes = [frase(NEG, idioma, rnd) for _ in range(rnd.randint(1, 2))]
        if rnd.random() < 0.3:
            partes.append(frase(POS, idioma, rnd))  # «lo único bueno...»: reseñas mezcladas
    else:
        partes = [frase(NEU, idioma, rnd), frase(rnd.choice([POS, NEG]), idioma, rnd)]
    rnd.shuffle(partes)
    partes.append(rnd.choice(CIERRE[sent][idioma]))
    return " ".join(partes)


def main():
    base = pd.read_csv(AQUI / "es" / "reviews.csv")
    base = base[base["movie_id"] <= 5000].head(6000).reset_index(drop=True)
    sent = base["stars"].map(lambda s: "positive" if s >= 4 else "negative" if s <= 2 else "neutral")
    for idioma in ("es", "en"):
        rnd = random.Random(2026)  # misma secuencia en los dos idiomas: mismas reseñas irónicas
        textos = []
        for s in sent:
            if s == "negative" and rnd.random() < 0.12:
                textos.append(rnd.choice(IRONIA[idioma]))
            else:
                textos.append(resena(s, idioma, rnd))
        out = base[["review_id", "movie_id", "stars"]].assign(sentiment=sent, text=textos)
        out.to_csv(AQUI / idioma / "review_texts.csv", index=False, encoding="utf-8")
        print(idioma, len(out), out["sentiment"].value_counts().to_dict())
        print(out.head(4).to_string())


if __name__ == "__main__":
    main()
