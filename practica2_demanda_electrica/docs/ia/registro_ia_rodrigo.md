# Registro de uso de IA · Rodrigo (práctica 2)

Cómo funciona este registro: [GUIA_REGISTRO_IA.md](GUIA_REGISTRO_IA.md).

## Herramientas empleadas

| Herramienta | Modelo | Entorno |
|---|---|---|
| | | |

## Prompts

## 2026-11-28 18:54:05 +0100 · Claude Code (extensión de VS Code)

- **Captura:** manual

**Prompt literal**

````text
he hecho los archivos constantes.py, evaluacion.py y evalucion.ipynb aprovechando código de la primera práctica y de los notebooks y apuntes d ela asignatura, qué más podría hacer? yo me encargo del código común de evaluación pra que todos evaluemos igual (backtesting, métricas, error por paso y baselines)
````

**Modelo:** Claude Opus 5.5 (claude-opus-5-5)

**Respuesta final**

````markdown
He probado `evaluacion.py` con una serie sintética, porque `data/ree_horario.csv` no está en tu copia y el notebook no se puede ejecutar. Funciona: los dos baselines pasan el backtesting y el MASE del naïve estacional sobre el propio train da 1,0 exacto, como debe. Te propongo esto, de más a menos urgente.

## 1. Arreglos del código actual

1. **El test se evalúa distinto que la validación.** `evaluar_test` usa `refit=False`: entrena una vez con 2021–2022 y predice todo 2023 sin reentrenar. En validación se reentrena cada semana. El error de test saldría peor en parte por el esquema y no por el modelo, y la comparación validación–test (el sobreajuste) quedaría sesgada. Reentrenar dentro del test es legítimo porque cada refit solo usa días anteriores. Te recomiendo usar el mismo `refit` que en validación (o `refit_por_paso`) y pasar también los baselines por el test.
2. **Las fechas a `None` no avisan.** Si `inicio_test` sigue a `None`, `particion()` devuelve algo sin sentido en lugar de fallar. Lo mismo pasa con `crear_cv()`. Basta con un `raise ValueError("Fija inicio_test en constantes.py")`.
3. **`errores_por_paso` puede usar la columna `step`.** En skforecast 0.27 las predicciones ya traen `fold`, `step`, `y_true` y `pred`. Agrupar por `step` es más fiable que recalcular la posición con `cumcount()`, y así no hace falta pasar `y`.
4. **El README apunta a `src/evaluacion_rodrigo.ipynb`,** pero el archivo se llama `src/evaluacion.ipynb`.

## 2. Qué le falta al código común

- **Sobreajuste.** El `AGENTS.md` pide analizarlo en todos los modelos y ahora no hay ninguna función para ello. Falta una función `sobreajuste(forecaster, train, ...)` que dé el error dentro de la muestra y el del backtesting, lado a lado. El primero sale de `create_train_X_y` más `estimator.predict`; en los directos, paso a paso. Es lo que más falta.
- **Juntar los resultados.** Ya existe `guardar_resultados`, pero falta su pareja, `cargar_resultados()`, que lea `resultados/` y monte la tabla final y el gráfico de error por paso de todos los modelos. Así la comparación de la memoria sale de un solo sitio.
- **Tests estadísticos** (apartado 7, opcional pero se valora). Hay dos opciones:
  - un Wilcoxon pareado sobre el MAE de cada fold, para lo que ya tienes `errores_por_fold`;
  - un Diebold-Mariano sobre los errores de cada origen de `crear_cv_horizonte`, que es más propio de series temporales.

  Las dos se pueden hacer con scipy, que ya viene con sklearn.
- **Error por tipo de día:** día de la semana, mes y festivos frente a laborables. Sirve para hablar de robustez en las conclusiones. Seguramente los festivos son donde fallan todos los modelos.
- **Tiempo de entrenamiento** en `evaluar_validacion`. El enunciado pide valorar la complejidad, y un dato medido es mejor que un "es más pesado".
- **MAPE.** Es la métrica habitual en predicción de demanda y se entiende en %. Aquí no da problemas porque la demanda nunca se acerca a cero.
- **Intervalos.** Con residuos del train salen estrechos. Puedes calibrarlos con residuos de la validación (residuos fuera de muestra o el método conformal de skforecast) y medir la cobertura con `cobertura()`.

## 3. Para decidir en grupo

- Las fechas de corte (ahora son provisionales en el notebook), confirmar `periodo_estacional = 7` con el EDA y qué 3 o más métricas se justifican.
- Anótalo en `docs/evolucion_planteamiento.md`, incluidas las opciones descartadas que ya tienes en el notebook.

## 4. Historial de git

Mejor sube lo que tienes en varios commits pequeños (constantes, `evaluacion.py`, notebook, README) que en uno solo, y añade cada función nueva en su propio commit.

¿Empiezo por el arreglo de `evaluar_test` y la función de sobreajuste?
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-11-28 18:59:38 +0100 · Claude Code (extensión de VS Code)

- **Captura:** manual

**Prompt literal**

````text
lo que sea leve, arreglalo tú, lo que sea más díficil dame pistas de cómo podría abordarlo y lo haré yo
````

**Modelo:** Claude Opus 5.5 (claude-opus-5-5)

**Respuesta final**

