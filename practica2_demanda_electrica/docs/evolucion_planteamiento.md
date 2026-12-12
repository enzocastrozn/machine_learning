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

## 5. Calidad de los datos y tabla diaria común (3 de diciembre)

El análisis está en `src/calidad_datos.ipynb`, y lo que afecta a todos, en `src/utils/series.py`. Todos partimos de la misma tabla, `series.tabla_diaria()`, que se reconstruye desde los dos CSV originales sin guardar ningún fichero intermedio.

- **Demanda diaria:** la media de las 24 horas (MW). Mantiene la unidad del enunciado. La suma (MWh) cambia un ±4 % artificial en los días de 23 y 25 horas, el doble de lo que se separa un domingo normal de los de una semana antes y una después.
- **Horas sin demanda real** (6 días, dos por año, de 04:00 a 20:00): se rellenan con la `demanda_prevista` de esa hora. El 22-5-2021, que tampoco tiene prevista, se rellena con la misma hora de la semana anterior, escalada con las horas que sí tienen dato ese día (`rellenar_demanda_real()`). Se eligió con una simulación: en 697 días completos de 2021-2022 se borraron esas horas y se comparó la media del día con la verdadera. La prevista se equivoca 34 MW (0,12 %) y el cociente con la semana anterior, 366 MW (1,3 %). El relleno va en la tabla común, antes de partir, porque no aprende nada de los datos y solo usa información de ese día o de días anteriores.
- **Días incompletos de las demás columnas:** quedan nulos en la tabla diaria (`a_diario()`), porque una media de pocas horas parece real y está sesgada. Afecta a 6 días de `demanda_prevista` y `demanda_programada`.
- **Agregación:** la media del día para todas las variables horarias, que son medias de cada hora (MW o €/MWh). La generación ya viene por días.
- **Columnas:** `gen_fuel_gas` sale de la tabla, porque está vacía. `pvpc` se queda en la tabla, nula hasta el 1-6-2021, pero no entra en los modelos: usarla obligaría a perder 5 de los 12 meses del primer entrenamiento, y el spot está completo.
- **Valores raros:** el precio 0 y la generación neta negativa se dejan, porque son valores reales.
- **Momento de predicción:** al terminar el día t, con todas sus horas medidas. Es la lectura directa del enunciado y el esquema de la evaluación común (sección 3).
- **Qué se conoce en t:** el calendario se conoce para los 7 días y entra como exógena con su valor del día que se predice. Lo demás se conoce como mucho hasta t (los precios, hasta t+1). Como serie de un multivariante entra con sus propios *lags*, sin desplazarla. Como exógena de un recursivo o un directo hay que desplazarla 7 días (`shift(7)`), porque skforecast usa el valor de la exógena del día que se predice.
- **Variables candidatas para `select_features`:** los retardos de la demanda real, el calendario, `precio_spot` y la generación (el total o las tecnologías, no las dos). La prevista y la programada quedan fuera: tienen correlación 1,00 con la demanda del mismo día, y con cualquier retardo no añaden nada a los de la demanda real. La selección automática decide cuáles se quedan, y la hace cada uno en el notebook de su modelo, con su regresor, porque cada modelo puede aprovechar variables distintas.

## 6. Modelo Ridge (4 de diciembre)

El análisis está en `src/ridge.ipynb`, con el *backtesting* común (52 folds de 7 días sobre 2022). El calendario sale de la función común `series.calendario()`: con `one_hot=True`, el día de la semana y el mes van en columnas 0/1, que es lo que necesita un modelo lineal; con `one_hot=False`, como números, que les basta a los árboles.

