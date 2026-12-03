# Evolución del planteamiento, decisiones de diseño y avances (práctica 2)

Registro de cómo cambia el planteamiento del problema y de las decisiones del grupo, con su motivo y las opciones descartadas. Sirve de base para los apartados de Métodos y de Discusión de la memoria técnica. Se amplía tras cada reunión o cambio importante.

## 1. Punto de partida (23 de noviembre)

- **Repositorio:** el mismo de la práctica 1, como permite el enunciado, con esta práctica en su propia carpeta (`practica2_demanda_electrica/`). La práctica 1 queda tal como se entregó, marcada con la etiqueta `entrega-practica1`.
- **Entorno propio:** skforecast exige pandas < 3 desde su versión 0.20, y la práctica 1 usa pandas 3.1. Por eso esta carpeta tiene su propio `pyproject.toml`, `uv.lock` y `requirements.txt`: Python 3.12, skforecast 0.27.0 y pandas 2.3.3. scikit-learn (1.9.1) es la misma versión que en la práctica 1.
- **Registro de IA propio,** en `docs/ia/` de esta carpeta.

## 2. Una carpeta por práctica (27 de noviembre)

- **La práctica 1 pasa a su carpeta,** `practica1_riesgo_cardiovascular/`, como recomendó el profesor en clase. Se mueve con `git mv`, sin cambiar el contenido de ningún archivo, así que el historial de cada uno se sigue con `git log --follow`. Solo se corrigen en su README las rutas de `cd` y la carpeta que hay que abrir. El estado entregado sigue en la etiqueta `entrega-practica1`.
- **La raíz queda genérica:** un README con las prácticas, la guía de uv y git para el equipo, un `AGENTS.md` con las reglas comunes, `.gitignore` y `.gitattributes`. No tiene ni código ni entorno.
- **Registro de IA por carpeta:** cada práctica tiene su hook (`.claude/settings.json`) y su script, que escriben en su `docs/ia/`. El hook de la raíz escribe en la práctica en curso (esta).

## 3. Evaluación común (1 de diciembre)

El código está en `src/utils/evaluacion.py` y se prueba en `src/evaluacion.ipynb`. Todos los modelos se evalúan con las mismas funciones.

- **Fechas de corte:** el primer modelo se entrena con 2021, se valida con 2022 y se evalúa en test con 2023 (`inicio_validacion = "2022-01-01"` e `inicio_test = "2023-01-01"` en `constantes.py`). El test contiene un año completo, así que su error no depende de la estación, y el primer entrenamiento ya ha visto un año completo de estacionalidad. Como contrapartida, los modelos no pueden usar retardos de un año (lag 364), porque con 2021 como primer entrenamiento casi no quedarían ejemplos para el primer fold.
- **Validación:** 52 folds de 7 días sobre 2022, con ventana expansiva y reentrenando en cada fold. El 31 de diciembre queda fuera: formaría un fold de 1 día que pesaría como una semana en la media por fold y en el test de Wilcoxon. La búsqueda de hiperparámetros usa el mismo esquema. Si a algún modelo la búsqueda le tarda demasiado, se revisa, pero la comparación final es igual para todos.
- **Test:** una sola vez al final, con los modelos ya fijados. Se predice desde cada día de 2023 y se reentrena cada 7 orígenes, solo con días anteriores al origen.
- **Métricas:** el modelo y sus hiperparámetros se eligen por MAE (error medio en MW). Se presentan también RMSE (castiga más los errores grandes, los que ponen en tensión la red), MAPE (error en % de la demanda, fácil de comunicar) y MASE (dice si se mejora al naïve estacional). El ME se usa solo como diagnóstico del sesgo, para ver si un modelo se pasa o se queda corto.
- **Modelos de referencia:** naïve y naïve estacional. Todo modelo tiene que mejorar con claridad al naïve estacional.
- **Festivos:** solo los nacionales (`festivos()` en `evaluacion.py`, librería `holidays`). El dataset es la demanda agregada del sistema peninsular, sin variable de ubicación, así que los autonómicos no se pueden asignar.
- **Intervalos de predicción:** son opcionales; se completan al final si sobra tiempo.

## 4. Reparto de modelos (2 de diciembre)

Un modelo de una familia distinta para cada miembro:

