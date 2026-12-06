# Registro de uso de IA · Enzo (práctica 2)

Cómo funciona este registro: [GUIA_REGISTRO_IA.md](GUIA_REGISTRO_IA.md).

## Herramientas empleadas

| Herramienta | Modelo | Entorno |
|---|---|---|
| | | |

## Prompts

## 2026-12-06 02:15:30 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 156c2235

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/utils/constantes.py in the IDE. This may or may not be related to the current task.</ide_opened_file>
dime de mi practica 2 que es lo que falta?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Con 7 días hasta la entrega (domingo 13 de diciembre a las 24:00), lo que falta es tu modelo SVR. Además faltan varias cosas que son de todo el grupo.

## Cómo va el grupo

| Parte | Estado |
|---|---|
| Evaluación común, calidad de datos y tabla diaria | Hecha, en `main` |
| Ridge (Pablo) | Hecho y en `origin/main`: MAE de 857,5 MW en validación |
| LightGBM (Rodrigo) | Hecho en `origin/p2/rodrigo/modelos`, aún sin PR: MAE de 860 MW |
| **SVR o k-NN (tú)** | **Sin empezar.** Tu rama `p2/enzo/svr` no tiene commits propios |

## Lo tuyo, en orden

1. **Actualiza tu rama.** Está por detrás de `origin/main`: le falta el PR #22 de Ridge, que trae la función común `series.calendario()`. Haz `git merge origin/main` antes de empezar.
2. **Crea `src/svr.ipynb`** con los mismos pasos que los otros modelos (sección 4 de [evolucion_planteamiento.md](docs/evolucion_planteamiento.md)). Puedes usar [ridge.ipynb](src/ridge.ipynb) como plantilla:
   - SVR por defecto con el *backtesting* común y el escalado dentro del forecaster. En SVR el escalado es imprescindible.
   - Comparar los grupos de variables: solo lags, lags + calendario y otras series. El calendario en *one-hot*, porque SVR trabaja con distancias.
   - Estrategia recursiva frente a directa.
   - Versión multivariante (`ForecasterDirectMultiVariate`). Es obligatoria según se aclaró en clase.
   - `select_features` con tu regresor.
   - Ajuste de lags y de `C`, `epsilon` y `gamma` a la vez, justificando los valores que exploras.
   - Sobreajuste (`sobreajuste()`, `curva_validacion()`) y error por paso.
   - Tests contra el naïve estacional y contra Ridge y LightGBM (`wilcoxon_pares`, `diebold_mariano_por_paso`).
3. **Guarda los resultados** con `guardar_resultados("svr", ...)`. Genera `svr.csv`, `svr_folds.csv` y `svr_pasos.csv` en `resultados/`.
4. **Añade una sección 7, "Modelo SVR",** a la evolución del planteamiento, con lo que descartes en la tabla de opciones.
5. **Rellena tu registro de IA** ([registro_ia_enzo.md](docs/ia/registro_ia_enzo.md)):
   - La tabla de herramientas está vacía.
   - El "Análisis crítico" de cada entrada lo tienes que escribir tú.
6. **Haz commits poco a poco.** Ahora mismo **no tienes ningún commit propio en la práctica 2**. Los de la carpeta en `origin/main` son de Pablo (16) y Rodrigo (3). El profesorado audita el historial y penaliza subirlo todo al final, así que conviene repartir el SVR en varios commits a lo largo de la semana: notebook base, grupos de variables, ajuste, resultados y documentación.

## Lo que falta al grupo

- **El PR de LightGBM** de Rodrigo.
- **La comparación final y el test de 2023,** cuando estén los tres modelos. Se usa una sola vez, con `evaluar_test()`.
- **Dos decisiones pendientes** de la evolución del planteamiento:
  - Confirmar con el EDA que el periodo estacional es de 7 días.
  - Cerrar cómo entran los multivariantes.
- **Las conclusiones:** el mejor modelo y una valoración de su complejidad, su interpretabilidad y su robustez.
- **La memoria técnica en PDF:** máximo 15 páginas, con la plantilla oficial. La carpeta `docs/figuras/` sigue vacía.
- **El informe de uso ético de la IA en PDF,** a partir de los tres registros.
- **El vídeo:** máximo 7 minutos, y tienen que salir los tres. Si alguien no participa sin justificarlo, el grupo suspende.
- **El README:** su estructura de carpetas no incluye todavía `calidad_datos.ipynb` ni los notebooks de los modelos.
- **Los intervalos de predicción:** son opcionales; se hacen al final si sobra tiempo.

En tu rama tienes un cambio sin commitear en `.gitignore`, que excluye `clases/`. Me parece bien, porque son los materiales del curso y el repositorio es público. Puedes subirlo en un commit aparte.

¿Empezamos con el notebook del SVR?
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---


## 2026-12-06 03:36:04 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 156c2235

**Prompt literal**

````text
dime actualmente como esta estructurado y para proceder con el eda que debo mirar, es decir, que cosas se conectan con el eda que debo hacer
````