- **Modelo elegido:** Ridge recursivo, una semana de retardos (7), calendario completo (día de la semana y mes en *one-hot*, y festivo) y `alpha` = 10, con la serie y las exógenas escaladas dentro del forecaster. En validación da un MAE de 857,5 MW, un MAPE del 3,1 % y un MASE de 0,68: un 36 % menos de error que el naïve estacional (1.334 MW).
- **Grupos de variables:** solo con retardos, Ridge apenas mejora al naïve estacional. El calendario es lo que marca la diferencia: con él, el modelo gana al naïve estacional de forma consistente (Wilcoxon por folds, p de Holm = 0,0001).
- **Estrategia:** recursiva. Con calendario, la directa no se distingue (p = 0,32) y son siete modelos en vez de uno.
- **Multivariante** (`ForecasterDirectMultiVariate` con el precio y la generación total, un retardo cada una): no mejora al directo con calendario (p = 0,22). Con estos datos, las otras series no añaden nada a los retardos y al calendario.
- **Selección automática** (`select_features` con `RFECV`, sobre 2021): quita 10 de los 12 meses y empeora el *backtesting* (1.002 frente a 857,5 MW). Se usa el calendario completo.
- **Ajuste:** retardos y `alpha` a la vez, con el mismo *backtesting*. `alpha` apenas influye entre 0,01 y 10, y desde 100 el modelo se queda corto.
- **Sobreajuste:** no hay. A un día vista, el error de validación es 1,1 veces el de train. El error crece de 511 MW a un día vista a 1.044 MW a siete días.
- **Sesgo:** con calendario, el modelo predice de más (ME de unos −340 MW). Una explicación posible es que la demanda media bajó de 29.437 MW en 2021 a 28.671 MW en 2022. `differentiation=1` lo quita (ME de −17 MW), pero sube el error a 1.087 MW.

## 7. Modelo LightGBM (5 de diciembre)

El análisis está en `src/modelos_rodrigo.ipynb`, con el *backtesting* común (52 folds de 7 días sobre 2022). El día de la semana y el mes los calcula skforecast a partir del índice (`CalendarFeatures`, como números, que les bastan a los árboles), y el festivo entra como exógena con la lista común (`evaluacion.festivos()`).

