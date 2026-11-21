"""Sinopsis para el nivel 8 (búsqueda semántica y RAG): una por película del catálogo, en castellano y en inglés.

    uv run python datos/generar_sinopsis.py

Salida: {es,en}/synopses.csv con movie_id y synopsis (dos frases). Se generan con plantillas por género: el
protagonista, el lugar, el conflicto y el giro cambian de una película a otra, y el texto concuerda con su género,
para que una búsqueda como «una nave perdida en el espacio» encuentre ciencia ficción sin compartir palabras.
"""
from __future__ import annotations

import random
from pathlib import Path

import pandas as pd

AQUI = Path(__file__).parent

QUIEN = {
    "es": ["una periodista", "un detective retirado", "una joven pianista", "un profesor de instituto",
           "una científica", "un taxista", "una abogada", "un cocinero", "una niña de diez años", "un exboxeador",
           "una astronauta", "un ladrón de guante blanco", "una médica rural", "un músico callejero"],
    "en": ["a journalist", "a retired detective", "a young pianist", "a high school teacher", "a scientist",
           "a cab driver", "a lawyer", "a chef", "a ten-year-old girl", "a former boxer", "an astronaut",
           "a gentleman thief", "a country doctor", "a street musician"],
}
DONDE = {
    "es": ["en un pueblo de la costa", "en una gran ciudad", "en una isla aislada", "en un tren nocturno",
           "en un hotel abandonado", "en las montañas", "en un barrio obrero", "en una estación polar"],
    "en": ["in a seaside town", "in a big city", "on a remote island", "on a night train", "in an abandoned hotel",
           "in the mountains", "in a working-class neighborhood", "at a polar research station"],
}
TRAMA = {
    "Drama": {
        "es": ["{q} {d} intenta reconstruir su vida tras una pérdida que nadie menciona.",
               "{q} {d} debe elegir entre su familia y el sueño de toda una vida.",
               "{q} {d} se reencuentra con el hermano al que no ve desde hace veinte años."],
        "en": ["{q} {d} tries to rebuild their life after a loss no one talks about.",
               "{q} {d} must choose between family and a lifelong dream.",
               "{q} {d} reunites with the brother they haven't seen in twenty years."]},
    "Comedia": {
        "es": ["{q} {d} se hace pasar por otra persona para salvar el negocio familiar.",
               "{q} {d} organiza la boda más desastrosa que se recuerda.",
               "{q} {d} hereda un perro con más seguidores en redes que nadie del pueblo."],
        "en": ["{q} {d} pretends to be someone else to save the family business.",
               "{q} {d} plans the most disastrous wedding in living memory.",
               "{q} {d} inherits a dog with more online followers than anyone in town."]},
    "Acción": {
        "es": ["{q} {d} tiene una noche para recuperar un maletín robado antes de que estalle una guerra.",
               "{q} {d} se enfrenta en solitario a la banda que secuestró a su hija.",
               "{q} {d} descubre una conspiración y empieza una persecución sin descanso."],
        "en": ["{q} {d} has one night to recover a stolen briefcase before a war breaks out.",
               "{q} {d} takes on the gang that kidnapped their daughter, alone.",
               "{q} {d} uncovers a conspiracy and starts a relentless chase."]},
    "Thriller": {
        "es": ["{q} {d} recibe cartas anónimas que describen crímenes antes de que ocurran.",
               "{q} {d} sospecha que su vecino esconde algo terrible.",
               "{q} {d} despierta sin memoria junto a una pista que la incrimina."],
        "en": ["{q} {d} receives anonymous letters describing crimes before they happen.",
               "{q} {d} suspects the neighbor is hiding something terrible.",
               "{q} {d} wakes up with no memory next to a clue that incriminates them."]},
    "Terror": {
        "es": ["{q} {d} oye cada noche pasos en el desván de una casa vacía.",
               "{q} {d} encuentra una vieja cinta de vídeo que no debería haber visto.",
               "{q} {d} descubre que los habitantes del lugar no proyectan sombra."],
        "en": ["{q} {d} hears footsteps every night in the attic of an empty house.",
               "{q} {d} finds an old videotape they should never have watched.",
               "{q} {d} discovers that the locals cast no shadow."]},
    "Romance": {
        "es": ["{q} {d} se enamora de la persona que le dio plantón hace diez años.",
               "{q} {d} intercambia cartas con un desconocido sin saber quién es.",
               "{q} {d} vive un verano que cambiará su forma de querer."],
        "en": ["{q} {d} falls for the person who stood them up ten years ago.",
               "{q} {d} exchanges letters with a stranger without knowing who they are.",
               "{q} {d} lives through a summer that will change the way they love."]},
    "Ciencia ficción": {
        "es": ["{q} queda a la deriva en una nave tras perder el contacto con la Tierra.",
               "{q} descubre que su ciudad es una simulación que empieza a fallar.",
               "{q} recibe una señal de un planeta que no figura en ningún mapa estelar."],
        "en": ["{q} is left adrift on a spaceship after losing contact with Earth.",
               "{q} discovers their city is a simulation that's starting to glitch.",
               "{q} receives a signal from a planet that isn't on any star chart."]},
    "Aventura": {
        "es": ["{q} {d} sigue un mapa antiguo en busca de un templo perdido.",
               "{q} {d} cruza un continente para devolver un objeto robado.",
               "{q} {d} se une a una expedición que nadie ha completado."],
        "en": ["{q} {d} follows an old map in search of a lost temple.",
               "{q} {d} crosses a continent to return a stolen artifact.",
               "{q} {d} joins an expedition no one has ever finished."]},
    "Animación": {
        "es": ["Un pequeño robot que limpia {d} sueña con ver las estrellas.",
               "Una familia de zorros {d} debe mudarse cuando llegan las máquinas.",
               "Un dragón miedoso {d} aprende a volar con ayuda de {q}."],
        "en": ["A little cleaning robot {d} dreams of seeing the stars.",
               "A family of foxes {d} must move when the machines arrive.",
               "A timid dragon {d} learns to fly with the help of {q}."]},
    "Documental": {
        "es": ["Un retrato de la vida cotidiana {d}, contado por sus vecinos.",
               "La historia de {q} que cambió la forma de trabajar {d}.",
               "Un viaje por el clima cambiante {d} y la gente que se adapta a él."],
        "en": ["A portrait of everyday life {d}, told by its residents.",
               "The story of {q} who changed the way people work {d}.",
               "A journey through the changing climate {d} and the people adapting to it."]},
}
GIRO = {
    "es": ["Nada es lo que parece.", "Pronto descubre que hay alguien más.", "El pasado vuelve cuando menos lo espera.",
           "Solo tiene una oportunidad.", "Lo que empieza como un juego se complica.",
           "Tendrá que confiar en quien menos debe."],
    "en": ["Nothing is what it seems.", "Soon they realize they're not alone.",
           "The past returns when they least expect it.", "There's only one chance.",
           "What starts as a game gets complicated.", "They'll have to trust the last person they should."],
}


def main():
    cat = pd.read_csv(AQUI / "es" / "movies.csv")  # el género en castellano sirve de clave
    for idioma in ("es", "en"):
        rnd = random.Random(2026)
        textos = []
        for g in cat["genre"]:
            q, d = rnd.choice(QUIEN[idioma]), rnd.choice(DONDE[idioma])
            t = rnd.choice(TRAMA[g][idioma]).format(q=q, d=d)
            textos.append(t[0].upper() + t[1:] + " " + rnd.choice(GIRO[idioma]))
        out = pd.DataFrame({"movie_id": cat["movie_id"], "synopsis": textos})
        out.to_csv(AQUI / idioma / "synopses.csv", index=False, encoding="utf-8")
        print(idioma, len(out))
        print(out.head(3).to_string())


if __name__ == "__main__":
    main()