## 2026-12-06 03:36:54 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 156c2235

**Prompt literal**

````text
dimelo por aca, pero claude ponlo 100% en español porque me preguntas en ingles
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Perdona. A partir de ahora también escribo en español las descripciones de los comandos que te salen al pedir permiso.

## Cómo está organizada la práctica 2

```text
practica2_demanda_electrica/
├── data/                      # los 2 CSV originales (no se tocan)
├── src/
│   ├── utils/
│   │   ├── constantes.py      # fechas de corte, semilla, periodo estacional
│   │   ├── series.py          # carga de los datos, tabla diaria y calendario
│   │   └── evaluacion.py      # backtesting, métricas, festivos, tests
│   ├── calidad_datos.ipynb    # Pablo: calidad de los datos y tabla diaria
│   ├── evaluacion.ipynb       # Rodrigo: evaluación común y modelos de referencia
│   ├── ridge.ipynb            # Pablo: modelo Ridge
│   └── eda.ipynb              # ← el tuyo (por crear)
├── docs/
│   ├── evolucion_planteamiento.md   # decisiones del grupo
│   └── figuras/                     # figuras para la memoria (vacía)
└── resultados/                # CSV con los resultados de cada modelo
```

## Qué tienes que mirar y cómo se conecta con tu EDA

**1. [series.py](src/utils/series.py): de aquí salen tus datos.**
- `tabla_diaria()` te da la tabla que usáis todos, con un día por fila:
  - `demanda_real`: la media del día en MW, tu variable principal.
  - `demanda_prevista` y `demanda_programada`.
  - `precio_spot` y `pvpc`. `pvpc` está vacía hasta el 1 de junio de 2021.
  - Las columnas `gen_*`, con la generación en MWh.
- `calendario()` te da el día de la semana, el mes y si es festivo. Te sirve para los boxplots y para marcar los días raros.

**2. [constantes.py](src/utils/constantes.py): qué tienes que confirmar y qué datos puedes usar.**
- `periodo_estacional = 7` es lo que tienes que confirmar con la ACF.
- Fechas: 2021 es el train, 2022 la validación y **2023 el test**. Ojo: las decisiones no se pueden tomar mirando el test. Te recomiendo sacar las conclusiones con 2021 y 2022, y como mucho enseñar 2023 en la gráfica general, marcado como test.

**3. [calidad_datos.ipynb](src/calidad_datos.ipynb): lo que ya está hecho, para no repetirlo.**
- Pablo ya revisó los nulos y los valores raros, y rellenó 6 días a los que les faltaban horas de demanda real. En tu EDA no lo repitas: cítalo.
- Lo que sí puedes hacer es marcar esos 6 días en las gráficas. Así ves que no parecen anómalos.

**4. [evaluacion.py](src/utils/evaluacion.py): los festivos.**
- `festivos(anios)` da los festivos nacionales. Úsala para marcar los festivos en tu análisis de días raros, para que sea la misma lista que usan los modelos.

**5. [evaluacion.ipynb](src/evaluacion.ipynb): dónde fallan los modelos de referencia.**
- Tiene el error por tipo de día: por día de la semana, por mes y en festivos. Tu EDA explica *por qué* fallan esos días. Por ejemplo, si el naïve estacional se equivoca más en festivos, tu análisis tiene que mostrar que los festivos rompen el patrón semanal.

**6. [evolucion_planteamiento.md](docs/evolucion_planteamiento.md): decisiones que tu EDA tiene que respaldar.**
- **Sección 3:** no se usan retardos de un año (lag 364). En tu EDA puedes mostrar que la estacionalidad anual existe y que la recogen las variables de mes del calendario.
- **Sección 5:** el precio y la generación son variables candidatas. Si miras cómo se relacionan con la demanda, apoyas esa decisión.
- **Sección 6 (Ridge):** la demanda media bajó de 29.437 MW en 2021 a 28.671 MW en 2022, y eso hace que Ridge prediga de más. **Tu análisis de la tendencia tiene que enseñarlo con gráficas.**
- **"Decisiones pendientes":** aquí cierras lo de los 7 días.

**7. La memoria: para qué sirve todo esto.**
- El apartado 2, "Materiales", pide explicar el dataset y hacer el análisis exploratorio. Tu notebook y tus figuras en `docs/figuras/` son la base de ese apartado.

## Resumen: qué tiene que responder tu EDA

| Pregunta | Para qué sirve |
|---|---|
| ¿Hay tendencia? | Explica el sesgo de Ridge |
| ¿El ciclo es de 7 días? | Confirma `periodo_estacional` |
| ¿Hay estacionalidad anual? | Justifica el mes en el calendario y que no se use el lag 364 |
| ¿Qué días se salen del patrón? | Explica los errores en festivos de `evaluacion.ipynb` |
| ¿Se relaciona con el precio y la generación? | Apoya la elección de variables candidatas |

¿Quieres que te cree ahora el notebook con esta estructura?
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_