- **Modelo elegido:** LightGBM recursivo con `differentiation=1`, 14 retardos, calendario y festivo, 600 árboles, 5 hojas, tasa de aprendizaje 0,1 y 2 días por hoja como mínimo. En validación da un MAE de 860,1 MW, un MAPE del 3,0 % y un MASE de 0,68: un 36 % menos de error que el naïve estacional (1.334 MW). El directo ajustado se queda en 919 MW y el multivariante en 976 MW. Los tres mejoran al naïve estacional de forma significativa (p de Holm < 0,01), pero entre ellos no hay diferencias significativas (p de Holm entre 0,32 y 0,66).
- **Diferenciación:** es lo que más mejora. Sin diferenciar, el recursivo por defecto (1.402 MW) no llega al naïve estacional, y con `differentiation=1`, que modela el cambio respecto al día anterior, baja a 1.144 MW (el directo, a 1.103 MW). El motivo habitual (un árbol no puede predecir valores fuera del rango que vio al entrenar) aquí casi no influye: solo 3 de los 364 días de 2022 quedan fuera, y el sesgo del recursivo sin diferenciar es de −33 MW. Lo que más mejora es la forma de la semana, porque el modelo parte del último valor real y solo aprende el cambio de cada día: sin contar el error medio de cada semana, el recursivo baja de 998 a 771 MW.
- **Grupos de variables:** el calendario es el que más aporta (el directo baja de 1.126 a 1.032 MW y el recursivo de 1.178 a 1.037 MW). El precio y la generación total desplazados 7 días (`shift(7)`) empeoran los dos: con una semana de retraso dicen poco del día que se predice.
- **Festivo y `min_child_samples`:** con 20 días por hoja (el valor por defecto), el festivo no cambia nada, porque en el train solo hay 17 festivos y ninguna hoja puede aislarlos. Con 5 días por hoja, el MAE del directo baja de 990 a 930 MW y el error en los festivos, de 3.265 a 1.910 MW. Por eso la rejilla prueba valores pequeños.
- **Medias móviles:** con la serie diferenciada, la media de 7 días es la de los cambios, es decir, la suma de los 7 retardos entre 7, y no aporta nada nuevo. Empeoran los dos modelos (el recursivo de 979 a 1.000 MW y el directo de 930 a 944 MW).
- **Selección automática** (`select_features` con `RFECV`): en el recursivo no elimina ninguna variable. En el directo solo quita el festivo, y el MAE empeora de 997 a 1.060 MW. Se rechaza.
- **Ajuste:** retardos (7, 14 y 28) e hiperparámetros a la vez, con el mismo *backtesting*. La complejidad se controla con `num_leaves` y no con `max_depth`, porque LightGBM hace crecer el árbol por la hoja que más reduce el error. `min_child_samples` es el que más influye. Casi todos los mejores valores quedaban en un borde de la rejilla, así que se amplió en esa dirección: el recursivo bajó de 896 a 860 MW y el directo no mejoró.
- **Búsqueda bayesiana** (40 combinaciones con optuna, en el directo): no mejora la rejilla (925 frente a 919 MW) y llega a una combinación muy distinta con casi el mismo error. Afinar más los hiperparámetros no es lo que va a bajar el error.
- **Multivariante** (`ForecasterDirectMultiVariate` con el precio y la generación total, 2 retardos de cada una): no mejora al directo univariante (976 frente a 919 MW). Elige 20 días por hoja, así que no puede usar el festivo, y en los festivos se equivoca casi como el naïve estacional.
- **Error por paso:** en el recursivo, el MASE crece de 0,40 a t+1 a 0,92 a t+7. La estrategia recursiva no acumula más error que la directa: a partir de t+3 se equivoca menos. La diferencia es significativa a t+6 y t+7 (Diebold-Mariano, p = 0,01), pero deja de serlo con la corrección de Holm (p = 0,07 y 0,08). Con la serie diferenciada, el directo también acumula error: cada modelo predice el cambio de su día, y skforecast suma los cambios.
- **Sobreajuste:** el error de train es mucho menor que el de validación (en el recursivo, 121 frente a 508 MW a un día vista), pero en la curva de validación el error de validación cambia poco (508–542 MW), así que el sobreajuste apenas lo perjudica.
- **Importancia de las variables** (por ganancia): el día de la semana es el 77–86 % de la ganancia de cada modelo. Después vienen los retardos más recientes y el festivo.
- **Tipo de día:** los festivos siguen siendo los días peor predichos (1.605 MW en el recursivo, frente a 843 MW del resto). El error por día de la semana se mide con un origen por día, porque los folds semanales empiezan en sábado y cada día caería siempre en el mismo paso: con ellos parecía que el viernes era el peor día y que el fin de semana tenía la mitad de error, pero era porque el sábado siempre era t+1 y el viernes t+7. Con un origen por día, el lunes es el peor en los tres modelos (1.035–1.230 MW), y entre los demás días hay menos diferencia.

## 8. Modelo SVR (10 de diciembre)

El análisis está en `src/svr.ipynb`, con el *backtesting* común (52 folds de 7 días sobre 2022). Usa el kernel RBF, que compara días por su distancia, así que el escalado es obligatorio: la serie y las exógenas se escalan con `StandardScaler` dentro del forecaster. El calendario va en columnas 0/1 (`one_hot=True`), porque con números el domingo quedaría lejos del lunes solo por cómo se numeran los días.

