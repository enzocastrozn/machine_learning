# AGENTS.md (práctica 2)

Instrucciones para cualquier agente de IA que trabaje en esta carpeta (GitHub Copilot, Claude Code u otros). Responde en español. Los términos técnicos habituales se pueden dejar en inglés.

**Esta carpeta es la práctica 2.** La práctica 1, ya entregada, está en `../practica1_riesgo_cardiovascular/`: no modifiques nada fuera de `practica2_demanda_electrica/`. Las reglas comunes a todas las prácticas están en el [`AGENTS.md` de la raíz](../AGENTS.md). Si alguna choca con las de este archivo, mandan estas.

## Propósito del proyecto

Práctica 2 de Machine Learning del Máster en Inteligencia Artificial de la Universidad de Murcia (curso 2026/2027). Hay que predecir la demanda eléctrica diaria de España (sistema peninsular) para los 7 días siguientes (t+1, …, t+7) con datos de Red Eléctrica de 2021 a 2023, usando solo la información disponible hasta el día t.

La nota depende del proceso y de su justificación, no solo de la métrica final. Todos los miembros del grupo deben poder explicar todo el código en la entrevista.

## Documentos de referencia

Léelos antes de proponer decisiones sobre el trabajo o la entrega:

- [Enunciado y diccionario de variables](docs/enunciado/enunciado_demanda_electrica.md)
- [Instrucciones y entregables](docs/enunciado/instrucciones_entrega.md)
- [Cómo funciona el registro de IA](docs/ia/GUIA_REGISTRO_IA.md)
- [Decisiones del grupo](docs/evolucion_planteamiento.md)

Estos documentos son transcripciones. Si hay dudas sobre un requisito, avisa de que manda el PDF oficial.

## Registro obligatorio de prompts

La práctica se suspende si falta transparencia en el uso de la IA, así que **este registro es obligatorio en cada petición**.

1. **Identifica a la persona** con `git config user.name` y usa su archivo, siempre dentro de esta carpeta:

   | Si el nombre o el correo de git contiene | Archivo |
   |---|---|
   | `pablo` | `docs/ia/registro_ia_pablo.md` |
   | `enzo` | `docs/ia/registro_ia_enzo.md` |
   | `rodri` | `docs/ia/registro_ia_rodrigo.md` |

   Si no coincide con nadie, pregunta a quién corresponde el registro.
2. **Al empezar a trabajar en una petición,** lee el final del archivo. Si la última entrada ya contiene ese prompt con `Captura: automática (hook)`, la herramienta lo está registrando sola y no debes añadir nada. Si no, añade una entrada al final con la [plantilla](docs/ia/GUIA_REGISTRO_IA.md#plantilla-de-una-entrada) y copia el prompt **literalmente**, sin resumirlo ni corregirlo.
3. **Al terminar, si has creado tú la entrada,** complétala con el modelo y la versión que estés usando y con tu mensaje final. Si no sabes el modelo, escribe `no disponible`: no lo deduzcas.
4. **Deja `Análisis crítico` como pendiente.** Solo lo rellena la persona: no inventes qué se aceptó o se rechazó.
5. No edites entradas anteriores ni registros de otros miembros, ni los registros de la práctica 1 (`../practica1_riesgo_cardiovascular/docs/ia/`). No copies contraseñas, tokens ni otros secretos.
6. Si tu modo de trabajo no permite editar archivos, recuérdale a la persona que copie el prompt y la respuesta a mano.

## Entorno

- Esta carpeta tiene **su propio entorno**, distinto del de la práctica 1: Python **3.12** y **uv**, con `pyproject.toml` y `uv.lock` en esta carpeta. skforecast exige pandas < 3, y la práctica 1 usa pandas 3.
- Ejecuta todos los comandos de uv **desde esta carpeta**. No ejecutes `uv init` (el proyecto ya existe) y no toques el `pyproject.toml` ni el `uv.lock` de la práctica 1.
- Para añadir o quitar librerías, usa `uv add` o `uv remove`, nunca `pip install` ni `uv pip install`. No edites `uv.lock` a mano.
- Cada vez que cambien las librerías, regenera `requirements.txt` y súbelo en el mismo commit que `pyproject.toml` y `uv.lock`:

  ```bash
  uv export --format requirements-txt --no-hashes --no-dev -o requirements.txt
  ```

- En skforecast 0.27, el regresor se pasa con `estimator=` (no con `regressor=`) y los intervalos van en cuantiles (`interval=[0.025, 0.975]`).

## Reglas metodológicas

- Al predecir el día t, solo se puede usar la información que existe ese día. Toda variable, transformación o imputación debe cumplirlo.
- El orden temporal manda: corte cronológico y validación con *backtesting* (`TimeSeriesFold`). Nunca se barajan las filas.
- Un único esquema de *backtesting*, una única semilla y las mismas métricas para todos los modelos y los modelos de referencia, fijados en `src/utils/constantes.py`.
- Siempre se compara con un modelo de referencia, como mínimo el naïve estacional.
- El conjunto de test se usa una sola vez, al final. Nada se ajusta mirándolo.
- Lo que se aprende de los datos (transformaciones, escalado, imputación) se estima solo con el train, mejor dentro del forecaster.
- Mínimos del enunciado: al menos 3 modelos distintos con skforecast, al menos 3 métricas justificadas y ajuste de hiperparámetros justificando los valores explorados.
- Analiza el sobreajuste de todos los modelos y el error en cada paso del horizonte.
- Justifica cada decisión y anota también las opciones que se descartan y por qué.
- Encontrar los problemas de los datos forma parte de la tarea: no los des por sabidos, compruébalos con los datos.

## Forma de trabajar

- Explica el código que propongas y comenta los bloques: quien lo usa debe poder defenderlo línea a línea.
- Cada commit debe hacerlo su autor desde su cuenta, con un mensaje descriptivo. No hagas commits ni push si no te lo piden.
- Evita los cambios masivos: el profesorado audita el historial y penaliza subirlo todo al final.
- No subas datos nuevos ni archivos personales sin avisar: el repositorio es público.

## Fechas

| Fecha | Hito |
|---|---|
| 13 de diciembre de 2026, 24:00 | Entrega de la práctica 2 |
| Por confirmar | Vídeo y entrevistas |
