# Predicción de la demanda eléctrica diaria en España a 7 días

Práctica 2 de Machine Learning · Máster en Inteligencia Artificial · Universidad de Murcia · Curso 2026/2027

| Autores | GitHub |
|---|---|
| Enzo Castro | [enzocastrozn](https://github.com/enzocastrozn) |
| Rodrigo Martínez Jiménez | [Rodri17013](https://github.com/Rodri17013) |
| Pablo Sánchez Mérida | [pablo-sanchez](https://github.com/pablo-sanchez) |

El repositorio reúne las prácticas de la asignatura ([README de la raíz](../README.md)). Esta carpeta es la práctica 2. La práctica 1 (riesgo cardiovascular) está en [`../practica1_riesgo_cardiovascular/`](../practica1_riesgo_cardiovascular/README.md).

## Descripción del proyecto

Red Eléctrica de España publica en abierto la demanda eléctrica, los precios del mercado y la generación por tecnología. Predecir bien la demanda a una semana vista sirve para planificar qué centrales se programan, comprar energía con antelación y anticipar tensiones en la red.

El objetivo es predecir la demanda eléctrica diaria del sistema peninsular para los 7 días siguientes (t+1, …, t+7), usando solo la información disponible hasta el día t. Los datos son dos ficheros de REData, de 2021 a 2023: uno horario (demanda real, prevista y programada, y precios) y otro diario (generación por tecnología).

Los requisitos completos están en el [enunciado](docs/enunciado/enunciado_demanda_electrica.md) y en las [instrucciones de entrega](docs/enunciado/instrucciones_entrega.md).

## Decisiones de diseño y avances

La evolución del planteamiento, las decisiones del grupo (con su motivo) y las opciones descartadas se documentan en [`docs/evolucion_planteamiento.md`](docs/evolucion_planteamiento.md).

## Estructura de la carpeta

```text
practica2_demanda_electrica/
├── data/
│   ├── ree_horario.csv                  # Demanda y precios, una fila por hora
│   └── ree_generacion_diaria.csv        # Generación por tecnología, una fila por día
├── docs/
│   ├── enunciado/                       # PDF oficial y transcripciones en Markdown
│   ├── figuras/                         # Figuras de la memoria
│   ├── ia/                              # Registros individuales de uso de IA
│   └── evolucion_planteamiento.md       # Decisiones de diseño y avances
├── resultados/                          # Resultados de validación de cada modelo
├── scripts/
│   └── registrar_prompt_ia.py           # Guarda los prompts en el registro de IA
├── src/
│   ├── evaluacion.ipynb                 # Presenta y prueba la evaluación común con los modelos de referencia
│   ├── modelos_rodrigo.ipynb            # LightGBM: variables, selección, ajuste, multivariante, sobreajuste y resultados
│   └── utils/
│       ├── constantes.py                # Semilla, horizonte, zona horaria, cortes, esquema de evaluación y rutas
│       ├── evaluacion.py                # Evaluación común: backtesting, métricas, baselines, sobreajuste, tests e intervalos
│       └── series.py                    # Carga de los datos y paso de horas a días
├── .claude/settings.json                # Hooks del registro de IA en Claude Code
├── AGENTS.md                            # Instrucciones para agentes de IA
├── pyproject.toml                       # Dependencias que declara el proyecto
├── requirements.txt                     # Versiones exactas, para instalar con pip
└── uv.lock                              # Versiones exactas, para instalar con uv
```

## Reproducir el proyecto (profesorado)

Esta práctica tiene **su propio entorno**, distinto del de la práctica 1: skforecast necesita pandas < 3, y la práctica 1 usa pandas 3. Instalación probada con **Python 3.12** en Windows 11. Todos los comandos se ejecutan **dentro de esta carpeta**.

```bash
git clone https://github.com/enzocastrozn/machine_learning.git
cd machine_learning/practica2_demanda_electrica
```

### Opción A: con uv

No hace falta tener Python 3.12: uv lo descarga si no lo encuentra.

```bash
uv sync --locked
uv run jupyter lab
```

### Opción B: sin uv

Hace falta tener Python 3.12 instalado.

**Windows (PowerShell):**

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
jupyter lab
```

**Linux o WSL:**

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter lab
```

### Ejecutar los notebooks

Los notebooks están en `src/` y se ejecutan con el kernel `.venv` de esta carpeta. El orden se añadirá cuando estén creados.

## Guía para el equipo

El uso de uv y de git está en la [guía para el equipo del README de la raíz](../README.md#guía-para-el-equipo). Lo más importante para esta práctica:

1. **Abrid esta carpeta como raíz** en VS Code y en Claude Code, no la del repositorio. Así el kernel es el `.venv` de esta práctica y el registro de IA se guarda aquí. Si VS Code pregunta por el repositorio de la carpeta superior, aceptad.
2. **Los comandos de uv, siempre desde esta carpeta.** No ejecutéis `uv init`, y no toquéis el `pyproject.toml` ni el `uv.lock` de la práctica 1.
3. **Ramas con el prefijo `p2/`** (por ejemplo, `p2/pablo/eda`), para distinguirlas de las de la práctica 1. El historial de esta práctica se ve con `git log -- practica2_demanda_electrica/`.

## Registro de uso de IA

Cada miembro tiene su registro en [`docs/ia/`](docs/ia/GUIA_REGISTRO_IA.md), separado del de la práctica 1:

- **Con Claude Code,** se rellena solo mediante un hook, siempre que se abra esta carpeta o la raíz del repositorio (la práctica 2 es la práctica en curso).
- **Con GitHub Copilot en modo agente,** lo rellena el agente siguiendo [`AGENTS.md`](AGENTS.md).
- **En chats web o en modo pregunta,** se copia a mano.

## Actualizar requirements

Cada vez que cambien las librerías, desde esta carpeta:

```bash
uv export --format requirements-txt --no-hashes --no-dev -o requirements.txt
```