- **Pablo: Ridge** (lineales). Los retardos están muy correlacionados entre sí, y sin penalización los coeficientes salen inestables. Como es rápido, sirve también para probar qué grupos de variables merecen la pena.
- **Rodrigo: LightGBM** (ensembles de árboles). Es el que se usó en clase para el *boosting* y el que más hiperparámetros tiene que ajustar.
- **Enzo: SVR, o k-NN si se prefiere** (márgenes o distancias), con el escalado dentro del forecaster. Se usó en clase y tiene pocos hiperparámetros.

Cada modelo sigue los mismos pasos: configuración por defecto con el *backtesting* común, estrategia recursiva contra directa, ajuste de lags e hiperparámetros a la vez, sobreajuste y error por paso, y CSV en `resultados/` con el formato común.

Para que se puedan comparar, los tres usan los mismos grupos de variables (solo lags, lags + calendario y otras series), el mismo *backtesting*, la misma semilla y las mismas métricas. Los grupos se comparan con los modelos por defecto y solo se ajusta con el que salga mejor, para no disparar los tiempos.

## Decisiones pendientes

- Qué es la demanda diaria y cómo se agrega cada variable de horas a días.
- En qué momento se predice (el día t) y qué variables existen en ese momento para t+1 … t+7.
- Confirmar con el EDA que el ciclo estacional es de 7 días (`periodo_estacional` en `constantes.py`, que usan el naïve estacional y el MASE).
- Cómo se incluyen los modelos multivariantes, que son obligatorios según se aclaró en clase. Propuesta: cada miembro añade la versión multivariante de su modelo (`ForecasterDirectMultiVariate`, solo estrategia directa) y se compara con el mejor univariante, con 1 o 2 retardos de las otras series.
- Método de selección de variables. Propuesta: `select_features` de skforecast, además de descartar con argumentos.
- Qué se hace con `pvpc`, que no tiene datos hasta el 1 de junio de 2021.

## Opciones consideradas y descartadas

| Opción | ¿Aplicada? | Por qué | Dónde se ve |
|---|---|---|---|
| Dejar la práctica 1 en la raíz y la 2 en una subcarpeta | No | Mezcla en la raíz lo común con lo de una práctica, y el profesor prefiere una carpeta por práctica | Sección 2 |
| Un único entorno para las dos prácticas (*workspace* de uv con un solo `uv.lock`) | No | skforecast exige pandas < 3, y la práctica 1 usa pandas 3.1: no caben en el mismo lock | Sección 1 |
| Un único registro de IA para todo el repositorio | No | Cada práctica entrega su propio informe de uso de IA | Sección 2 |
| Test más corto (p. ej., 14 semanas) | No | Deja más datos para entrenar, pero el error del test dependería de la estación que cayera | Sección 3 |
| Ventana fija en el *backtesting* | No | Solo hay 3 años de datos; con ventana expansiva cada fold aprovecha toda la historia | Sección 3 |
| Retrasar la validación para usar retardos de un año | No | Se perderían meses de 2022 y con ellos el comportamiento de cada mes del año; no compensa | Sección 3 |
| Test entrenando una sola vez, sin reentrenar | No | Reentrenar cada 7 días es como se usaría el modelo en la práctica, y no hay fuga porque solo usa días anteriores | Sección 3 |
| Festivos autonómicos | No | El dataset no tiene variable de ubicación: no se puede saber a qué comunidad corresponde la demanda | Sección 3 |
| Validar el 31 de diciembre de 2022 en un fold de 1 día | No | Pesaría como una semana en la media por fold y en el test de Wilcoxon | Sección 3 |
| Regresión lineal sin penalizar y Lasso | No | Sin penalización los coeficientes salen inestables; Lasso se queda con un retardo cualquiera de cada grupo correlacionado | Sección 4 |
| Random forest y XGBoost | No | Son de la misma familia que LightGBM (ensembles de árboles); random forest es la alternativa | Sección 4 |
| Redes (MLP, LSTM) | No | Con unas 700 filas hay poco que ganar, dependen de la semilla y la LSTM necesita Keras en otro entorno | Sección 4 |
| Modelos estadísticos (ARIMA, ETS) | No | Quedan fuera del enfoque del curso, que aborda la predicción con *machine learning* | Sección 4 |
| Modelos preentrenados (Chronos, TimesFM) | No | No se han visto en clase y no tienen hiperparámetros que ajustar, que es una de las tareas | Sección 4 |
