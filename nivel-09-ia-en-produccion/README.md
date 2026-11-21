# Nivel 9 · IA en producción / Level 9 · AI in Production

[← Python para IA / Python for AI](../README.md)

**Castellano.** Que un modelo salga del notebook y lo pueda usar cualquiera. Al terminar, CineBot tiene API, interfaz web, contenedor Docker, tests automáticos y una URL pública.

**English.** Take a model out of the notebook so anyone can use it. By the end CineBot has an API, a web interface, a Docker container, automated tests and a public URL.

| Nº | Episodio | Episode |
|---|---|---|
| 9.1 | [Proyecto profesional](09.01-proyecto-profesional/README.md) | [Professional Project Setup](09.01-proyecto-profesional/README.md#english) |
| 9.2 | [Experimentos y modelos versionados](09.02-experimentos-y-modelos-versionados/README.md) | [Experiments and Versioned Models](09.02-experimentos-y-modelos-versionados/README.md#english) |
| 9.3 | [Tu modelo como API](09.03-tu-modelo-como-api/README.md) | [Your Model as an API](09.03-tu-modelo-como-api/README.md#english) |
| 9.4 | [Interfaces en minutos](09.04-interfaces-en-minutos/README.md) | [Interfaces in Minutes](09.04-interfaces-en-minutos/README.md#english) |
| 9.5 | [Docker para IA](09.05-docker-para-ia/README.md) | [Docker for AI](09.05-docker-para-ia/README.md#english) |
| 9.6 | [Despliegue y monitorización](09.06-despliegue-y-monitorizacion/README.md) | [Deployment and Monitoring](09.06-despliegue-y-monitorizacion/README.md#english) |
| 9.7 | [Tests e integración continua](09.07-tests-e-integracion-continua/README.md) | [Tests and Continuous Integration](09.07-tests-e-integracion-continua/README.md#english) |

## CineBot al final del nivel / CineBot at the end of the level

[`cinebot/es/`](cinebot/es) y [`cinebot/en/`](cinebot/en): el proyecto `cinebot` tal como queda al terminar el episodio 9.7 (código, tests y `pyproject.toml`; sin datos, modelos entrenados ni `uv.lock`). Para usarlo: copia la carpeta, copia los CSV de [`datos/`](../datos) a `data/` y ejecuta `uv sync`.

The `cinebot` project as it stands after episode 9.7 (code, tests and `pyproject.toml`; no data, trained models or `uv.lock`). To use it: copy the folder, copy the CSV files from [`datos/`](../datos) into `data/` and run `uv sync`.
