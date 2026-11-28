# AGENTS.md

Instrucciones comunes para cualquier agente de IA que trabaje en este repositorio (GitHub Copilot, Claude Code u otros). Responde en español. Los términos técnicos habituales se pueden dejar en inglés.

## Qué hay en el repositorio

Prácticas de Machine Learning del Máster en Inteligencia Artificial de la Universidad de Murcia (curso 2026/2027). Cada práctica es un proyecto autocontenido en su carpeta, con su propio `AGENTS.md`:

| Carpeta | Práctica | Estado |
|---|---|---|
| `practica1_riesgo_cardiovascular/` | 1: clasificación del riesgo cardiovascular | Entregada: no la modifiques salvo que te lo pidan |
| `practica2_demanda_electrica/` | 2: predicción de la demanda eléctrica a 7 días | En curso |

**Antes de trabajar, lee el `AGENTS.md` de la práctica que toque.** Este archivo solo tiene las reglas comunes. Si alguna choca con las de la práctica, mandan las de la práctica. Si no está claro a qué práctica se refiere una petición, pregunta.

La raíz solo contiene lo común a todas las prácticas (README, este archivo, `.gitignore`, `.gitattributes` y el hook de `.claude/`). No añadas en ella código, datos ni entornos.

## Registro obligatorio de prompts

Las prácticas se suspenden si falta transparencia en el uso de la IA, así que **el registro es obligatorio en cada petición**. Cada práctica tiene el suyo, en `docs/ia/registro_ia_<persona>.md` dentro de su carpeta, y su `AGENTS.md` explica cómo rellenarlo.

- Si trabajas dentro de una práctica, usa el registro de esa práctica.
- Si trabajas en la raíz del repositorio, usa el de la práctica en curso, ahora `practica2_demanda_electrica/`. Es la carpeta a la que apunta el hook de `.claude/settings.json`.
- Nunca escribas en el registro de otra práctica ni en el de otra persona.

## Entorno

- Cada práctica tiene **su propio entorno** (Python **3.12** y **uv**), con `pyproject.toml`, `uv.lock`, `requirements.txt` y `.python-version` en su carpeta. Las versiones de librerías de las prácticas son incompatibles entre sí, por eso no hay un entorno común.
- Ejecuta los comandos de uv **dentro de la carpeta de la práctica**, nunca en la raíz. No ejecutes `uv init`: convertiría el repositorio en un *workspace* con un único lock.
- Para añadir o quitar librerías, usa `uv add` o `uv remove`, nunca `pip install` ni `uv pip install`. No edites `uv.lock` a mano.

## Forma de trabajar

- Explica el código que propongas y comenta los bloques: quien lo usa debe poder defenderlo línea a línea en la entrevista.
- Cada commit debe hacerlo su autor desde su cuenta, con un mensaje descriptivo. No hagas commits ni push si no te lo piden.
- Ramas con el prefijo de la práctica: `p1/<persona>/<tema>` o `p2/<persona>/<tema>`.
- Evita los cambios masivos: el profesorado audita el historial y penaliza subirlo todo al final.
- No subas datos nuevos ni archivos personales sin avisar: el repositorio es público.
