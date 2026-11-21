# Python para IA: de Cero a Experto · Python for AI: Zero to Expert

Material del curso en vídeo del canal **Tiza y Código** · Course materials for the **Chalk & Code** video course.

[Castellano](#castellano) · [English](#english)

---

## Castellano

Un curso en vídeo, con Ana y Leo en la pizarra, que te lleva desde no haber programado nunca hasta construir y desplegar un
sistema de IA completo con Python. Son 11 niveles y 91 episodios, y un único proyecto, **CineBot**, que crece nivel a nivel:
empieza como un gestor de películas en la terminal y termina como un asistente con IA en la nube.

Este repositorio tiene el código de cada episodio, tal como sale en el vídeo y con sus salidas reales, los retos para casa
con su solución y los datos sintéticos del curso.

### Los 11 niveles

| Nivel | Nombre | Episodios | Proyecto CineBot |
|---|---|---|---|
| 0 | [Arranque](nivel-00-arranque/README.md) | 7 | Entorno listo y repositorio clonado |
| 1 | [Python desde cero](nivel-01-python-desde-cero/README.md) | 11 | Quiz de cine en la terminal |
| 2 | [Python intermedio](nivel-02-python-intermedio/README.md) | 11 | CineBot v0: gestor de colección |
| 3 | [Python para datos](nivel-03-python-para-datos/README.md) | 8 | Análisis del catálogo |
| 4 | [Matemáticas para IA](nivel-04-matematicas-para-ia/README.md) | 5 | Descenso de gradiente a mano |
| 5 | [Machine learning clásico](nivel-05-machine-learning-clasico/README.md) | 10 | Predictor de notas y recomendador |
| 6 | [Deep learning](nivel-06-deep-learning/README.md) | 9 | Clasificador de carteles por género |
| 7 | [NLP y Transformers](nivel-07-nlp-y-transformers/README.md) | 7 | Análisis de sentimiento de reseñas |
| 8 | [IA generativa y LLMs](nivel-08-ia-generativa-y-llms/README.md) | 10 | Asistente conversacional con RAG |
| 9 | [IA en producción](nivel-09-ia-en-produccion/README.md) | 7 | API y app desplegadas |
| 10 | [Experto: proyecto final](nivel-10-experto-proyecto-final/README.md) | 6 | CineBot completo en la nube |

### Instalar

El curso usa Python 3.15 y [uv](https://docs.astral.sh/uv/), que instala Python y los paquetes de cada proyecto
(episodios 0.2 y 0.4).

```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
# macOS y Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

uv --version
git clone https://github.com/tiza2codigo/python-para-ia
```

Desde el nivel 2, los programas se ejecutan dentro del proyecto `cinebot` que se crea en el 0.4:

```bash
uv init cinebot
cd cinebot
uv add numpy pandas          # lo que pida cada episodio (está en su README)
uv run python archivo.py
```

Los episodios con notebooks se abren en VS Code (`uv add ipykernel`) o en Google Colab; los del nivel 6 en adelante
están pensados para la GPU gratuita de Colab. Los del nivel 8 usan modelos locales con [Ollama](https://ollama.com).

### Estructura

```text
python-para-ia/
├── README.md                  este archivo
├── LICENSE                    licencia del código (MIT)
├── datos/                     datos sintéticos del curso (CC BY 4.0)
│   ├── es/  en/               movies.csv, movies_dirty.csv, reviews.csv, review_texts.csv, synopses.csv, leo_likes.csv
│   ├── carteles/              1.200 carteles sintéticos (train/val/test × 4 géneros)
│   └── generar_*.py           los programas que generan los datos
└── nivel-NN-nombre/
    ├── README.md              objetivo del nivel y lista de episodios
    ├── cinebot/es|en/         el proyecto CineBot al final del nivel (niveles 2 a 10)
    └── NN.MM-episodio/
        ├── README.md          qué aprenderás, archivos, cómo ejecutarlo y el reto
        ├── es/  en/           el código del vídeo en castellano y en inglés
        │   ├── terminal.md    las órdenes y las salidas reales que se ven en la terminal
        │   └── fragmentos.md  trozos que no son un programa completo (partes, versiones intermedias, errores a propósito)
        └── reto/              la solución del reto para casa (se ve al principio del episodio siguiente)
```

Si el código es idéntico en los dos idiomas, está una sola vez, sin las carpetas `es/` y `en/`. Los nombres de variables y
funciones van en inglés en las dos versiones; los comentarios y los textos que imprime el programa, en el idioma del vídeo.

### CineBot terminado

El proyecto final completo está en su propio repositorio, [tiza2codigo/cinebot](https://github.com/tiza2codigo/cinebot), y la
demo funciona en [cinebot-curso.streamlit.app](https://cinebot-curso.streamlit.app).

### Aviso

```text
— Aviso —
• Herramientas gratuitas: todo lo que usamos en el curso (Python, VS Code, uv, Google Colab, Ollama, GitHub, Streamlit Community Cloud, etc.) era gratuito, o tenía un plan gratuito, en la fecha de grabación. Las condiciones, los límites y los precios los fija cada servicio y pueden cambiar. Compruébalos tú antes de registrarte o de dar una tarjeta. Si la das, configura una alerta o un límite de gasto.
• Gastos: evitar cargos que no quieras es responsabilidad tuya. No respondemos de los gastos que te cobre ningún servicio de terceros.
• Sin afiliación: no recibimos ninguna contraprestación, de ningún tipo, de los servicios, empresas, herramientas o modelos que aparecen, ni estamos afiliados a ellos. Los mostramos solo para facilitar el aprendizaje. Las marcas pertenecen a sus dueños.
• Seguridad: tus claves, tokens y contraseñas son solo tuyos. No los compartas, no los pegues en vídeos ni en comentarios y no los subas a repositorios públicos.
• Uso responsable: el contenido es educativo. El código se ofrece tal cual, sin garantías. Úsalo con criterio y bajo tu responsabilidad, y respeta las licencias y condiciones de uso de cada herramienta, modelo o conjunto de datos.
• Datos y voces: el catálogo de películas, las reseñas y los carteles del curso son sintéticos, inventados para aprender. Las voces de Ana y Leo están generadas con IA.

Voz femenina: modelo Piper es_ES-sharvard-medium, entrenado con el corpus Sharvard (University of Edinburgh DataShare, https://datashare.ed.ac.uk/handle/10283/574), licencia CC BY 3.0.
```

### Licencias

- **Código** (archivos `.py`, notebooks y configuración): [MIT](LICENSE), © 2026 Tiza y Código.
- **Datos sintéticos** (`datos/`) y **textos** (los README y los enunciados): [CC BY 4.0](datos/LICENSE), © 2026 Tiza y Código.
- **Voz femenina en castellano** de los vídeos: modelo Piper es_ES-sharvard-medium, entrenado con el corpus Sharvard
  (University of Edinburgh DataShare, https://datashare.ed.ac.uk/handle/10283/574), licencia CC BY 3.0.

---

## English

A video course, with Ana and Leo at the whiteboard, that takes you from never having programmed to building and deploying a
complete AI system with Python. It has 11 levels and 91 episodes, and a single project, **CineBot**, that grows level by level:
it starts as a movie manager in the terminal and ends as an AI assistant in the cloud.

This repository has the code of every episode, exactly as shown in the video and with its real output, the homework
challenges with their solutions, and the course's synthetic data.

### The 11 levels

| Level | Name | Episodes | CineBot project |
|---|---|---|---|
| 0 | [Getting Started](nivel-00-arranque/README.md) | 7 | Environment ready and course repo cloned |
| 1 | [Python from Scratch](nivel-01-python-desde-cero/README.md) | 11 | Movie quiz in the terminal |
| 2 | [Intermediate Python](nivel-02-python-intermedio/README.md) | 11 | CineBot v0: collection manager |
| 3 | [Python for Data](nivel-03-python-para-datos/README.md) | 8 | Catalog analysis |
| 4 | [Math for AI](nivel-04-matematicas-para-ia/README.md) | 5 | Gradient descent by hand |
| 5 | [Classical Machine Learning](nivel-05-machine-learning-clasico/README.md) | 10 | Rating predictor and recommender |
| 6 | [Deep Learning](nivel-06-deep-learning/README.md) | 9 | Poster genre classifier |
| 7 | [NLP and Transformers](nivel-07-nlp-y-transformers/README.md) | 7 | Review sentiment analysis |
| 8 | [Generative AI and LLMs](nivel-08-ia-generativa-y-llms/README.md) | 10 | Conversational assistant with RAG |
| 9 | [AI in Production](nivel-09-ia-en-produccion/README.md) | 7 | Deployed API and app |
| 10 | [Expert: Final Project](nivel-10-experto-proyecto-final/README.md) | 6 | Complete CineBot in the cloud |

### Setup

The course uses Python 3.15 and [uv](https://docs.astral.sh/uv/), which installs Python and each project's packages
(episodes 0.2 and 0.4).

```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
# macOS and Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

uv --version
git clone https://github.com/tiza2codigo/python-para-ia
```

From level 2 on, programs run inside the `cinebot` project created in episode 0.4:

```bash
uv init cinebot
cd cinebot
uv add numpy pandas          # whatever each episode needs (listed in its README)
uv run python file.py
```

Notebook episodes open in VS Code (`uv add ipykernel`) or Google Colab; from level 6 on they are designed for Colab's free GPU.
Level 8 uses local models with [Ollama](https://ollama.com).

### Layout

```text
python-para-ia/
├── README.md                  this file
├── LICENSE                    code license (MIT)
├── datos/                     the course's synthetic data (CC BY 4.0)
│   ├── es/  en/               movies.csv, movies_dirty.csv, reviews.csv, review_texts.csv, synopses.csv, leo_likes.csv
│   ├── carteles/              1,200 synthetic posters (train/val/test × 4 genres)
│   └── generar_*.py           the programs that generate the data
└── nivel-NN-name/
    ├── README.md              level goal and episode list
    ├── cinebot/es|en/         the CineBot project at the end of the level (levels 2 to 10)
    └── NN.MM-episode/
        ├── README.md          what you'll learn, files, how to run it, and the challenge
        ├── es/  en/           the video's code, Spanish and English versions
        │   ├── terminal.md    the commands and real output shown in the terminal
        │   └── fragments.md   code that is not a complete program (parts, intermediate versions, deliberate mistakes)
        └── reto/              the homework challenge solution (shown at the start of the next episode)
```

Folder names are in Spanish, the course's original language. If the code is identical in both languages it appears only once,
without `es/` and `en/` folders. Variable and function names are in English in both versions; comments and printed text follow
the video's language.

### Finished CineBot

The complete final project lives in its own repository, [tiza2codigo/cinebot](https://github.com/tiza2codigo/cinebot), and the
demo runs at [cinebot-curso.streamlit.app](https://cinebot-curso.streamlit.app).

### Notice

```text
— Notice —
• Free tools: everything we use in this course (Python, VS Code, uv, Google Colab, Ollama, GitHub, Streamlit Community Cloud, etc.) was free, or had a free tier, at the time of recording. Each service sets its own terms, limits and prices, and these may change. Check them yourself before signing up or entering a card. If you do enter one, set a spending alert or limit.
• Costs: avoiding unwanted charges is your responsibility. We are not liable for charges from any third-party service.
• No affiliation: we receive no compensation of any kind from the services, companies, tools or models shown, and we are not affiliated with them. They are shown only to make learning easier. All trademarks belong to their owners.
• Security: your keys, tokens and passwords are yours alone. Don't share them, don't paste them into videos or comments, and don't upload them to public repositories.
• Responsible use: this content is educational. The code is provided as is, without warranty. Use it with judgement and at your own risk, and respect the licenses and terms of each tool, model or dataset.
• Data and voices: the course's movie catalog, reviews and posters are synthetic, made up for learning. Ana's and Leo's voices are AI-generated.
```

### Licenses

- **Code** (`.py` files, notebooks and configuration): [MIT](LICENSE), © 2026 Tiza y Código.
- **Synthetic data** (`datos/`) and **texts** (READMEs and challenge statements): [CC BY 4.0](datos/LICENSE), © 2026 Tiza y Código.
- **Spanish female voice** in the videos: Piper model es_ES-sharvard-medium, trained on the Sharvard corpus
  (University of Edinburgh DataShare, https://datashare.ed.ac.uk/handle/10283/574), license CC BY 3.0.