````markdown
He arreglado lo leve y lo he probado con una serie sintética, con baselines, un `ForecasterRecursive` y un `ForecasterDirectMultiVariate`: validación, error por paso, test e intervalos funcionan. No he hecho ningún commit.

## Lo que he cambiado

En [evaluacion.py](src/utils/evaluacion.py):

- **Nueva función `fecha()`.** La usan `particion`, `crear_cv`, `crear_cv_horizonte` y `evaluar_test`. Si la fecha no se pasa como argumento ni está en `constantes.py`, ahora salta un `ValueError` claro en lugar de cortar mal sin avisar.
- **MAPE en `medidas_error`,** con un comentario de por qué aquí es seguro.
- **`errores_por_paso(predicciones)` ya no recibe `y`.** Agrupa por las columnas `step` e `y_true` que trae skforecast 0.27, también en los modelos multivariantes. `evaluar_validacion` también usa `y_true`.
- **Columna `Tiempo (s)` en `evaluar_validacion`,** con el tiempo de todo el backtesting. Solo es comparable entre modelos medidos en el mismo ordenador.
- **`evaluar_test` cambia en dos cosas:**
  - recibe un diccionario de candidatos, para pasar los baselines junto al modelo elegido;
  - usa el mismo esquema que el error por paso (`crear_cv_horizonte` desde `inicio_test`).

  Devuelve la tabla, el error por paso y las predicciones. El docstring explica por qué reentrenar dentro del test no es fuga. Esta decisión hay que anotarla en `evolucion_planteamiento.md`.

También he tocado:

- [evaluacion.ipynb](src/evaluacion.ipynb): la tabla de funciones, la de métricas (MAPE y tiempo) y el ejemplo de `evaluar_test`.
- [README.md](README.md): el nombre del notebook.

## Pistas para lo difícil

### 1. Sobreajuste: `sobreajuste(forecaster, y_train)`

- **Idea:** comparar el error en entrenamiento con el de validación. Si el de entrenamiento es mucho menor, hay sobreajuste.
- **Error en entrenamiento:**
  - recursivos: `X, y = forecaster.create_train_X_y(y=...)` y después `forecaster.estimator.predict(X)`;
  - directos: hay un estimador por paso, así que usa `forecaster.filter_train_X_y_for_step(step, X, y)` y `forecaster.estimators_[step].predict(...)`.
- **Trampa 1:** el error dentro de la muestra de un recursivo es solo a un paso. Compáralo con el paso 1 de validación, no con la media de los 7.
- **Trampa 2:** si el forecaster tiene `transformer_y` o `differentiation`, `X` e `y` salen transformados. Compara en esa escala o deshaz la transformación.
- **Extra que luce:** una curva de validación (MAE de train y de validación frente a un hiperparámetro, como `max_depth` o `alpha`) a partir del grid search.

### 2. Comparación final: `cargar_resultados()`

- Recorre `cte.ruta_resultados.glob("*.csv")` sin los `_folds`, junta todo con `pd.concat` y ordena por MAE.
- `guardar_resultados` no guarda el error por paso. Añádele ese argumento para poder dibujar las curvas de todos en un solo gráfico.

### 3. Tests estadísticos (apartado 7)

- **Wilcoxon:** `scipy.stats.wilcoxon(folds_a["MAE"], folds_b["MAE"])`. Está emparejado por fold (52 semanas), así que los dos modelos deben haber usado los mismos folds. Si comparas muchos pares, corrige con Holm.
- **Diebold-Mariano:** más propio de series temporales. Para cada paso h, filtra `step == h` en las predicciones de un origen por día y calcula `d = |e_A| − |e_B|`. El estadístico es `mean(d) / sqrt(var_HAC / n)`. La varianza debe incluir las autocovarianzas hasta el retardo h−1, porque los errores a h pasos de orígenes consecutivos se solapan. Añade la corrección de Harvey-Leybourne-Newbold y saca el p-valor de una t con n−1 grados de libertad. Son unas 15 líneas de numpy.
- **Lo que necesitas antes:** `evaluar_horizonte` solo devuelve los MAE. Haz que devuelva también las predicciones y actualiza la celda del notebook que la llama.

### 4. Error por tipo de día

- Añade a las predicciones el día de la semana, el mes y si es festivo, y agrupa con `groupby` para sacar el MAE de cada grupo.
- **Festivos:** `uv add holidays` y `holidays.Spain(years=[2021, 2022, 2023])`. Solo trae los nacionales, y eso es una limitación que conviene anotar. Pon la lista en común con quien haga las variables de calendario.
- Usa las predicciones de `crear_cv`, que no se solapan. Si usas las de un origen por día, agrupa además por `step`.

### 5. Intervalos calibrados

- En skforecast 0.27, mira en la documentación:
  - `set_out_sample_residuals(y_true, y_pred)`;
  - `use_in_sample_residuals=False`;
  - `interval_method="conformal"`;
  - `use_binned_residuals`.
- **Trampa:** si calibras con los residuos de la validación y mides la cobertura en esa misma validación, el resultado sale optimista. Calibra con la primera mitad de 2022 y mide en la segunda, o mide directamente en el test.

Mi recomendación es empezar por el sobreajuste (lo exige el `AGENTS.md`) y por `cargar_resultados` (lo necesita todo el grupo). El resto puede ir después.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---
