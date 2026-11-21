# Datos del curso / Course data

[← Python para IA / Python for AI](../README.md)

## Castellano

Todo es **sintético**: películas, directores, cifras, reseñas, sinopsis y carteles se inventaron para el curso con los
programas `generar_*.py`. Cualquier parecido con películas reales es casual. Las columnas se llaman en inglés en los dos
idiomas; los títulos, géneros y países van en el idioma de cada carpeta (`es/` o `en/`), con los mismos números.

| Archivo | Filas | Columnas | Se usa en |
|---|---|---|---|
| `movies.csv` | 5.000 | movie_id, title, year, genre, duration_min, rating, votes, budget_musd, revenue_musd, country, director, release_date | niveles 3 a 10 |
| `movies_dirty.csv` | 5.150 | las mismas, con duplicados, nulos, duraciones como texto, notas de 99, géneros mal escritos y fechas en otro formato | 3.5, 5.8 y 5.9 |
| `reviews.csv` | 30.000 | review_id, movie_id, user_id, stars, date (300 de películas que ya no están en el catálogo) | 3.3 a 3.6 |
| `review_texts.csv` | 6.000 | review_id, movie_id, stars, sentiment, text | niveles 7, 8 y 10 |
| `synopses.csv` | 5.000 | movie_id, synopsis | nivel 8 |
| `leo_likes.csv` | 1.000 | movie_id, liked | niveles 5 a 10 |

Presupuesto y recaudación están en millones de dólares en los dos idiomas.

`carteles/` tiene 1.200 carteles de 224 × 224 en cuatro géneros (`comedy`, `horror`, `romance`, `scifi`), repartidos en
`train/`, `val/` y `test/` (70/15/15 %). Se usan en el nivel 6; en Google Colab se clonan con el repositorio.

Para usar los CSV en tu proyecto, cópialos a su carpeta `data/`. Para regenerarlos: `uv run python datos/generar_catalogo.py`
(después `generar_resenas.py`, `generar_sinopsis.py` y `generar_carteles.py`; hacen falta numpy, pandas y pillow).

## English

Everything is **synthetic**: movies, directors, figures, reviews, synopses and posters were made up for the course with the
`generar_*.py` programs. Any resemblance to real movies is coincidental. Column names are in English in both languages; titles,
genres and countries follow each folder's language (`es/` or `en/`), with the same numbers.

| File | Rows | Columns | Used in |
|---|---|---|---|
| `movies.csv` | 5,000 | movie_id, title, year, genre, duration_min, rating, votes, budget_musd, revenue_musd, country, director, release_date | levels 3 to 10 |
| `movies_dirty.csv` | 5,150 | the same, with duplicates, nulls, durations as text, ratings of 99, misspelled genres and dates in another format | 3.5, 5.8 and 5.9 |
| `reviews.csv` | 30,000 | review_id, movie_id, user_id, stars, date (300 belong to movies no longer in the catalog) | 3.3 to 3.6 |
| `review_texts.csv` | 6,000 | review_id, movie_id, stars, sentiment, text | levels 7, 8 and 10 |
| `synopses.csv` | 5,000 | movie_id, synopsis | level 8 |
| `leo_likes.csv` | 1,000 | movie_id, liked | levels 5 to 10 |

Budget and revenue are in millions of dollars.

`carteles/` ("posters") holds 1,200 posters of 224 × 224 in four genres (`comedy`, `horror`, `romance`, `scifi`), split into
`train/`, `val/` and `test/` (70/15/15 %). They are used in level 6; in Google Colab they come with the cloned repository.

To use the CSV files in your project, copy them into its `data/` folder. To regenerate them:
`uv run python datos/generar_catalogo.py` (then `generar_resenas.py`, `generar_sinopsis.py` and `generar_carteles.py`; they need
numpy, pandas and pillow).

Licencia / License: [CC BY 4.0](LICENSE) (the generators are MIT, like the rest of the code).