- **Modelo elegido:** SVR recursivo, dos semanas de retardos (14), calendario completo, `C` = 100, `epsilon` = 0,1 y `gamma` = 0,001. En validación da un MAE de 826,0 MW, un MAPE del 3,0 % y un MASE de 0,66: un 38 % menos de error que el naïve estacional (1.334 MW).
- **Grupos de variables:** solo con retardos, el recursivo apenas mejora al naïve estacional (1.269 MW). Con el calendario baja a 945 MW y lo mejora de forma significativa (p de Holm = 0,001).
- **Estrategia:** recursiva. Con calendario, la directa no se distingue (957 MW, p = 0,50) y son siete modelos en vez de uno.
- **Multivariante** (`ForecasterDirectMultiVariate` con el precio y la generación total, un retardo cada una, sin ajustar): 1.022 MW, peor que el directo con las mismas opciones (p de Holm = 0,01).
- **Selección automática** (`select_features` con `SequentialFeatureSelector`, sobre 2021): se queda con los retardos 1, 3, 7 y 8 y, del calendario, solo con el lunes, el sábado y el domingo. Con ese calendario, el mejor MAE es de 956 MW, frente a 826 MW con el completo. Se rechaza.
- **Ajuste:** retardos, `C`, `epsilon` y `gamma` a la vez, con el mismo *backtesting*. Los primeros mejores valores de `C` y `gamma` quedaban en el borde de la rejilla, así que se amplió hasta que quedaron dentro.
- **Retardos:** 14 era el máximo de la rejilla, así que se probaron también 21, que no mejoran (841 MW). Frente a 7 (852 MW), la ventaja de 14 no es significativa (p de Holm = 1,0). Se eligen por tener el menor error en los 7 pasos y menos sesgo (ME de −206 MW, frente a −352).
- **Sobreajuste:** poco. A un día vista, el error de validación (486 MW) es 1,3 veces el de train (378 MW). En la curva de validación, el mínimo está en `C` = 100; con 1.000, el error de train sigue bajando y el de validación sube.
- **Error por paso:** crece de 486 MW a un día vista a 1.023 MW a siete días. El mayor salto es de t+1 a t+2, el primer paso que usa una predicción como entrada.
- **Sesgo:** predice de más, como Ridge. `differentiation=1` lo reduce (ME de 93 MW), pero sube el error a 1.044 MW.

## 9. Comparación final y test (10 de diciembre)

El análisis está en `src/comparacion_modelos.ipynb`, que lee los CSV de `resultados/`.

**Elección del modelo, solo con la validación:**

| Modelo | MAE (MW) | MASE | ME (MW) | Desviación del MAE entre folds (MW) | MAE a t+7 (MW) | Validación / train a t+1 |
|---|---|---|---|---|---|---|
| **SVR** | **826** | **0,66** | −206 | 648 | **1.023** | 1,3 |
| Ridge | 858 | 0,68 | −336 | 720 | 1.044 | **1,1** |
| LightGBM recursivo | 860 | 0,68 | **−34** | **585** | 1.165 | 4,2 |
| Naïve estacional | 1.334 | 1,06 | −27 | 929 | 1.329 | – |

- **Los tres mejoran al naïve estacional** de forma significativa (Wilcoxon por folds, p de Holm ≤ 0,0001), pero **entre ellos no se distinguen** (p de Holm = 1,0 en las tres parejas).
- **Modelo final: el SVR.** Como el error no basta para decidir, se elige por ser el mejor en las métricas principales (MAE, RMSE, MAPE y MASE) y el mejor a 1 y a 7 días vista, con un sesgo moderado, poco sobreajuste y un coste bajo, sin ser el más complejo. Ridge es la alternativa si se prima la interpretabilidad.
- **La elección se cerró antes de ver el test.** Al test van también Ridge y LightGBM, para comprobar si el empate se mantiene, no para cambiar de modelo.

**Test (2023), una sola vez:** un origen por día y reentrenamiento cada 7. El error de validación de esta tabla usa el mismo esquema, así que no coincide con el de los folds semanales de la anterior.

| Modelo | MAE validación (MW) | MAE test (MW) | Test / validación | MAPE (%) | MASE | ME (MW) |
|---|---|---|---|---|---|---|
| **SVR** | 839 | **866** | **1,03** | **3,15** | **0,69** | −161 |
| Ridge | 850 | 936 | 1,10 | 3,41 | 0,74 | −313 |
| LightGBM recursivo | 922 | 1.068 | 1,16 | 3,80 | 0,85 | 195 |
| Naïve estacional | 1.326 | 1.376 | 1,04 | 4,94 | 1,09 | 41 |

