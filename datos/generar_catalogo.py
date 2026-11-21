"""Catálogo sintético de CineBot: 5.000 películas inventadas, en castellano y en inglés.

    uv run python datos/generar_catalogo.py

Genera, con la misma semilla y los mismos números en los dos idiomas:
- {es,en}/movies.csv        el catálogo limpio (5.000 filas)
- {es,en}/movies_dirty.csv  el mismo catálogo «sucio» para el 3.5: duplicados, nulos, duraciones como texto,
                            géneros mal escritos, fechas en otro formato y algún valor imposible
- {es,en}/reviews.csv       30.000 valoraciones de usuarios (1 a 5 estrellas), con alguna huérfana
- {es,en}/leo_likes.csv     1.000 películas vistas por Leo y si le gustaron (nivel 5, clasificación)
Las columnas se llaman en inglés en los dos idiomas; los valores de texto (títulos, géneros, países) van en el
idioma del vídeo. Cada tabla usa su propio generador aleatorio: añadir tablas nuevas no cambia las existentes.
Las relaciones entre columnas son verosímiles a propósito (presupuesto → recaudación, nota → votos, género →
nota y duración) para que el análisis del nivel 3 y los modelos del nivel 5 encuentren algo de verdad.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

AQUI = Path(__file__).parent
N = 5000
SEMILLA = 2026

# (es, en, probabilidad, nota media, duración media, presupuesto mediano en millones)
GENEROS = [
    ("Drama", "Drama", 0.22, 6.9, 115, 12),
    ("Comedia", "Comedy", 0.18, 6.1, 100, 15),
    ("Acción", "Action", 0.13, 6.0, 118, 60),
    ("Thriller", "Thriller", 0.11, 6.3, 110, 20),
    ("Terror", "Horror", 0.08, 5.6, 95, 8),
    ("Romance", "Romance", 0.07, 6.2, 108, 12),
    ("Ciencia ficción", "Sci-Fi", 0.06, 6.4, 120, 70),
    ("Aventura", "Adventure", 0.06, 6.4, 122, 75),
    ("Animación", "Animation", 0.05, 7.0, 92, 80),
    ("Documental", "Documentary", 0.04, 7.2, 95, 1.5),
]
# (es, en, probabilidad, factor de presupuesto)
PAISES = [
    ("Estados Unidos", "United States", 0.40, 2.2),
    ("Reino Unido", "United Kingdom", 0.09, 1.2),
    ("Francia", "France", 0.08, 0.8),
    ("España", "Spain", 0.08, 0.5),
    ("Japón", "Japan", 0.07, 0.8),
    ("India", "India", 0.06, 0.4),
    ("Corea del Sur", "South Korea", 0.05, 0.6),
    ("Alemania", "Germany", 0.05, 0.8),
    ("Italia", "Italy", 0.04, 0.6),
    ("México", "Mexico", 0.04, 0.4),
    ("Argentina", "Argentina", 0.04, 0.3),
]

# Palabras para los títulos: (género gramatical, castellano, inglés)
NOMBRES = [
    ("f", "sombra", "Shadow"), ("m", "faro", "Lighthouse"), ("f", "ciudad", "City"), ("m", "río", "River"),
    ("f", "noche", "Night"), ("m", "silencio", "Silence"), ("f", "tormenta", "Storm"), ("m", "jardín", "Garden"),
    ("f", "isla", "Island"), ("m", "viaje", "Journey"), ("f", "llave", "Key"), ("m", "invierno", "Winter"),
    ("f", "estrella", "Star"), ("m", "bosque", "Forest"), ("f", "frontera", "Border"), ("m", "secreto", "Secret"),
    ("f", "carta", "Letter"), ("m", "tren", "Train"), ("f", "memoria", "Memory"), ("m", "espejo", "Mirror"),
    ("f", "casa", "House"), ("m", "hielo", "Ice"), ("f", "luna", "Moon"), ("m", "desierto", "Desert"),
    ("f", "máscara", "Mask"), ("m", "reloj", "Clock"), ("f", "niebla", "Fog"), ("m", "puente", "Bridge"),
    ("f", "promesa", "Promise"), ("m", "fuego", "Fire"), ("f", "señal", "Signal"), ("m", "laberinto", "Maze"),
    ("f", "huella", "Trace"), ("m", "océano", "Ocean"), ("f", "puerta", "Door"), ("m", "verano", "Summer"),
    ("f", "torre", "Tower"), ("m", "camino", "Road"), ("f", "canción", "Song"), ("m", "planeta", "Planet"),
    ("f", "herencia", "Inheritance"), ("m", "sueño", "Dream"), ("f", "costa", "Coast"), ("m", "eco", "Echo"),
    ("f", "colina", "Hill"), ("m", "códice", "Codex"), ("f", "marea", "Tide"), ("m", "vuelo", "Flight"),
]
ADJETIVOS = [  # (masculino, femenino, inglés)
    ("rojo", "roja", "Red"), ("último", "última", "Last"), ("perdido", "perdida", "Lost"),
    ("oscuro", "oscura", "Dark"), ("eterno", "eterna", "Eternal"), ("silencioso", "silenciosa", "Silent"),
    ("dorado", "dorada", "Golden"), ("invisible", "invisible", "Invisible"), ("salvaje", "salvaje", "Wild"),
    ("frío", "fría", "Cold"), ("blanco", "blanca", "White"), ("prohibido", "prohibida", "Forbidden"),
    ("lejano", "lejana", "Distant"), ("roto", "rota", "Broken"), ("secreto", "secreta", "Secret"),
    ("primer", "primera", "First"), ("pequeño", "pequeña", "Little"), ("nuevo", "nueva", "New"),
]
LUGARES = [  # (castellano, inglés), tras «en» / «in»
    ("Marte", "Mars"), ("Lisboa", "Lisbon"), ("Tokio", "Tokyo"), ("Estambul", "Istanbul"), ("Berlín", "Berlin"),
    ("Venecia", "Venice"), ("El Cairo", "Cairo"), ("Islandia", "Iceland"), ("la niebla", "the Fog"),
    ("la ciudad", "the City"), ("el desierto", "the Desert"), ("invierno", "Winter"), ("la Luna", "the Moon"),
    ("Buenos Aires", "Buenos Aires"), ("Kioto", "Kyoto"), ("Praga", "Prague"),
]
PERSONAS = ["Nora", "Hugo", "Elena", "Bruno", "Iris", "Marco", "Vera", "Oscar", "Julia", "Teo", "Lola", "Simón",
            "Irene", "Dario", "Alma", "Nico", "Sara", "Pablo", "Greta", "Martín"]
NOMBRES_DIR = ["Ana María", "Carlos", "Laura", "Javier", "Sofía", "Daniel", "Lucía", "Andrés", "Marta", "Diego",
               "Akira", "Yuki", "Min-jun", "Ji-woo", "Priya", "Arjun", "Claire", "Pierre", "Emma", "James", "Olivia",
               "Lukas", "Hanna", "Giulia", "Marco", "Valeria", "Mateo", "Camila", "Tomás", "Inés", "Hiro", "Aisha",
               "Noah", "Maya", "Leon", "Clara", "Samuel", "Elsa", "Rafael", "Nadia"]
APELLIDOS_DIR = ["García", "Martínez", "Lefebvre", "Moreau", "Tanaka", "Sato", "Kim", "Park", "Sharma", "Gupta",
                 "Smith", "Walker", "Brooks", "Hayes", "Becker", "Schulz", "Rossi", "Bianchi", "Ortega", "Navarro",
                 "Herrera", "Castro", "Ibarra", "Romero", "Vidal", "Nakamura", "Lee", "Choi", "Reyes", "Ferrer",
                 "Morgan", "Quinn", "Fischer", "Conti", "Silva", "Duarte", "Okafor", "Novak", "Lindqvist", "Haddad"]


def _art(g: str, cap: bool = True) -> str:
    a = "el" if g == "m" else "la"
    return a.capitalize() if cap else a


def _de(g: str, n: str) -> str:
    return f"del {n}" if g == "m" else f"de la {n}"


def titulo(rng: np.random.Generator) -> tuple[str, str]:
    """Un título inventado, en castellano y en inglés."""
    g, n, ne = NOMBRES[rng.integers(len(NOMBRES))]
    g2, n2, ne2 = NOMBRES[rng.integers(len(NOMBRES))]
    am, af, ae = ADJETIVOS[rng.integers(len(ADJETIVOS))]
    adj = am if g == "m" else af
    lugar, lugar_e = LUGARES[rng.integers(len(LUGARES))]
    p = PERSONAS[rng.integers(len(PERSONAS))]
    t = rng.integers(8)
    if t == 0 and n != n2:
        es, en = f"{_art(g)} {n} {_de(g2, n2)}", f"The {ne} of the {ne2}"
    elif t == 1:
        if adj in ("primer", "primera", "último", "última", "nuevo", "nueva", "pequeño", "pequeña"):
            es = f"{_art(g)} {adj} {n}"
        else:
            es = f"{_art(g)} {n} {adj}"
        en = f"The {ae} {ne}"
    elif t == 2:
        es, en = f"{_art(g)} {n} en {lugar}", f"The {ne} in {lugar_e}"
    elif t == 3:
        es, en = f"{p} y {_art(g, False)} {n}", f"{p} and the {ne}"
    elif t == 4:
        es, en = f"Operación {n.capitalize()}", f"Operation {ne}"
    elif t == 5:
        es, en = f"Noches en {lugar}", f"Nights in {lugar_e}"
    elif t == 6 and n != n2:
        es, en = f"{_art(g)} {n} y {_art(g2, False)} {n2}", f"The {ne} and the {ne2}"
    else:
        es, en = f"{_art(g)} {n} de {p}", f"{p}'s {ne}"
    return es[0].upper() + es[1:], en


def catalogo() -> pd.DataFrame:
    rng = np.random.default_rng(SEMILLA)
    gi = rng.choice(len(GENEROS), size=N, p=[g[2] for g in GENEROS])
    pi = rng.choice(len(PAISES), size=N, p=[p[2] for p in PAISES])
    # Más películas cuanto más reciente el año (1960-2025)
    year = np.clip(2025 - np.floor(rng.exponential(17, N)).astype(int), 1960, 2025)
    # Directores: 600, con unos pocos muy prolíficos
    n_dir = 600
    nombres_dir = set()
    while len(nombres_dir) < n_dir:
        nombres_dir.add(f"{NOMBRES_DIR[rng.integers(len(NOMBRES_DIR))]} {APELLIDOS_DIR[rng.integers(len(APELLIDOS_DIR))]}")
    nombres_dir = sorted(nombres_dir)
    rng.shuffle(nombres_dir)
    peso_dir = 1 / np.arange(1, n_dir + 1) ** 0.8
    di = rng.choice(n_dir, size=N, p=peso_dir / peso_dir.sum())
    talento = rng.normal(0, 0.45, n_dir)

    nota_g = np.array([g[3] for g in GENEROS])[gi]
    dur_g = np.array([g[4] for g in GENEROS])[gi]
    pres_g = np.array([g[5] for g in GENEROS])[gi]
    pres_p = np.array([p[3] for p in PAISES])[pi]

    duration = np.clip(np.round(dur_g + rng.normal(0, 14, N) + 0.08 * (year - 1990)), 70, 205).astype(int)
    epicas = rng.choice(N, 12, replace=False)
    duration[epicas] = rng.integers(180, 215, 12)
    inflacion = 1.035 ** (year - 2025)
    budget = pres_g * pres_p * inflacion * np.exp(rng.normal(0, 0.75, N))
    budget = np.clip(budget, 0.1, 380).round(1)
    rating = (nota_g + talento[di] + 0.012 * (duration - 105) + 0.006 * (2025 - year)
              + rng.normal(0, 0.65, N))
    rating = np.clip(rating, 1.2, 9.6).round(1)
    log_votes = (7.0 +0.55 * np.log(budget + 0.5) + 0.55 * (rating - 6.2) - 0.012 * (2025 - year)
                 + rng.normal(0, 0.9, N))
    votes = np.clip(np.round(np.exp(log_votes)), 30, 2_600_000).astype(int)
    revenue = budget * np.exp(rng.normal(0.35 + 0.32 * (rating - 6.2), 0.85, N))
    revenue = np.where(np.array([g[0] for g in GENEROS])[gi] == "Documental", revenue * 0.5, revenue)
    revenue = np.clip(revenue, 0.01, None).round(2)
    dia = rng.integers(0, 365, N)
    release = pd.to_datetime(year.astype(str) + "-01-01") + pd.to_timedelta(dia, unit="D")
    release = release.where(release.year == year, pd.to_datetime(year.astype(str) + "-12-31"))

    rng_t = np.random.default_rng(SEMILLA + 1)
    vistos, es_t, en_t = set(), [], []
    while len(es_t) < N:
        es, en = titulo(rng_t)
        if es in vistos or en in vistos:
            continue
        vistos.update((es, en))
        es_t.append(es)
        en_t.append(en)
    # Secuelas: algunas películas taquilleras tienen su «2»
    df = pd.DataFrame({
        "movie_id": np.arange(1, N + 1),
        "title_es": es_t, "title_en": en_t,
        "year": year,
        "gi": gi, "pi": pi,
        "duration_min": duration,
        "rating": rating,
        "votes": votes,
        "budget_musd": budget,
        "revenue_musd": revenue,
        "director": [nombres_dir[i] for i in di],
        "release_date": release.strftime("%Y-%m-%d"),
    })
    exitos = df.sort_values("revenue_musd", ascending=False).head(60).sample(25, random_state=1).index
    for i in exitos:
        df.loc[i, "title_es"] += " 2"
        df.loc[i, "title_en"] += " 2"
    return df


def en_idioma(df: pd.DataFrame, idioma: str) -> pd.DataFrame:
    k = 0 if idioma == "es" else 1
    out = pd.DataFrame({
        "movie_id": df["movie_id"],
        "title": df[f"title_{idioma}"],
        "year": df["year"],
        "genre": [GENEROS[i][k] for i in df["gi"]],
        "duration_min": df["duration_min"],
        "rating": df["rating"],
        "votes": df["votes"],
        "budget_musd": df["budget_musd"],
        "revenue_musd": df["revenue_musd"],
        "country": [PAISES[i][k] for i in df["pi"]],
        "director": df["director"],
        "release_date": df["release_date"],
    })
    return out


def ensucia(limpio: pd.DataFrame) -> pd.DataFrame:
    rng = np.random.default_rng(SEMILLA + 2)
    d = limpio.copy()
    d["duration_min"] = d["duration_min"].astype(object)
    d["release_date"] = d["release_date"].astype(object)
    n = len(d)

    def filas(frac):
        return rng.choice(n, int(n * frac), replace=False)

    d.loc[filas(0.04), "rating"] = np.nan
    d.loc[filas(0.10), "budget_musd"] = np.nan
    d.loc[filas(0.08), "revenue_musd"] = np.nan
    d.loc[filas(0.02), "duration_min"] = np.nan
    for i in filas(0.03):
        if pd.notna(d.at[i, "duration_min"]):
            d.at[i, "duration_min"] = f"{int(d.at[i, 'duration_min'])} min"
    for i in rng.choice(n, 7, replace=False):
        d.at[i, "duration_min"] = 0
    for i in rng.choice(n, 5, replace=False):
        d.at[i, "rating"] = 99.0  # código de «sin dato» de un sistema antiguo
    for i in filas(0.05):
        d.at[i, "genre"] = d.at[i, "genre"].lower()
    for i in filas(0.03):
        d.at[i, "genre"] = d.at[i, "genre"] + " "
    for i in filas(0.10):
        a, m, dd = d.at[i, "release_date"].split("-")
        d.at[i, "release_date"] = f"{dd}/{m}/{a}"
    dup = d.iloc[rng.choice(n, 150, replace=False)]
    d = pd.concat([d, dup], ignore_index=True)
    d = d.iloc[rng.permutation(len(d))].reset_index(drop=True)
    return d


def resenas(df: pd.DataFrame) -> pd.DataFrame:
    rng = np.random.default_rng(SEMILLA + 3)
    n = 30_000
    p = df["votes"].to_numpy(dtype=float) ** 0.6
    mi = rng.choice(len(df), n, p=p / p.sum())
    usuarios = rng.integers(1, 2001, n)
    estrellas = np.clip(np.round(df["rating"].to_numpy()[mi] / 2 + rng.normal(0, 0.8, n)), 1, 5).astype(int)
    estreno = pd.to_datetime(df["release_date"].to_numpy()[mi])
    fin = pd.Timestamp("2025-12-31")
    ini = estreno.where(estreno > pd.Timestamp("2008-01-01"), pd.Timestamp("2008-01-01"))
    dias = ((fin - ini).days.to_numpy() * rng.random(n)).astype(int)
    fecha = ini + pd.to_timedelta(dias, unit="D")
    movie_id = df["movie_id"].to_numpy()[mi]
    huerfanas = rng.choice(n, 300, replace=False)  # películas retiradas del catálogo
    movie_id[huerfanas] = rng.integers(5001, 5041, 300)
    r = pd.DataFrame({
        "review_id": np.arange(1, n + 1),
        "movie_id": movie_id,
        "user_id": [f"u{u:04d}" for u in usuarios],
        "stars": estrellas,
        "date": fecha.strftime("%Y-%m-%d"),
    })
    return r.sort_values("date", kind="stable").reset_index(drop=True).assign(review_id=lambda x: np.arange(1, n + 1))


GUSTOS_LEO = {"Acción": 1.0, "Ciencia ficción": 1.2, "Aventura": 0.8, "Comedia": 0.5, "Animación": 0.3,
              "Thriller": 0.2, "Drama": -0.3, "Documental": -0.6, "Romance": -1.0, "Terror": -1.2}


def gustos(df: pd.DataFrame) -> pd.DataFrame:
    """1.000 películas que Leo ha visto y si le gustaron (1) o no (0), para clasificar en el nivel 5."""
    rng = np.random.default_rng(SEMILLA + 4)
    p = df["votes"].to_numpy(dtype=float) ** 0.5
    idx = np.sort(rng.choice(len(df), 1000, replace=False, p=p / p.sum()))
    d = df.iloc[idx]
    genero = np.array([GUSTOS_LEO[GENEROS[i][0]] for i in d["gi"]])
    logit = (0.9 * (d["rating"].to_numpy() - 6.6) + 1.6 * genero - 0.025 * (d["duration_min"].to_numpy() - 110)
             + 0.015 * (d["year"].to_numpy() - 2005) - 0.4 + rng.logistic(0, 0.6, len(d)))
    return pd.DataFrame({"movie_id": d["movie_id"].to_numpy(), "liked": (logit > 0).astype(int)})


def main():
    base = catalogo()
    res = resenas(base)
    leo = gustos(base)
    for idioma in ("es", "en"):
        carpeta = AQUI / idioma
        carpeta.mkdir(exist_ok=True)
        limpio = en_idioma(base, idioma)
        limpio.to_csv(carpeta / "movies.csv", index=False, encoding="utf-8")
        ensucia(limpio).to_csv(carpeta / "movies_dirty.csv", index=False, encoding="utf-8")
        res.to_csv(carpeta / "reviews.csv", index=False, encoding="utf-8")
        leo.to_csv(carpeta / "leo_likes.csv", index=False, encoding="utf-8")
        print(idioma, len(limpio), "películas,", len(res), "reseñas")


if __name__ == "__main__":
    main()