- **El SVR se confirma:** es el mejor en los 7 pasos, con un 37 % menos de error que el naïve estacional, y solo empeora un 3 % respecto a la validación.
- **Diferencias por paso** (Diebold-Mariano): sin corregir, el SVR gana al naïve estacional y a LightGBM en los 7 pasos, y a Ridge en los 3 primeros. Con la corrección de Holm se mantiene la ventaja sobre el naïve estacional en todos, sobre LightGBM de t+5 a t+7 y sobre Ridge en t+1 y t+2.
- **LightGBM es el que más empeora,** sobre todo a varios días vista: un 4 % a t+1 (de 508 a 527 MW) y un 25 % a t+7 (de 1.165 a 1.455 MW). Su sobreajuste (4,2) no lo explica, porque se mide a un día vista. Encaja con que, al estar diferenciado, va sumando los cambios que predice.
- **Dónde falla el SVR:** en los festivos se equivoca 1.509 MW, frente a 849 MW el resto de días. Entre semana, el peor día es el lunes (964 MW).

## Decisiones pendientes

No queda ninguna. Las dos últimas se cerraron así:

- **Ciclo estacional:** es de 7 días. El EDA (`src/eda.ipynb`) lo confirma: la ACF tiene picos en los múltiplos de 7. Es el `periodo_estacional` de `constantes.py`, que usan el naïve estacional y el MASE.
- **Modelos multivariantes,** obligatorios según se aclaró en clase: cada miembro incluye la versión multivariante de su modelo (`ForecasterDirectMultiVariate`, solo estrategia directa), con 1 retardo de las otras series en Ridge y en el SVR y con 2 en LightGBM. En los tres casos da más error que el univariante elegido (953, 1.022 y 976 MW, frente a 858, 826 y 860 MW).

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
| La suma del día (MWh) como demanda diaria | No | Cambia un ±4 % artificial en los días de cambio de hora | Sección 5 |
| No rellenar las horas sin demanda real (media de las 7 horas que quedan) o interpolarlas | No | Se quedan cortas en 1.887 y 1.363 MW de media: son horas de noche, y una recta no ve el pico del día | Sección 5 |
| Rellenar con la semana anterior sin escalar, con el cociente del día anterior, con la programada o con la prevista corregida | No | Se equivocan más que la prevista en la simulación: de 38 a 1.262 MW, frente a 34 MW | Sección 5 |
| Rellenar con la media de los días vecinos | No | Usa días posteriores, que no se conocen en t | Sección 5 |
| Media del día con las horas que haya | No | Da un valor sesgado que parece real | Sección 5 |
| Rellenar `pvpc` antes de junio de 2021 o usarla en los modelos | No | La serie no existía; usarla haría perder 5 meses del primer entrenamiento | Sección 5 |
| Corregir el precio 0 y la generación negativa | No | Son valores reales | Sección 5 |
| Prevista y programada como variables | No | No se conocen para todo el horizonte, y con retardo repiten la demanda real | Sección 5 |
| Predecir durante el día t | No | El día t estaría a medias y habría que partir de t−1, con un día menos de información | Sección 5 |
| Desplazar 7 días también las series del multivariante | No | Sus *lags* ya solo usan valores hasta t: se perdería la información de los 7 días más recientes | Sección 5 |
| Ridge solo con retardos | No | Apenas mejora al naïve estacional: el calendario es lo que marca la diferencia | Sección 6 |
| Ridge directo | No | Con calendario no se distingue del recursivo (p = 0,32) y son siete modelos en vez de uno | Sección 6 |
| Ridge multivariante con precio y generación | No | No mejora al directo con calendario (p = 0,22) | Sección 6 |
| Calendario seleccionado con `RFECV` | No | Quita 10 de los 12 meses y empeora el *backtesting* (1.002 frente a 857,5 MW) | Sección 6 |
| Más retardos (2 semanas o los seleccionados) | No | Empeoran a unos 903 MW, frente a 857,5 MW con una semana | Sección 6 |
| `alpha` de 100 o más | No | Penaliza tanto que el modelo se queda corto: el error de train y el de validación suben juntos | Sección 6 |
| Ridge con `differentiation=1` | No | Quita el sesgo, pero el error sube a 1.087 MW, sobre todo a varios días vista (1.354 MW a t+7) | Sección 6 |
| Ridge con media móvil de 7 días | No | Da lo mismo (858 MW): para un modelo lineal, es una combinación de los 7 retardos que ya tiene | Sección 6 |
| LightGBM sin diferenciar | No | Acierta peor la forma de la semana: el recursivo por defecto (1.402 MW) no llega al naïve estacional | Sección 7 |
| Precio y generación desplazados 7 días en los univariantes de LightGBM | No | Empeoran el recursivo y el directo: con una semana de retraso dicen poco del día que se predice | Sección 7 |
| `min_child_samples` = 20 (por defecto) en LightGBM | No | Con 17 festivos en el train, ninguna hoja puede aislarlos y el festivo no aporta nada | Sección 7 |
| LightGBM con medias móviles de 7 y 28 días | No | Con la serie diferenciada repiten la información de los retardos y empeoran los dos modelos | Sección 7 |
| Variables seleccionadas con `RFECV` en LightGBM | No | En el directo y el multivariante quitan el festivo y empeoran el *backtesting*; en el recursivo no quitan nada | Sección 7 |
| `max_depth` para controlar la complejidad de LightGBM | No | LightGBM crece por hojas, así que `num_leaves` controla mejor el tamaño del árbol | Sección 7 |
| Combinación de la búsqueda bayesiana | No | No mejora la rejilla (925 frente a 919 MW en el directo) | Sección 7 |
| LightGBM multivariante con precio y generación | No | No mejora al directo univariante (976 frente a 919 MW) y no puede usar el festivo | Sección 7 |
| LightGBM directo | No | No se distingue del recursivo (p de Holm = 0,32), tiene más error y son siete modelos en vez de uno | Sección 7 |
| SVR sin escalar | No | El kernel mide distancias: los retardos (unos 28.000 MW) taparían al calendario (0 o 1) | Sección 8 |
| Kernel lineal o polinómico en el SVR | No | El lineal ya lo cubre Ridge; el polinómico tiene más hiperparámetros y extrapola peor. No se han probado | Sección 8 |
| SVR solo con retardos | No | El recursivo apenas mejora al naïve estacional (1.269 MW): el calendario es lo que marca la diferencia | Sección 8 |
| SVR directo | No | Con calendario no se distingue del recursivo (p = 0,50) y son siete modelos en vez de uno | Sección 8 |
| SVR multivariante con precio y generación | No | Empeora al directo con calendario (1.022 frente a 957 MW, p de Holm = 0,01) | Sección 8 |
| Calendario seleccionado con `SequentialFeatureSelector` | No | Quita los meses y el festivo y empeora el *backtesting* (956 frente a 826 MW) | Sección 8 |
| SVR con 7, 21 o los retardos seleccionados | No | Dan más error que 14 (852, 841 y 845 MW, frente a 826 MW), aunque la diferencia de 7 y 21 con 14 no es significativa | Sección 8 |
| SVR con `differentiation=1` | No | Reduce el sesgo, pero el error sube a 1.044 MW, sobre todo a varios días vista (1.285 MW a t+7) | Sección 8 |
| SVR con media móvil de 7 días | No | Da lo mismo (826 MW): con dos semanas de retardos ya recoge el nivel de la última semana | Sección 8 |
| Ridge como modelo final | No | Mayor sesgo (−336 MW) y algo más de error en validación, aunque sin diferencia significativa; es la alternativa si se prima la interpretabilidad | Sección 9 |
| LightGBM como modelo final | No | Es el más complejo, el que más sobreajusta (4,2) y el peor de los tres a 7 días vista, aunque tiene el menor sesgo | Sección 9 |
