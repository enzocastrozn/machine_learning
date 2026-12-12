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

## 2026-12-08 01:32:53 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** e6fec7ef

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/utils/constantes.py in the IDE. This may or may not be related to the current task.</ide_opened_file>
explicame la diferencia entre explicame la diferencia entre recursiva, directa, hibrida, miso, mimo, dirmo
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Todas responden a lo mismo: **si un modelo normal predice un solo valor, ¿cómo predigo 7 días?** Se diferencian en cuántos modelos entrenas, cuántos valores devuelve cada uno y si reutilizas tus propias predicciones.

**MISO no es una estrategia más**, sino un tipo de modelo: varias entradas (los lags) y **una** salida. La recursiva, la directa y la híbrida usan modelos MISO; MIMO y DIRMO usan modelos con **varias** salidas.

| Estrategia | Modelos (h = 7) | Salidas por modelo | ¿Usa sus predicciones como entrada? |
|---|---|---|---|
| **Recursiva** | 1 | 1 | Sí |
| **Directa** | 7 | 1 | No |
| **Híbrida (DirRec)** | 7 | 1 | Sí |
| **MIMO** | 1 | 7 | No |
| **DIRMO** | h/s | s | No |

## Con un ejemplo
Hoy es domingo (t) y quieres predecir de lunes a domingo.

- **Recursiva:** un único modelo que predice «mañana». Predices el lunes, lo metes como si fuera un dato real para predecir el martes, y así sucesivamente.
  - A favor: es simple y barata.
  - En contra: **el error se acumula**; si fallas el lunes, arrastras el fallo.
- **Directa:** un modelo para el lunes, otro para el martes... Todos parten solo de datos reales hasta hoy.
  - A favor: no acumula error.
  - En contra: entrenas 7 modelos, que además son independientes e ignoran la relación entre los días predichos.
- **Híbrida (DirRec):** 7 modelos, pero cada uno recibe también las predicciones de los anteriores. El del miércoles usa los datos reales más lo predicho para lunes y martes.
  - A favor: cada modelo decide si esas predicciones le sirven.
  - En contra: cada vez hay más entradas, y el error aún puede acumularse, aunque en general menos que en la recursiva.
- **MIMO:** un modelo que devuelve la semana entera de golpe, `[lunes, ..., domingo]`.
  - A favor: no acumula error y tiene en cuenta la dependencia entre días.
  - En contra: es menos flexible, porque un solo modelo debe servir para todos los pasos.
- **DIRMO:** divide el horizonte en bloques de tamaño `s`, con un modelo MIMO por bloque. Con h = 6 y s = 3, uno predice los días 1 a 3 y otro los días 4 a 6.
  - Es un punto intermedio: **s = 1 es la directa y s = h es MIMO**.
  - Como 7 es primo, en vuestro caso no hay bloques iguales intermedios.

## En vuestra práctica
- **Recursiva:** `ForecasterRecursive`.
- **Directa:** `ForecasterDirect`, y también `ForecasterDirectMultiVariate` para el multivariante.
- **Tu modelo:** el `SVR` de scikit-learn solo tiene una salida, así que no puede hacer MIMO de forma nativa. k-NN sí admite varias salidas.
- **Lo que ya visteis con Ridge:** con calendario, la recursiva y la directa no se distinguen (p = 0,32), y elegisteis la recursiva porque es un modelo en vez de siete. Con SVR tienes que volver a compararlas, porque el resultado puede cambiar.

**No confundas** «multivariante» con «salida múltiple»: multivariante es usar **otras series como entrada** (precio, generación), y MIMO es predecir **varios días a la vez**. `ForecasterDirectMultiVariate` es multivariante, pero sigue siendo MISO.

**Para la entrevista:** «La recursiva usa un modelo y acumula error; la directa usa uno por paso y no lo acumula, pero trata los días como independientes; la híbrida combina ambas; MIMO predice todo el horizonte de una vez y DIRMO lo hace por bloques».

Está en las diapositivas 73 a 79 de [TimeSeriesForecasting_handout.pdf](practica2_demanda_electrica/clases/TimeSeriesForecasting_handout.pdf).
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 03:53:50 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/clases/1_AnalisisSeriesTemporales.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
COMO HAGO PARA QUE FUNCIONE EL DE 'H'?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Para que funcione `freq='h'`, en minúscula, **el índice tiene que ser de fechas**. Lo más probable es que te falte ejecutar la conversión de `fecha_hora`. No he podido ver tu error porque las celdas nuevas no están guardadas, pero este bloque completo lo he probado y funciona:

```python
# 1. Leer el CSV de nuevo, para partir de cero
horario = pd.read_csv("../data/ree_horario.csv")

# 2. Pasar el texto a fecha, en hora peninsular, y ponerla como índice
horario["fecha_hora"] = (pd.to_datetime(horario["fecha_hora"], utc=True)
                           .dt.tz_convert("Europe/Madrid"))
horario = horario.set_index("fecha_hora").sort_index()

# 3. Solo 2021 y 2022 (2023 es el test)
horario = horario.loc[horario.index < "2023-01-01"]

# 4. Buscar huecos en el índice
fechas_esperadas = pd.date_range(start=horario.index.min(), end=horario.index.max(), freq='h')
fechas_perdidas = fechas_esperadas.difference(horario.index)
print(f'Número de horas faltantes: {len(fechas_perdidas)}')
fechas_perdidas
```

El resultado correcto es **0** y un `DatetimeIndex([], ...)` vacío. **No es un fallo**: significa que no falta ninguna hora.

## Si te sale otra cosa

| Lo que ves | Causa | Solución |
|---|---|---|
| 1 hora faltante, de **1970** | El índice son números (0, 1, 2…) | Ejecuta el paso 2 |
| **26.280** horas faltantes | El índice es texto | Ejecuta el paso 2 |
| `FutureWarning: 'H' is deprecated` | Has puesto `'H'` en mayúscula | Usa `'h'` |
| `KeyError: 'fecha_hora'` | Has ejecutado el paso 2 dos veces y la columna ya es el índice | Ejecuta el bloque desde el paso 1 |
| `NameError: 'horario'` o `'pd'` | Falta ejecutar una celda anterior o estás en el notebook de clase | Ejecuta los imports en `eda.ipynb` |

Para comprobar el índice:

```python
horario.index.dtype    # debe salir: datetime64[ns, Europe/Madrid]
```

Si sigue fallando, pégame el mensaje de error completo o guarda el notebook con Ctrl+S y lo miro.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 04:06:42 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/clases/1_AnalisisSeriesTemporales.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
que otro range hay?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Entiendo que preguntas por los valores de `freq` en `pd.date_range`. Estos son los más útiles:

| `freq` | Genera una fecha cada… |
|---|---|
| `'min'` | minuto (`'15min'`: cada 15 minutos) |
| `'h'` | **hora** (`'6h'`: cada 6 horas) |
| `'D'` | **día** (`'7D'`: cada 7 días) |
| `'B'` | día laborable, de lunes a viernes (no quita los festivos) |
| `'W'` | semana, en domingo (`'W-MON'`: en lunes) |
| `'MS'` / `'ME'` | mes, el primer / último día |
| `'QS'` / `'QE'` | trimestre, el primer / último día |
| `'YS'` / `'YE'` | año, el primer / último día |

**Para buscar huecos no se elige libremente: debe coincidir con la frecuencia de tus datos.**

- `ree_horario.csv`: `'h'`
- `ree_generacion_diaria.csv`: `'D'`

Con otra frecuencia, la comprobación no sirve en `horario`:

- **Más gruesa (`'D'`, `'B'`):** solo comprueba las 00:00 de cada día, así que no vería si faltan las demás horas.
- **Más fina (`'min'`):** te marcaría como perdidos 59 minutos de cada hora, aunque nunca se midieron.

Cambiar la frecuencia tampoco hará que aparezcan huecos reales: con `'h'` ya has comprobado que no falta ninguna hora.

Las demás te servirán más adelante para **agrupar** con `resample`. Por ejemplo, una vez tratados los nulos:

```python
demanda_diaria = horario["demanda_real"].resample("D").mean()     # media de cada día
demanda_mensual = horario["demanda_real"].resample("MS").mean()   # media de cada mes
```
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 04:18:23 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
vale, ahora quiero evaluar un grafico para cada serie, cuando falte algun dato en el grafico, marcalo
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Esta celda dibuja una gráfica por columna de `horario` y marca en rojo los días con datos faltantes. La he probado con tus datos, con `fecha_hora` ya como índice y los tres años cargados:

```python
# Cada serie con su unidad, para rotular el eje
unidades = {"demanda_real": "MW", "demanda_prevista": "MW", "demanda_programada": "MW",
            "precio_spot": "€/MWh", "pvpc": "€/MWh"}

fig, axs = plt.subplots(len(unidades), 1, figsize=(15, 18), sharex=True)

for ax, (columna, unidad) in zip(axs, unidades.items()):
    serie = horario[columna]

    # Los valores se dibujan solo hasta 2022: 2023 es el test
    visible = serie[serie.index < "2023-01-01"]
    ax.plot(visible.index, visible, color="tab:blue", linewidth=0.5)

    # Horas sin dato (los tres años) y días a los que pertenecen
    horas_nulas = serie[serie.isna()].index
    dias_nulos = horas_nulas.normalize().unique()

    # Una línea vertical por día; la etiqueta solo en la primera, para no repetir la leyenda
    for i, dia in enumerate(dias_nulos):
        ax.axvline(dia, color="tab:red", linewidth=1.5, alpha=0.7,
                   label="Día con datos faltantes" if i == 0 else None)

    ax.set_title(f"{columna}: {len(horas_nulas)} horas sin dato en {len(dias_nulos)} días")
    ax.set_ylabel(unidad)
    if len(dias_nulos) > 0:
        ax.legend(loc="upper right")

axs[-1].set_xlabel("Fecha")
fig.tight_layout()
plt.show()
```

**Por qué líneas verticales:** un dato faltante no tiene altura, así que no se puede dibujar como punto. Además, un hueco de 17 horas no se aprecia en una gráfica de tres años.

**En 2023 verás las marcas rojas, pero no la curva.** Así localizas todos los huecos sin mirar cómo se comporta la demanda en el test.

## Qué se ve

| Serie | Días con huecos |
|---|---|
| `demanda_real` | 22/05/2021, 07/11/2021, 27/07/2022, 13/12/2022, 18/04/2023 y 05/11/2023 |
| `demanda_prevista` y `demanda_programada` | 22/05/2021, 06/03/2022, 29/06/2022, 19/12/2022, 12/04/2023 y 03/10/2023 |
| `precio_spot` | Ninguno |
| `pvpc` | Del 01/01/2021 al 31/05/2021 (151 días seguidos) |

- **Los huecos de las demandas son puntuales**, mientras que el de `pvpc` es un bloque de cinco meses al principio.
- **`demanda_real` y `demanda_prevista` solo coinciden el 22/05/2021.** En los otros 5 días sin demanda real sí tienes la prevista de REE, que puede servirte para rellenarla.

El fichero de generación no está en la gráfica: ahí solo tiene nulos `gen_fuel_gas`, que está casi vacía.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 07:31:53 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
muestrame en esos trozos faltantes como se ve la demanda_prevista
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Esta celda añade `demanda_prevista` en naranja discontinuo a los mismos 6 días. La he probado con tus datos:

```python
# Las dos demandas, sin zona horaria para que el eje muestre la hora local
demandas = horario[["demanda_real", "demanda_prevista"]].tz_localize(None)

# Horas sin demanda_real y los 6 días a los que pertenecen
horas_nulas = demandas[demandas["demanda_real"].isna()].index
dias_nulos = horas_nulas.normalize().unique()

fig, axs = plt.subplots(3, 2, figsize=(16, 12), sharey=True)

for ax, dia in zip(axs.flatten(), dias_nulos):
    # Trozo de 3 días: el anterior, el del hueco y el siguiente
    inicio = dia - pd.Timedelta(days=1)
    fin = dia + pd.Timedelta(days=2)
    trozo = demandas[(demandas.index >= inicio) & (demandas.index < fin)]

    ax.plot(trozo["demanda_prevista"], color="tab:orange", linewidth=2, linestyle="--", label="demanda_prevista")
    ax.plot(trozo["demanda_real"], color="tab:blue", linewidth=2, label="demanda_real")

    # Sombrear las horas sin demanda_real
    nulas = horas_nulas[horas_nulas.normalize() == dia]
    ax.axvspan(nulas.min(), nulas.max(), color="tab:red", alpha=0.15, label="Sin demanda_real")

    # En cuántas de esas horas sí hay demanda_prevista
    con_prevista = demandas.loc[nulas, "demanda_prevista"].notna().sum()
    ax.set_title(f"{dia:%d/%m/%Y}: hay prevista en {con_prevista} de las {len(nulas)} horas sin dato")
    ax.set_ylabel("MW")
    ax.tick_params(axis="x", rotation=30)

# Una sola leyenda para toda la figura
handles, labels = axs[0, 0].get_legend_handles_labels()
fig.legend(handles, labels, loc="upper center", ncol=3)
fig.tight_layout(rect=(0, 0, 1, 0.96))      # deja sitio arriba para la leyenda
plt.show()
```

## Qué se ve
- **En 5 de los 6 días, la prevista cubre las 17 horas** y enlaza bien con la demanda real a ambos lados del hueco.
- **El 22/05/2021 no hay prevista** en ninguna de las 17 horas. `demanda_programada` tampoco sirve, porque falta en las mismas horas.
- **Donde existen las dos, casi se superponen.**

## Comprobarlo con números
Que se parezcan a simple vista no basta para justificar el relleno. Mide la diferencia en las horas en que tienes las dos:

```python
# Solo 2021 y 2022, en las horas en que existen las dos
antes = horario[horario.index < "2023-01-01"]
error = (antes["demanda_real"] - antes["demanda_prevista"]).abs()

print(f"Error medio: {error.mean():.0f} MW")                                      # 135
print(f"Error medio (%): {(error / antes['demanda_real']).mean() * 100:.2f} %")   # 0.47
```

La prevista se desvía de media **135 MW, un 0,47 %**, así que es un buen sustituto para esas horas.

**Cuidado con la fuga de información:** esto justifica usar la prevista para *rellenar* horas pasadas, no como variable para predecir los 7 días siguientes. Un error tan bajo sugiere que REE la calcula con muy poca antelación, y el día t no tendrías la de t+1 a t+7.

Queda por decidir cómo rellenar el 22/05/2021. ¿Vemos cómo se parece ese sábado al de la semana anterior?
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 07:36:21 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
vale, puedo cubrir los datos de demanda real con los de demanda_prevista, pero en el dia 22/05/2021 como lo harias?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Usaría **la misma hora del sábado anterior (15/05/2021), ajustada al nivel del día 22**. Conserva la forma de un sábado, y el ajuste sale de las 7 horas del día 22 que sí tienes.

```python
# 1. Los otros 5 días: rellenar con la prevista de REE
demanda_rellena = horario["demanda_real"].fillna(horario["demanda_prevista"])
print(f"Horas que siguen sin dato: {demanda_rellena.isna().sum()}")      # 17, las del 22/05/2021

# 2. El día del hueco y el mismo día de la semana anterior
dia = demanda_rellena.loc["2021-05-22"].copy()
semana_antes = demanda_rellena.loc["2021-05-15"].copy()
semana_antes.index = dia.index           # mismas horas, para poder compararlas

# 3. Cuánto más alto va el día 22, según las 7 horas que sí tienen dato
con_dato = dia.notna()
escala = dia[con_dato].sum() / semana_antes[con_dato].sum()
print(f"Escala: {escala:.3f}")           # 1.012: un 1,2 % más

# 4. Rellenar solo las horas vacías
demanda_rellena.loc[dia.index] = dia.fillna(semana_antes * escala)
print(f"Horas sin dato al final: {demanda_rellena.isna().sum()}")        # 0
```

## Por qué este método
Oculté de 04:00 a 20:00 en los días de 2021 y 2022 que tienen los datos completos y medí el error de cada método en esas horas:

| Método | MAE, todos los días (708) | MAE, solo sábados (102) |
|---|---|---|
| Interpolación lineal | 2.541 MW | 1.591 MW |
| Semana anterior, sin ajustar | 1.451 MW | 1.173 MW |
| **Semana anterior, ajustada** | **681 MW** | **496 MW** |

- **La lineal es la peor**, porque borra la forma del día.
- **El ajuste reduce el error a menos de la mitad**, porque corrige si una semana tiene más demanda que la otra.
- **No usa días futuros**, solo el propio día 22 y el 15. Con la media entre el sábado anterior y el siguiente usarías información posterior.

**La limitación:** sigue siendo una estimación, con más error que la prevista de REE (135 MW de media). Por eso se usa solo donde no hay prevista.

Además, el resultado es **idéntico al de [series.py](practica2_demanda_electrica/src/utils/series.py)** en todas las horas. Tu EDA es independiente, pero analizas la misma serie que usan los modelos.

Para el markdown:

> Los huecos de `demanda_real` se rellenan con `demanda_prevista`, salvo el 22/05/2021, que tampoco la tiene. Ese día se usa la misma hora del sábado anterior, escalada con las 7 horas disponibles.

Con la serie completa, ya puedes pasarla a diaria:

```python
demanda_diaria = demanda_rellena.resample("D").mean()
```
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 07:39:10 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_selection>The user selected the lines 1 to 28 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb:
# Cada serie con su unidad, para rotular el eje
unidades = {"demanda_real": "MW", "demanda_prevista": "MW", "demanda_programada": "MW",
            "precio_spot": "€/MWh", "pvpc": "€/MWh"}

fig, axs = plt.subplots(len(unidades), 1, figsize=(15, 18), sharex=True)

for ax, (columna, unidad) in zip(axs, unidades.items()):
    serie = horario[columna]

    ax.plot(serie[serie.index], color="tab:blue", linewidth=0.5)

    # Horas sin dato (los tres años) y días a los que pertenecen
    horas_nulas = serie[serie.isna()].index
    dias_nulos = horas_nulas.normalize().unique()

    # Una línea vertical por día; la etiqueta solo en la primera, para no repetir la leyenda
    for i, dia in enumerate(dias_nulos):
        ax.axvline(dia, color="tab:red", linewidth=1.5, alpha=0.7,
                   label="Día con datos faltantes" if i == 0 else None)

    ax.set_title(f"{columna}: {len(horas_nulas)} horas sin dato en {len(dias_nulos)} días")
    ax.set_ylabel(unidad)
    if len(dias_nulos) > 0:
        ax.legend(loc="upper right")

axs[-1].set_xlabel("Fecha")
fig.tight_layout()
plt.show()

This may or may not be related to the current task.</ide_selection>


<pasted_content id="a6e9">
# Cada serie con su unidad, para rotular el eje
unidades = {"demanda_real": "MW", "demanda_prevista": "MW", "demanda_programada": "MW",
            "precio_spot": "€/MWh", "pvpc": "€/MWh"}

fig, axs = plt.subplots(len(unidades), 1, figsize=(15, 18), sharex=True)

for ax, (columna, unidad) in zip(axs, unidades.items()):
    serie = horario[columna]

    ax.plot(serie[serie.index], color="tab:blue", linewidth=0.5)

    # Horas sin dato (los tres años) y días a los que pertenecen
    horas_nulas = serie[serie.isna()].index
    dias_nulos = horas_nulas.normalize().unique()

    # Una línea vertical por día; la etiqueta solo en la primera, para no repetir la leyenda
    for i, dia in enumerate(dias_nulos):
        ax.axvline(dia, color="tab:red", linewidth=1.5, alpha=0.7,
                   label="Día con datos faltantes" if i == 0 else None)

    ax.set_title(f"{columna}: {len(horas_nulas)} horas sin dato en {len(dias_nulos)} días")
    ax.set_ylabel(unidad)
    if len(dias_nulos) > 0:
        ax.legend(loc="upper right")

axs[-1].set_xlabel("Fecha")
fig.tight_layout()
plt.show()
</pasted_content id="a6e9">

quiero que me lo grafiques con un control deslizante de pyplot
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Aquí tienes un deslizador con dos extremos, inicio y fin. Uso `pyplot` para las gráficas e `ipywidgets` para el control, que **ya está instalado** con `jupyter`. El `Slider` propio de matplotlib no respondería en el notebook sin instalar otra librería (`ipympl`).

```python
from ipywidgets import interact, SelectionRangeSlider, Layout

# Cada serie con su unidad, para rotular el eje
unidades = {"demanda_real": "MW", "demanda_prevista": "MW", "demanda_programada": "MW",
            "precio_spot": "€/MWh", "pvpc": "€/MWh"}

# Sin zona horaria, para que el eje muestre la hora local
datos_grafico = horario.tz_localize(None)

# interact necesita una función: la ejecuta cada vez que se mueve el deslizador
def dibujar(periodo):
    inicio, fin = periodo
    fin = fin + pd.Timedelta(days=1)        # para incluir entero el último día
    trozo = datos_grafico[(datos_grafico.index >= inicio) & (datos_grafico.index < fin)]

    fig, axs = plt.subplots(len(unidades), 1, figsize=(15, 18), sharex=True)

    for ax, (columna, unidad) in zip(axs, unidades.items()):
        serie = trozo[columna]
        ax.plot(serie, color="tab:blue", linewidth=1)

        # Horas sin dato del periodo elegido y días a los que pertenecen
        horas_nulas = serie[serie.isna()].index
        dias_nulos = horas_nulas.normalize().unique()

        # Se sombrea el día entero, para que se vea bien al acercarse
        for i, dia in enumerate(dias_nulos):
            ax.axvspan(dia, dia + pd.Timedelta(days=1), color="tab:red", alpha=0.3,
                       label="Día con datos faltantes" if i == 0 else None)

        ax.set_title(f"{columna}: {len(horas_nulas)} horas sin dato en {len(dias_nulos)} días")
        ax.set_ylabel(unidad)
        if len(dias_nulos) > 0:
            ax.legend(loc="upper right")

    axs[-1].set_xlim(inicio, fin)
    axs[-1].set_xlabel("Fecha")
    fig.tight_layout()
    plt.show()

# Un valor del deslizador por cada día
dias = pd.date_range("2021-01-01", "2023-12-31", freq="D")
deslizador = SelectionRangeSlider(
    options=[(f"{d:%d/%m/%Y}", d) for d in dias],   # (texto que se ve, valor que recibe la función)
    index=(0, len(dias) - 1),                       # al abrir, los tres años
    description="Periodo:",
    continuous_update=False,                        # redibuja al soltar, no mientras se arrastra
    layout=Layout(width="90%"))

interact(dibujar, periodo=deslizador);
```

He probado el código y el dibujo con los tres años y con dos semanas, pero no el arrastre del deslizador dentro de VS Code.

- **Para acercarte a un hueco**, arrastra los extremos. Con un extremo seleccionado, las flechas del teclado lo mueven día a día.
- **Los títulos se recalculan:** cuentan las horas sin dato del periodo elegido, no de los tres años.
- **La escala vertical se adapta al periodo**, así que no compares alturas entre dos posiciones del deslizador.
- **Si no aparece el deslizador**, reinicia el kernel. Si VS Code te pide permiso para descargar los widgets, acéptalo.

**No borres la gráfica fija:** en GitHub y en la memoria el deslizador no funciona, y el profesorado podría no ver nada. Usa esta para explorar y deja la otra como resultado.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 07:47:00 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/clases/1_AnalisisSeriesTemporales.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
vale, primero hazme el relleno de la demanda real con el dato de la demanda prevista, pero el 22/05/21 necesito darle otra vuelta con algun otro metodo visto en 1_analisisseriestemporales.ipynb
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Para el 22/05/2021 usaría la **interpolación lineal de clase, pero entre sábados**: cada hora se interpola entre esa misma hora del sábado 15 y del sábado 29. Aplicada hora a hora, como en clase, uniría las 03:00 con las 21:00 con una recta.

## 1. Rellenar con la demanda prevista

```python
# Donde falta demanda_real, usa la prevista de REE de esa misma hora
demanda_rellena = horario["demanda_real"].fillna(horario["demanda_prevista"])

print(f"Antes: {horario['demanda_real'].isna().sum()} horas sin dato")    # 102
print(f"Después: {demanda_rellena.isna().sum()} horas sin dato")          # 17, las del 22/05/2021
```

## 2. Comparar los métodos de clase en el 22/05/2021

```python
# Agrupa por día de la semana y hora: por ejemplo, todos los sábados a las 10:00
grupos = demanda_rellena.groupby([demanda_rellena.index.dayofweek, demanda_rellena.index.hour])

reconstrucciones = {
    "lineal": demanda_rellena.interpolate(method="linear"),
    "akima": demanda_rellena.interpolate(method="akima"),
    "ffill entre sábados": grupos.ffill(),      # copia el sábado anterior
    "lineal entre sábados": grupos.transform(lambda s: s.interpolate(method="linear")),
}

fig, ax = plt.subplots(figsize=(15, 5))
for nombre, s in reconstrucciones.items():
    ax.plot(s.loc["2021-05-22"].tz_localize(None), linestyle="--", label=nombre)
ax.plot(demanda_rellena.loc["2021-05-21":"2021-05-23"].tz_localize(None),
        color="black", linewidth=2, label="Real")
ax.set_title("Reconstrucción del 22/05/2021")
ax.set_ylabel("MW")
ax.set_xlabel("Fecha")
ax.legend()
plt.show()
```

Las dos versiones «entre sábados» recuperan el valle de la madrugada y el pico del mediodía. La lineal y la akima, no.

## 3. Aplicar el elegido

```python
demanda_rellena = reconstrucciones["lineal entre sábados"]
print(f"Horas sin dato: {demanda_rellena.isna().sum()}")      # 0
```

## Por qué ese
Repetí el experimento de clase: oculté de 04:00 a 20:00 en unos 96 sábados de 2021 y 2022 y medí el error en esas horas.

| Método | MAE (MW) |
|---|---|
| Semana anterior ajustada (la que te propuse antes) | **514** |
| **Lineal entre sábados** | **876** |
| `ffill` entre sábados | 1.122 |
| Lineal y `time` | 1.588 |
| Akima | 1.974 |
| Spline cúbica | 2.192 |
| `nearest` | 2.296 |
| Cuadrática | 2.541 |
| `ffill` | 4.087 |

Es el mejor de los basados en clase, pero ten en cuenta dos cosas:

- **Usa un dato posterior**, el del 29/05/2021. Es justo la advertencia del notebook de clase: vale para limpiar históricos, no al predecir. Aquí no contamina la evaluación, porque la primera predicción es del 01/01/2022. Si quieres usar solo el pasado, como piden las reglas de la práctica, elige `"ffill entre sábados"`.
- **No coincide del todo con la serie de los modelos.** La media de ese día sale 26.037 MW, frente a 26.094 con el método de [series.py](practica2_demanda_electrica/src/utils/series.py): 57 MW, un 0,2 %. No cambiará las conclusiones del EDA, pero menciónalo.

**Mi recomendación:** incluye la comparación de clase en el EDA, pero quédate con la semana anterior ajustada. Falla menos, no usa días futuros y coincide con los modelos. Así, en la entrevista puedes decir que probaste los métodos de clase y por qué elegiste otro.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 08:02:24 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
vale pero calculame los errores
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Esta celda mide los 10 métodos. La he ejecutado con tus datos y tarda unos 6 segundos:

```python
# Serie con la prevista ya aplicada, solo 2021 y 2022
real = horario["demanda_real"].fillna(horario["demanda_prevista"])
real = real[real.index < "2023-01-01"]

sabados = pd.date_range("2021-01-09", "2022-12-24", freq="W-SAT")
errores = []

for sabado in sabados:
    # Tramo: del sábado anterior al sábado siguiente
    inicio = (sabado - pd.Timedelta(days=7)).strftime("%Y-%m-%d")
    fin = (sabado + pd.Timedelta(days=7)).strftime("%Y-%m-%d")
    tramo = real.loc[inicio:fin]
    if tramo.isna().any():          # se salta los tramos que incluyen el hueco real
        continue

    # Ocultar de 04:00 a 20:00, el mismo hueco que el 22/05/2021
    es_sabado = tramo.index.strftime("%Y-%m-%d") == sabado.strftime("%Y-%m-%d")
    ocultas = es_sabado & (tramo.index.hour >= 4) & (tramo.index.hour <= 20)
    con_hueco = tramo.mask(ocultas)

    # Mismo día de la semana y misma hora
    grupos = con_hueco.groupby([con_hueco.index.dayofweek, con_hueco.index.hour])

    # Semana anterior, ajustada con las 7 horas visibles del sábado
    semana_antes = grupos.shift(1)
    visibles = es_sabado & ~ocultas
    escala = con_hueco[visibles].sum() / semana_antes[visibles].sum()

    reconstrucciones = {
        "ffill": con_hueco.ffill(),
        "lineal": con_hueco.interpolate(method="linear"),
        "cuadrática": con_hueco.interpolate(method="quadratic"),
        "spline cúbica": con_hueco.interpolate(method="spline", order=3),
        "time": con_hueco.interpolate(method="time"),
        "nearest": con_hueco.interpolate(method="nearest"),
        "akima": con_hueco.interpolate(method="akima"),
        "ffill entre sábados": grupos.ffill(),
        "lineal entre sábados": grupos.transform(lambda s: s.interpolate(method="linear")),
        "semana anterior ajustada": con_hueco.fillna(semana_antes * escala),
    }

    # Comparar cada reconstrucción con el valor real que habíamos ocultado
    for nombre, s in reconstrucciones.items():
        diferencia = (s[ocultas] - tramo[ocultas]).abs()
        errores.append({"método": nombre,
                        "MAE horas (MW)": diferencia.mean(),
                        "MAPE horas (%)": (diferencia / tramo[ocultas]).mean() * 100,
                        "error media diaria (MW)": abs(s[es_sabado].mean() - tramo[es_sabado].mean())})

errores = pd.DataFrame(errores)
print(f"Sábados evaluados: {errores['método'].value_counts().iloc[0]}")     # 100
errores.groupby("método").mean().sort_values("MAE horas (MW)").round(2)
```

## Resultados (media de 100 sábados)

| Método | MAE horas (MW) | MAPE horas (%) | Error media diaria (MW) |
|---|---|---|---|
| **Semana anterior ajustada** | **498** | **1,80** | **238** |
| Lineal entre sábados | 908 | 3,35 | 611 |
| `ffill` entre sábados | 1.188 | 4,36 | 801 |
| Lineal y `time` | 1.592 | 5,69 | 437 |
| Akima | 1.976 | 6,98 | 737 |
| Spline cúbica | 2.195 | 7,76 | 1.038 |
| `nearest` | 2.329 | 8,25 | 563 |
| Cuadrática | 2.564 | 9,12 | 1.000 |
| `ffill` | 4.187 | 14,40 | 2.858 |

Las cifras cambian un poco respecto a las que te di antes porque ahora todos los métodos se evalúan en los mismos 100 sábados.

## Qué significan
- **MAE y MAPE horas:** cuánto falla en cada hora oculta, es decir, si recupera la forma del día.
- **Error media diaria:** cuánto falla la media del día. **Es la que más te importa**, porque vas a predecir la demanda diaria.

**Esto matiza lo que te dije antes:** «lineal entre sábados» es el mejor de los basados en clase hora a hora, pero en la media diaria gana la lineal normal (437 frente a 611 MW). La recta no recupera la forma, pero sus errores por encima y por debajo se compensan en parte al promediar.

**La semana anterior ajustada gana en las tres medidas**, así que es la que usaría. Para aplicarla solo al hueco real:

```python
demanda_rellena = horario["demanda_real"].fillna(horario["demanda_prevista"])

dia = demanda_rellena.loc["2021-05-22"].copy()
semana_antes = demanda_rellena.loc["2021-05-15"].copy()
semana_antes.index = dia.index

con_dato = dia.notna()
escala = dia[con_dato].sum() / semana_antes[con_dato].sum()
demanda_rellena.loc[dia.index] = dia.fillna(semana_antes * escala)

print(f"Horas sin dato: {demanda_rellena.isna().sum()}")      # 0
```
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 08:07:27 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>


<pasted_content id="a6e9">
# Serie con la prevista ya aplicada, solo 2021 y 2022
real = horario["demanda_real"].fillna(horario["demanda_prevista"])
real = real[real.index < "2023-01-01"]

sabados = pd.date_range("2021-01-09", "2022-12-24", freq="W-SAT")
errores = []

for sabado in sabados:
    # Tramo: del sábado anterior al sábado siguiente
    inicio = (sabado - pd.Timedelta(days=7)).strftime("%Y-%m-%d")
    fin = (sabado + pd.Timedelta(days=7)).strftime("%Y-%m-%d")
    tramo = real.loc[inicio:fin]
    if tramo.isna().any():          # se salta los tramos que incluyen el hueco real
        continue

    # Ocultar de 04:00 a 20:00, el mismo hueco que el 22/05/2021
    es_sabado = tramo.index.strftime("%Y-%m-%d") == sabado.strftime("%Y-%m-%d")
    ocultas = es_sabado & (tramo.index.hour >= 4) & (tramo.index.hour <= 20)
    con_hueco = tramo.mask(ocultas)

    # Mismo día de la semana y misma hora
    grupos = con_hueco.groupby([con_hueco.index.dayofweek, con_hueco.index.hour])

    # Semana anterior, ajustada con las 7 horas visibles del sábado
    semana_antes = grupos.shift(1)
    visibles = es_sabado & ~ocultas
    escala = con_hueco[visibles].sum() / semana_antes[visibles].sum()

    reconstrucciones = {
        "ffill": con_hueco.ffill(),
        "lineal": con_hueco.interpolate(method="linear"),
        "cuadrática": con_hueco.interpolate(method="quadratic"),
        "spline cúbica": con_hueco.interpolate(method="spline", order=3),
        "time": con_hueco.interpolate(method="time"),
        "nearest": con_hueco.interpolate(method="nearest"),
        "akima": con_hueco.interpolate(method="akima"),
        "ffill entre sábados": grupos.ffill(),
        "lineal entre sábados": grupos.transform(lambda s: s.interpolate(method="linear")),
        "semana anterior ajustada": con_hueco.fillna(semana_antes * escala),
    }

    # Comparar cada reconstrucción con el valor real que habíamos ocultado
    for nombre, s in reconstrucciones.items():
        diferencia = (s[ocultas] - tramo[ocultas]).abs()
        errores.append({"método": nombre,
                        "MAE horas (MW)": diferencia.mean(),
                        "MAPE horas (%)": (diferencia / tramo[ocultas]).mean() * 100,
                        "error media diaria (MW)": abs(s[es_sabado].mean() - tramo[es_sabado].mean())})

errores = pd.DataFrame(errores)
print(f"Sábados evaluados: {errores['método'].value_counts().iloc[0]}")     # 100
errores.groupby("método").mean().sort_values("MAE horas (MW)").round(2)
</pasted_content id="a6e9">

vale, te falto graficar como quedaría rellenas las horas que faltan con cada metodo
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Esta celda rellena el hueco real del 22/05/2021 con los 10 métodos y dibuja un panel por método, del menor al mayor error. Ponla **justo después de la de los errores**, porque usa `real` y `errores`:

```python
# Tramo real: del sábado anterior al siguiente, con el hueco del 22/05/2021
tramo = real.loc["2021-05-15":"2021-05-29"]
es_dia = tramo.index.strftime("%Y-%m-%d") == "2021-05-22"
faltan = tramo.isna()                                 # las 17 horas sin dato

# Semana anterior, ajustada con las 7 horas conocidas del día 22
grupos = tramo.groupby([tramo.index.dayofweek, tramo.index.hour])
semana_antes = grupos.shift(1)
visibles = es_dia & ~faltan
escala = tramo[visibles].sum() / semana_antes[visibles].sum()

# Los mismos métodos que en la tabla de errores
rellenos = {
    "ffill": tramo.ffill(),
    "lineal": tramo.interpolate(method="linear"),
    "cuadrática": tramo.interpolate(method="quadratic"),
    "spline cúbica": tramo.interpolate(method="spline", order=3),
    "time": tramo.interpolate(method="time"),
    "nearest": tramo.interpolate(method="nearest"),
    "akima": tramo.interpolate(method="akima"),
    "ffill entre sábados": grupos.ffill(),
    "lineal entre sábados": grupos.transform(lambda s: s.interpolate(method="linear")),
    "semana anterior ajustada": tramo.fillna(semana_antes * escala),
}

# Error de cada método en los 100 sábados, de menor a mayor: da el orden de los paneles
mae = errores.groupby("método")["MAE horas (MW)"].mean().sort_values()

fig, axs = plt.subplots(5, 2, figsize=(16, 20), sharex=True, sharey=True)

for ax, nombre in zip(axs.flatten(), mae.index):
    # Solo del 21 al 23, sin zona horaria para que el eje muestre la hora local
    relleno = rellenos[nombre].loc["2021-05-21":"2021-05-23"].tz_localize(None)
    conocido = tramo.loc["2021-05-21":"2021-05-23"].tz_localize(None)
    hueco = conocido[conocido.isna()].index

    ax.axvspan(hueco.min(), hueco.max(), color="tab:red", alpha=0.1)      # horas sin dato
    ax.plot(relleno, color="tab:orange", linewidth=2.5, linestyle="--", label="Relleno")
    ax.plot(conocido, color="tab:blue", linewidth=2.5, label="Demanda real")   # tapa el relleno donde hay dato

    media = rellenos[nombre][es_dia].mean()
    ax.set_title(f"{nombre} (MAE estimado: {mae[nombre]:.0f} MW, media del día: {media:.0f} MW)")
    ax.set_ylabel("MW")
    ax.tick_params(axis="x", rotation=30)

axs[0, 0].legend(loc="upper right")
fig.suptitle("Relleno del 22/05/2021 con cada método, del menor al mayor error", y=1)
fig.tight_layout()
plt.show()
```

## Qué se ve
- **Los tres métodos que usan otros sábados** recuperan la forma del día: valle de madrugada, pico al mediodía y bajada por la tarde.
- **Lineal, `time`, akima, spline y cuadrática** solo unen los dos extremos del hueco y pierden el pico. Lineal y `time` son idénticas, porque las horas están equiespaciadas.
- **`nearest` y `ffill`** dejan tramos planos con un salto brusco.

La media del día va de **24.022 MW** (`ffill`) a **26.094 MW** (semana anterior ajustada), así que el método elegido sí cambia el valor diario.

**El MAE del título no es el error del 22/05/2021**, que no se puede saber, sino el estimado con los 100 sábados.

Para el markdown:

> Comparamos los métodos de interpolación vistos en clase con otros que aprovechan el patrón semanal. Los primeros no recuperan la forma del día porque el hueco abarca 17 horas seguidas. Elegimos la semana anterior ajustada: tiene el menor error en 100 sábados con el mismo hueco simulado (MAE de 498 MW) y no usa días posteriores.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 08:10:06 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
como funciona el semana anterior ajustada, lineal entre sabados y ffill entra sabados?. El MAE lo calcula en base a que valores?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Los tres parten de la misma idea: **un sábado se parece a otros sábados**. Solo cambia qué sábados usan. Lo vemos con las 12:00 del 22/05/2021, que no tiene dato:

| Dato conocido a las 12:00 | MW |
|---|---|
| Sábado 15/05 (anterior) | 29.009 |
| Sábado 29/05 (siguiente) | ≈ 29.643 |

## 1. `ffill` entre sábados
Copia el valor del sábado anterior a la misma hora:

> 22/05 a las 12:00 = **29.009 MW**

Es simple y solo usa el pasado, pero si esta semana hay más o menos demanda, no lo corrige.

## 2. Lineal entre sábados
Traza una recta entre el sábado anterior y el siguiente. Como el 22 está justo en medio, equivale a su media:

> (29.009 + 29.643) / 2 = **29.326 MW**

Tiene en cuenta si la demanda sube o baja entre semanas, pero usa un dato futuro, el del 29/05.

## 3. Semana anterior ajustada
También copia el sábado anterior, pero lo corrige con las 7 horas del día 22 que sí tienen dato (de 00:00 a 03:00 y de 21:00 a 23:00):

1. Suma de esas 7 horas el día 22: 178.825
2. Suma de las mismas 7 horas el día 15: 176.666
3. Escala: 178.825 / 176.666 = **1,012**. El día 22 va un 1,2 % más alto.
4. 22/05 a las 12:00 = 29.009 × 1,012 = **29.364 MW**

Conserva la forma del sábado anterior, la sube al nivel del día 22 y no usa días futuros. Supone que ese 1,2 % también vale para las horas que faltan.

## ¿Con qué valores se calcula el MAE?
**No con los del 22/05/2021**, porque no se conocen. Se calcula con otros 100 sábados que sí están completos:

1. Se toma un sábado completo y se **ocultan** sus valores reales de 04:00 a 20:00.
2. Cada método rellena esas 17 horas sin verlos.
3. Se compara lo rellenado con el **valor real de `demanda_real` que se había ocultado**.
4. Se repite en los 100 sábados y se promedia: 100 × 17 = **1.700 horas comparadas** por método.

$$\text{MAE} = \text{media de } |\text{valor rellenado} - \text{valor real ocultado}|$$

Por ejemplo, si a una hora el valor real era 28.000 y el método puso 28.500, el error es de 500 MW. Un MAE de 498 significa que la semana anterior ajustada falla **unos 498 MW por hora de media** en esos sábados, un 1,8 %.

**Para la entrevista:** «Como no conocemos la demanda real del hueco, simulamos el mismo hueco en 100 sábados completos, comparamos cada método con los valores ocultados y elegimos el de menor error».
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 08:15:25 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_selection>The user selected the lines 1 to 49 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb:
# Tramo real: del sábado anterior al siguiente, con el hueco del 22/05/2021
tramo = real.loc["2021-05-15":"2021-05-29"]
es_dia = tramo.index.strftime("%Y-%m-%d") == "2021-05-22"
faltan = tramo.isna()                                 # las 17 horas sin dato

# Semana anterior, ajustada con las 7 horas conocidas del día 22
grupos = tramo.groupby([tramo.index.dayofweek, tramo.index.hour])
semana_antes = grupos.shift(1)
visibles = es_dia & ~faltan
escala = tramo[visibles].sum() / semana_antes[visibles].sum()

# Los mismos métodos que en la tabla de errores
rellenos = {
    "ffill": tramo.ffill(),
    "lineal": tramo.interpolate(method="linear"),
    "cuadrática": tramo.interpolate(method="quadratic"),
    "spline cúbica": tramo.interpolate(method="spline", order=3),
    "time": tramo.interpolate(method="time"),
    "nearest": tramo.interpolate(method="nearest"),
    "akima": tramo.interpolate(method="akima"),
    "ffill entre sábados": grupos.ffill(),
    "lineal entre sábados": grupos.transform(lambda s: s.interpolate(method="linear")),
    "semana anterior ajustada": tramo.fillna(semana_antes * escala),
}

# Error de cada método en los 100 sábados, de menor a mayor: da el orden de los paneles
mae = errores.groupby("método")["MAE horas (MW)"].mean().sort_values()

fig, axs = plt.subplots(5, 2, figsize=(16, 20), sharex=True, sharey=True)

for ax, nombre in zip(axs.flatten(), mae.index):
    # Solo del 21 al 23, sin zona horaria para que el eje muestre la hora local
    relleno = rellenos[nombre].loc["2021-05-21":"2021-05-23"].tz_localize(None)
    conocido = tramo.loc["2021-05-21":"2021-05-23"].tz_localize(None)
    hueco = conocido[conocido.isna()].index

    ax.axvspan(hueco.min(), hueco.max(), color="tab:red", alpha=0.1)      # horas sin dato
    ax.plot(relleno, color="tab:orange", linewidth=2.5, linestyle="--", label="Relleno")
    ax.plot(conocido, color="tab:blue", linewidth=2.5, label="Demanda real")   # tapa el relleno donde hay dato

    media = rellenos[nombre][es_dia].mean()
    ax.set_title(f"{nombre} (MAE estimado: {mae[nombre]:.0f} MW, media del día: {media:.0f} MW)")
    ax.set_ylabel("MW")
    ax.tick_params(axis="x", rotation=30)

axs[0, 0].legend(loc="upper right")
fig.suptitle("Relleno del 22/05/2021 con cada método, del menor al mayor error", y=1)
fig.tight_layout()
plt.show()

This may or may not be related to the current task.</ide_selection>


<pasted_content id="a6e9">
# Tramo real: del sábado anterior al siguiente, con el hueco del 22/05/2021
tramo = real.loc["2021-05-15":"2021-05-29"]
es_dia = tramo.index.strftime("%Y-%m-%d") == "2021-05-22"
faltan = tramo.isna()                                 # las 17 horas sin dato

# Semana anterior, ajustada con las 7 horas conocidas del día 22
grupos = tramo.groupby([tramo.index.dayofweek, tramo.index.hour])
semana_antes = grupos.shift(1)
visibles = es_dia & ~faltan
escala = tramo[visibles].sum() / semana_antes[visibles].sum()

# Los mismos métodos que en la tabla de errores
rellenos = {
    "ffill": tramo.ffill(),
    "lineal": tramo.interpolate(method="linear"),
    "cuadrática": tramo.interpolate(method="quadratic"),
    "spline cúbica": tramo.interpolate(method="spline", order=3),
    "time": tramo.interpolate(method="time"),
    "nearest": tramo.interpolate(method="nearest"),
    "akima": tramo.interpolate(method="akima"),
    "ffill entre sábados": grupos.ffill(),
    "lineal entre sábados": grupos.transform(lambda s: s.interpolate(method="linear")),
    "semana anterior ajustada": tramo.fillna(semana_antes * escala),
}

# Error de cada método en los 100 sábados, de menor a mayor: da el orden de los paneles
mae = errores.groupby("método")["MAE horas (MW)"].mean().sort_values()

fig, axs = plt.subplots(5, 2, figsize=(16, 20), sharex=True, sharey=True)

for ax, nombre in zip(axs.flatten(), mae.index):
    # Solo del 21 al 23, sin zona horaria para que el eje muestre la hora local
    relleno = rellenos[nombre].loc["2021-05-21":"2021-05-23"].tz_localize(None)
    conocido = tramo.loc["2021-05-21":"2021-05-23"].tz_localize(None)
    hueco = conocido[conocido.isna()].index

    ax.axvspan(hueco.min(), hueco.max(), color="tab:red", alpha=0.1)      # horas sin dato
    ax.plot(relleno, color="tab:orange", linewidth=2.5, linestyle="--", label="Relleno")
    ax.plot(conocido, color="tab:blue", linewidth=2.5, label="Demanda real")   # tapa el relleno donde hay dato

    media = rellenos[nombre][es_dia].mean()
    ax.set_title(f"{nombre} (MAE estimado: {mae[nombre]:.0f} MW, media del día: {media:.0f} MW)")
    ax.set_ylabel("MW")
    ax.tick_params(axis="x", rotation=30)

axs[0, 0].legend(loc="upper right")
fig.suptitle("Relleno del 22/05/2021 con cada método, del menor al mayor error", y=1)
fig.tight_layout()
plt.show()
</pasted_content id="a6e9">

me dice que real no se encuentra y errores tampoco, velo tu en el codigo
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**`real` y `errores` se crean en la celda anterior, la de los errores, y esa celda no está ejecutada en tu kernel actual.** La gráfica no funciona sin ella. No puedo ver tu código nuevo: el `eda.ipynb` del disco sigue siendo la versión del 6 de diciembre, así que lo deduzco del mensaje de error.

## Cómo arreglarlo
Ejecuta en este orden:

1. **Imports** y **carga de `horario`**, con `fecha_hora` como índice.
2. **Celda de los errores**, la que empieza así:
   ```python
   # Serie con la prevista ya aplicada, solo 2021 y 2022
   real = horario["demanda_real"].fillna(horario["demanda_prevista"])
   real = real[real.index < "2023-01-01"]
   ```
   y termina así:
   ```python
   errores = pd.DataFrame(errores)
   print(f"Sábados evaluados: {errores['método'].value_counts().iloc[0]}")     # 100
   errores.groupby("método").mean().sort_values("MAE horas (MW)").round(2)
   ```
   Espera a que salga la tabla: tarda unos segundos.
3. **Celda de la gráfica**, la que has seleccionado.

Las causas más habituales son que reiniciaras el kernel, que pegaras la gráfica **encima** de la celda de los errores en vez de debajo, o que aquella celda se parara con un error. Si la sustituiste, el código completo está en el mensaje en el que me la pegaste.

Para comprobarlo antes de dibujar:

```python
print(len(real), len(errores))      # 17520 1000
```

Si da `NameError`, falta ejecutar el paso 2.

## Guarda el notebook ya
**Pulsa Ctrl+S en `eda.ipynb`.** Todo lo que has hecho hoy está solo en la memoria de VS Code y podrías perderlo si se cierra. La versión anterior del EDA está en el commit `1427db9`, así que guardar no hace que la pierdas.

Cuando lo guardes, avísame si sigue fallando: ya podré ver tus celdas, su orden y el error exacto.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 08:16:54 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
y el MAE de donde lo obtienes?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
El MAE sale de la **celda de los errores**, en tres pasos. No uso ninguna función de librería: lo calculo a mano.

**1. La diferencia en cada hora oculta de un sábado**

```python
diferencia = (s[ocultas] - tramo[ocultas]).abs()
```

- `s[ocultas]`: lo que ha puesto el método en las 17 horas ocultas.
- `tramo[ocultas]`: la demanda real de esas horas, que conocemos porque la ocultamos nosotros.
- `.abs()`: quita el signo, para que los errores por arriba y por abajo no se cancelen.

**2. La media de esas 17 diferencias: el MAE de ese sábado**

```python
"MAE horas (MW)": diferencia.mean()
```

Se guarda en `errores`, con una fila por sábado y método: 100 × 10 = 1.000 filas.

**3. La media de los 100 sábados: el MAE de cada método**

Esta línea está en la celda de la gráfica:

```python
mae = errores.groupby("método")["MAE horas (MW)"].mean().sort_values()
```

De ahí salen los números de los títulos: 498 para la semana anterior ajustada, 908 para la lineal entre sábados, etc. Por eso la gráfica necesita `errores`: sin esa tabla no hay MAE que mostrar.

## Ejemplo con 3 horas (números inventados)

| Hora | Real ocultado | Rellenado | Diferencia absoluta |
|---|---|---|---|
| 10:00 | 28.000 | 28.400 | 400 |
| 11:00 | 28.500 | 28.200 | 300 |
| 12:00 | 29.000 | 29.500 | 500 |

MAE = (400 + 300 + 500) / 3 = **400 MW**

Para ver el MAE de cada sábado por separado con el método elegido:

```python
errores[errores["método"] == "semana anterior ajustada"]["MAE horas (MW)"].describe()
```

Ahí verás también el mínimo, el máximo y la mediana, es decir, si el método falla parecido todos los sábados o mucho en unos pocos.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 08:19:59 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
a ver, mirame el codigo del eda y verifica que tal esta, y dime como lo explico tambien, porque no entiendo que haces para calcular el mae y que ocultas y como
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**No he podido revisar el notebook completo: en el disco sigue el EDA antiguo del 6 de diciembre.** Pulsa Ctrl+S en `eda.ipynb` y lo reviso entero. De momento, he revisado las celdas que me has pegado.

## Cómo están esas celdas

| Celda | Estado |
|---|---|
| Errores y MAE | Bien: la he ejecutado y da la tabla esperada |
| Gráfica de los 10 métodos | Bien, pero necesita que se ejecute antes la de errores |
| Gráfica de `horario` | Cambia `ax.plot(serie[serie.index], ...)` por `ax.plot(serie, ...)` |
| Gráficas de calidad | Muestran 2023: aclara en el markdown que es solo para localizar huecos |

## Qué oculto y por qué
Es como **un examen con las respuestas guardadas**. Del 22/05/2021 no tenemos la respuesta, así que no podemos corregir a ningún método. Por eso usamos sábados completos: tapamos sus horas de 04:00 a 20:00, pedimos al método que las rellene y las comparamos con las reales.

Ocultar es solo poner `NaN` en una **copia**. Los datos originales no se tocan:

```python
con_hueco = tramo.mask(ocultas)     # copia con NaN en las horas ocultas; tramo sigue completo
```

## El mismo cálculo con un solo sábado
Añade esta celda **antes** de la de los errores. Se entiende mejor y te sirve para explicarlo:

```python
# 1. Un sábado completo y el sábado anterior
sabado = horario["demanda_real"].loc["2021-06-12"]
anterior = horario["demanda_real"].loc["2021-06-05"]
ejemplo = pd.DataFrame({"real": sabado.values, "sábado anterior": anterior.values},
                       index=sabado.index.hour)

# 2. Ocultar de 04:00 a 20:00, en una columna aparte
ejemplo["con hueco"] = ejemplo["real"]
ejemplo.loc[4:20, "con hueco"] = np.nan

# 3. Rellenar con el sábado anterior, ajustado con las 7 horas visibles
visibles = ejemplo["con hueco"].notna()
escala = ejemplo.loc[visibles, "real"].sum() / ejemplo.loc[visibles, "sábado anterior"].sum()
ejemplo["relleno"] = ejemplo["con hueco"].fillna(ejemplo["sábado anterior"] * escala)

# 4. Comparar con los valores reales que habíamos ocultado
ejemplo["error"] = (ejemplo["relleno"] - ejemplo["real"]).abs()
mae = ejemplo.loc[4:20, "error"].mean()
print(f"Escala: {escala:.3f} | MAE de este sábado: {mae:.0f} MW")     # 1.056 | 503
ejemplo.round(0)
```

Estas son algunas de las filas que salen:

| Hora | Real | Con hueco | Relleno | Error |
|---|---|---|---|---|
| 3 | 24.439 | 24.439 | 24.439 | 0 |
| 4 | 24.120 | **NaN** | 24.071 | 49 |
| 12 | 30.952 | **NaN** | 30.794 | 157 |
| 18 | 28.652 | **NaN** | 27.306 | 1.345 |
| 21 | 29.316 | 29.316 | 29.316 | 0 |

La media de los 17 errores, de las 4 a las 20, es **503 MW**: el MAE de ese sábado. La celda grande repite esto en 100 sábados y con 10 métodos; la media de la semana anterior ajustada es **498 MW**.

## Cómo explicarlo en la entrevista

> «El 22 de mayo de 2021 faltan 17 horas de demanda real y tampoco hay prevista. Para elegir cómo rellenarlas, simulamos el mismo hueco en 100 sábados completos: ocultamos de 04:00 a 20:00, rellenamos con cada método y comparamos con los valores reales. El MAE es la media de esas diferencias en valor absoluto. Elegimos la semana anterior ajustada porque tuvo el menor error, 498 MW, y no usa días posteriores».

Si te preguntan:
- **¿Por qué sábados?** Porque el 22/05/2021 fue sábado, y los laborables tienen otra forma.
- **¿Por qué de 04:00 a 20:00?** Porque es exactamente el hueco real.
- **¿498 MW es el error del 22/05?** No, ese no se puede saber. Es lo que suele fallar el método en un hueco igual.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 08:23:27 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_selection>The user selected the lines 1 to 57 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb:
# Serie con la prevista ya aplicada, solo 2021 y 2022
real = horario["demanda_real"].fillna(horario["demanda_prevista"])
real = real[real.index < "2023-01-01"]

errores = pd.DataFrame(errores)
print(f"Sábados evaluados: {errores['método'].value_counts().iloc[0]}")     # 100
errores.groupby("método").mean().sort_values("MAE horas (MW)").round(2)

# Tramo real: del sábado anterior al siguiente, con el hueco del 22/05/2021
tramo = real.loc["2021-05-15":"2021-05-29"]
es_dia = tramo.index.strftime("%Y-%m-%d") == "2021-05-22"
faltan = tramo.isna()                                 # las 17 horas sin dato

# Semana anterior, ajustada con las 7 horas conocidas del día 22
grupos = tramo.groupby([tramo.index.dayofweek, tramo.index.hour])
semana_antes = grupos.shift(1)
visibles = es_dia & ~faltan
escala = tramo[visibles].sum() / semana_antes[visibles].sum()

# Los mismos métodos que en la tabla de errores
rellenos = {
    "ffill": tramo.ffill(),
    "lineal": tramo.interpolate(method="linear"),
    "cuadrática": tramo.interpolate(method="quadratic"),
    "spline cúbica": tramo.interpolate(method="spline", order=3),
    "time": tramo.interpolate(method="time"),
    "nearest": tramo.interpolate(method="nearest"),
    "akima": tramo.interpolate(method="akima"),
    "ffill entre sábados": grupos.ffill(),
    "lineal entre sábados": grupos.transform(lambda s: s.interpolate(method="linear")),
    "semana anterior ajustada": tramo.fillna(semana_antes * escala),
}

# Error de cada método en los 100 sábados, de menor a mayor: da el orden de los paneles
mae = errores.groupby("método")["MAE horas (MW)"].mean().sort_values()

fig, axs = plt.subplots(5, 2, figsize=(16, 20), sharex=True, sharey=True)

for ax, nombre in zip(axs.flatten(), mae.index):
    # Solo del 21 al 23, sin zona horaria para que el eje muestre la hora local
    relleno = rellenos[nombre].loc["2021-05-21":"2021-05-23"].tz_localize(None)
    conocido = tramo.loc["2021-05-21":"2021-05-23"].tz_localize(None)
    hueco = conocido[conocido.isna()].index

    ax.axvspan(hueco.min(), hueco.max(), color="tab:red", alpha=0.1)      # horas sin dato
    ax.plot(relleno, color="tab:orange", linewidth=2.5, linestyle="--", label="Relleno")
    ax.plot(conocido, color="tab:blue", linewidth=2.5, label="Demanda real")   # tapa el relleno donde hay dato

    media = rellenos[nombre][es_dia].mean()
    ax.set_title(f"{nombre} (MAE estimado: {mae[nombre]:.0f} MW, media del día: {media:.0f} MW)")
    ax.set_ylabel("MW")
    ax.tick_params(axis="x", rotation=30)

axs[0, 0].legend(loc="upper right")
fig.suptitle("Relleno del 22/05/2021 con cada método, del menor al mayor error", y=1)
fig.tight_layout()
plt.show()

This may or may not be related to the current task.</ide_selection>
modifica el codigo entonces en la parte de ese calculo
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Ya veo el fallo: en tu celda **falta el bucle `for sabado in sabados`**, el que oculta las horas y calcula los errores. Pasaste de `real = ...` a `errores = pd.DataFrame(errores)`, así que `errores` no existe todavía. Fue culpa mía: antes te mostré solo el principio y el final de esa celda, y parecía el código completo.

Borra la celda seleccionada y pega estas tres **en orden**. Las he ejecutado seguidas y funcionan. No edito yo el archivo porque tus cambios están sin guardar y podría pisarlos.

## Celda 1: los métodos de relleno
Aquí sí uso una función: los mismos métodos se aplican en la prueba y en el hueco real, y así no se repite el código.

```python
# Serie con la prevista ya aplicada, solo 2021 y 2022
real = horario["demanda_real"].fillna(horario["demanda_prevista"])
real = real[real.index < "2023-01-01"]

def rellenar(tramo, es_dia):
    """Rellena las horas vacías de un sábado con cada método. Devuelve {método: serie rellena}."""
    # Mismo día de la semana y misma hora
    grupos = tramo.groupby([tramo.index.dayofweek, tramo.index.hour])

    # Semana anterior, ajustada con las horas del día que sí tienen dato
    semana_antes = grupos.shift(1)
    visibles = es_dia & tramo.notna()
    escala = tramo[visibles].sum() / semana_antes[visibles].sum()

    return {
        "ffill": tramo.ffill(),
        "lineal": tramo.interpolate(method="linear"),
        "cuadrática": tramo.interpolate(method="quadratic"),
        "spline cúbica": tramo.interpolate(method="spline", order=3),
        "time": tramo.interpolate(method="time"),
        "nearest": tramo.interpolate(method="nearest"),
        "akima": tramo.interpolate(method="akima"),
        "ffill entre sábados": grupos.ffill(),
        "lineal entre sábados": grupos.transform(lambda s: s.interpolate(method="linear")),
        "semana anterior ajustada": tramo.fillna(semana_antes * escala),
    }
```

## Celda 2: el cálculo del MAE

```python
errores = []

for sabado in pd.date_range("2021-01-09", "2022-12-24", freq="W-SAT"):
    # 1. Datos reales, del sábado anterior al siguiente
    inicio = (sabado - pd.Timedelta(days=7)).strftime("%Y-%m-%d")
    fin = (sabado + pd.Timedelta(days=7)).strftime("%Y-%m-%d")
    completo = real.loc[inicio:fin]
    if completo.isna().any():       # se salta los tramos que incluyen el hueco real
        continue

    # 2. Ocultar de 04:00 a 20:00 en una copia: completo no cambia
    es_sabado = completo.index.strftime("%Y-%m-%d") == sabado.strftime("%Y-%m-%d")
    ocultas = es_sabado & (completo.index.hour >= 4) & (completo.index.hour <= 20)
    con_hueco = completo.mask(ocultas)

    # 3. Rellenar la copia y compararla con los valores reales ocultados
    for nombre, relleno in rellenar(con_hueco, es_sabado).items():
        diferencia = (relleno[ocultas] - completo[ocultas]).abs()
        errores.append({"método": nombre, "sábado": sabado, "MAE (MW)": diferencia.mean()})

# 4. Media de todos los sábados para cada método
errores = pd.DataFrame(errores)
mae = errores.groupby("método")["MAE (MW)"].mean().sort_values()
print(f"Sábados evaluados: {errores['sábado'].nunique()}")      # 100
mae.round(0)
```

Debe salir **498** para la semana anterior ajustada, 908 para la lineal entre sábados y 1.188 para el `ffill` entre sábados. He dejado solo el MAE para que sea más fácil de explicar.

## Celda 3: la gráfica del 22/05/2021

```python
# El hueco real: aquí no se oculta nada, las 17 horas ya faltan
tramo = real.loc["2021-05-15":"2021-05-29"]
es_dia = tramo.index.strftime("%Y-%m-%d") == "2021-05-22"
rellenos = rellenar(tramo, es_dia)

fig, axs = plt.subplots(5, 2, figsize=(16, 20), sharex=True, sharey=True)

for ax, nombre in zip(axs.flatten(), mae.index):
    # Solo del 21 al 23, sin zona horaria para que el eje muestre la hora local
    relleno = rellenos[nombre].loc["2021-05-21":"2021-05-23"].tz_localize(None)
    conocido = tramo.loc["2021-05-21":"2021-05-23"].tz_localize(None)
    hueco = conocido[conocido.isna()].index

    ax.axvspan(hueco.min(), hueco.max(), color="tab:red", alpha=0.1)      # horas sin dato
    ax.plot(relleno, color="tab:orange", linewidth=2.5, linestyle="--", label="Relleno")
    ax.plot(conocido, color="tab:blue", linewidth=2.5, label="Demanda real")

    media = rellenos[nombre][es_dia].mean()
    ax.set_title(f"{nombre} (MAE estimado: {mae[nombre]:.0f} MW, media del día: {media:.0f} MW)")
    ax.set_ylabel("MW")
    ax.tick_params(axis="x", rotation=30)

axs[0, 0].legend(loc="upper right")
fig.suptitle("Relleno del 22/05/2021 con cada método, del menor al mayor error", y=1)
fig.tight_layout()
plt.show()
```

Cuando funcione, guarda con **Ctrl+S**: así podré revisar el notebook entero.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 08:26:50 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_selection>The user selected the lines 23 to 25 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb:
        "ffill entre sábados": grupos.ffill(),
        "lineal entre sábados": grupos.transform(lambda s: s.interpolate(method="linear")),
        "semana anterior ajustada": tramo.fillna(semana_antes * escala),

This may or may not be related to the current task.</ide_selection>
como funcionan         "ffill entre sábados": grupos.ffill(),
        "lineal entre sábados": grupos.transform(lambda s: s.interpolate(method="linear")),
        "semana anterior ajustada": tramo.fillna(semana_antes * escala),
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Las tres dependen de `grupos`, así que empiezo por ahí.

## `grupos`: juntar las horas comparables

```python
grupos = tramo.groupby([tramo.index.dayofweek, tramo.index.hour])
```

Separa la serie en grupos con el mismo día de la semana y la misma hora. El de «sábado a las 12:00» tiene tres valores:

| 15/05 | 22/05 | 29/05 |
|---|---|---|
| 29.009 | **NaN** | 29.643 |

Dentro del grupo, el vecino del 22/05 a las 12:00 ya no son las 11:00, sino **las 12:00 del sábado anterior**. Esa es la clave de los tres métodos.

## 1. `grupos.ffill()`
`ffill` (*forward fill*) rellena cada vacío con el último valor anterior. Al aplicarlo dentro del grupo, copia el del sábado 15:

> 29.009, **29.009**, 29.643

Sin `grupos`, `tramo.ffill()` copiaría las 03:00 del mismo día en las 17 horas. Por eso aquella gráfica salía plana.

## 2. `grupos.transform(lambda s: s.interpolate(method="linear"))`
- **`s`** es cada grupo, por ejemplo los tres valores de la tabla.
- **`lambda s: ...`** es una función corta sin nombre: recibe `s` y devuelve `s` interpolado.
- **`interpolate(method="linear")`** pone el punto medio entre los dos vecinos: (29.009 + 29.643) / 2.
- **`transform`** aplica la función a cada grupo y devuelve los resultados en el orden original de la serie.

> 29.009, **29.326**, 29.643

## 3. `tramo.fillna(semana_antes * escala)`
Usa dos variables calculadas unas líneas antes:

- **`semana_antes = grupos.shift(1)`**: `shift(1)` desplaza cada grupo una posición, de modo que a cada hora le corresponde el valor de la semana anterior. Para el 22/05 a las 12:00 es 29.009.
- **`escala`**: cuánto más alto va el día 22 que el 15, según las 7 horas con dato. Es 1,012.

`fillna` sustituye **solo los vacíos** por `semana_antes * escala`. Las horas que ya tenían dato no cambian:

> 29.009 × 1,012 = **29.364**

## Resumen

| Método | Qué pone a las 12:00 | ¿Usa el sábado siguiente? |
|---|---|---|
| `ffill` entre sábados | 29.009: copia el anterior | No |
| Lineal entre sábados | 29.326: media del anterior y el siguiente | Sí |
| Semana anterior ajustada | 29.364: el anterior, subido un 1,2 % | No |

Para verlo con tus datos, después de ejecutar la celda 3:

```python
# El grupo "sábado a las 12:00" antes de rellenar (5 = sábado)
tramo[(tramo.index.dayofweek == 5) & (tramo.index.hour == 12)]
```

Cambia `tramo` por `rellenos["lineal entre sábados"]` al principio de la línea y verás el hueco ya relleno.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 08:50:34 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_selection>The user selected the lines 16 to 22 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb:
"ffill": tramo.ffill(),
        "lineal": tramo.interpolate(method="linear"),
        "cuadrática": tramo.interpolate(method="quadratic"),
        "spline cúbica": tramo.interpolate(method="spline", order=3),
        "time": tramo.interpolate(method="time"),
        "nearest": tramo.interpolate(method="nearest"),
        "akima": tramo.interpolate(method="akima"),

This may or may not be related to the current task.</ide_selection>
en los metodos que no consideran el sabado anterior y el siguiente entiendo que toma los errores medios de ocultar y rellenar, ahora para los que consideran el anterior y/o el siguiente, como se calcula el mae?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**Se calcula exactamente igual.** En todos los métodos se comparan las mismas 17 horas ocultas con sus valores reales. Lo único que cambia es **de dónde saca cada método el valor con el que rellena**.

Los sábados anterior y siguiente no se ocultan ni entran en el MAE: solo sirven de pista para rellenar.

## Ejemplo: sábado 12/06/2021 a las 12:00

| Sábado | Demanda a las 12:00 | Papel |
|---|---|---|
| 05/06 | 29.168 | Visible: pista |
| **12/06** | **30.952** | **Oculto: es la respuesta correcta** |
| 19/06 | 30.017 | Visible: pista |

Cada método propone un valor sin ver el 30.952, y después se compara con él:

| Método | Con qué rellena | Valor | Error frente a 30.952 |
|---|---|---|---|
| Lineal | Las 03:00 y las 21:00 del mismo día | 26.877 | 4.074 |
| `ffill` entre sábados | El 05/06 a las 12:00 | 29.168 | 1.784 |
| Lineal entre sábados | Media del 05/06 y el 19/06 a las 12:00 | 29.592 | 1.359 |
| Semana anterior ajustada | El 05/06 a las 12:00 × 1,056 | 30.794 | **157** |

**El error nunca se mide contra el sábado anterior ni el siguiente**, siempre contra el valor real oculto del propio sábado.

## De una hora al MAE final
1. Se repite con las 17 horas ocultas y se hace la media. Para ese sábado sale 1.780 (lineal), 1.940 (`ffill` entre sábados), 1.393 (lineal entre sábados) y **503** (semana anterior ajustada).
2. Se repite en los 100 sábados y se vuelve a hacer la media: 1.592, 1.188, 908 y **498**.

Ese sábado la lineal gana al `ffill` entre sábados, aunque en la media de los 100 pierde. Por eso se prueba con muchos sábados y no con uno.

En el código, esta línea es la misma para los 10 métodos:

```python
diferencia = (relleno[ocultas] - completo[ocultas]).abs()
```

`relleno` cambia con cada método; `completo[ocultas]`, los valores reales, es siempre igual.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 08:54:20 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
pero no entiendo, porque el ffill entre sabados, lineal entre sabados, semana anterior ajustada, toman el valor del sabado anterior y lo rellenan al sabado vacio, o como funciona? no estoy entiendiendo de donde sacas el MAE si el valor es identico al anterior, o no?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Vas bien: `ffill` entre sábados **copia tal cual** el sábado anterior. Pero el MAE no compara la copia con el sábado anterior (ahí daría 0), sino con **lo que pasó de verdad el sábado que tapamos**.

Con el 12/06/2021 a las 12:00:

1. La demanda real fue **30.952**. La conocemos, pero la tapamos.
2. El método copia el sábado anterior (05/06): **29.168**.
3. Destapamos y comparamos: |29.168 − 30.952| = **1.784 MW de error**.

Hay error porque dos sábados se parecen, pero no son iguales. El MAE mide justo eso: **cuánto te equivocas al suponer que este sábado fue como el anterior**.

## No los tres copian igual
- **`ffill` entre sábados:** pone el valor idéntico al del sábado anterior.
- **Lineal entre sábados:** pone la media del anterior y el siguiente, así que no es idéntico a ninguno.
- **Semana anterior ajustada:** toma el anterior y lo multiplica por una escala, así que tampoco es idéntico.

## Son dos situaciones distintas
Creo que la confusión viene de mezclar estas dos:

| | Sábados de prueba (100) | 22/05/2021 |
|---|---|---|
| ¿Conocemos el valor real? | **Sí**, lo tapamos nosotros | **No**, nunca se registró |
| ¿Para qué sirve? | Para medir el MAE y elegir método | Para rellenarlo con el método elegido |
| ¿Se puede calcular el error? | Sí | No |

En el 22/05/2021 tienes razón: se rellena a partir del sábado anterior y no hay nada con qué compararlo. **El MAE no sale de ese día**, sino de los otros 100 sábados, donde sí podemos destapar la respuesta.

Es como elegir a quién preguntar la hora si no tienes reloj: primero pruebas a varias personas cuando sí lo tienes, ves quién se equivoca menos y, el día que no lo tienes, te fías de esa.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 08:59:53 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
se mas especifico en mi caso concreto como funciona el ffill entre sabados, que fechas toma, cual oculta, cual no, cual compara. el semana anterior ajustada cual escala toma y por que?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Hay dos fases: primero se **prueba** el método en sábados que conocemos y después se **aplica** al 22/05/2021.

## `ffill` entre sábados

### Fase 1: prueba (de aquí sale el MAE)
El bucle recorre los 103 sábados del 09/01/2021 al 24/12/2022. En cada vuelta:

| Sábado de prueba | Copia de (no se oculta) | Oculta | Compara |
|---|---|---|---|
| 09/01/2021 | 02/01/2021 | 09/01, de 04:00 a 20:00 | Copia del 02/01 con lo real del 09/01 |
| 16/01/2021 | 09/01/2021, ya destapado | 16/01, de 04:00 a 20:00 | Copia del 09/01 con lo real del 16/01 |
| … | … | … | … |
| 12/06/2021 | 05/06/2021 | 12/06, de 04:00 a 20:00 | Copia del 05/06 con lo real del 12/06 |
| … | … | … | … |
| 24/12/2022 | 17/12/2022 | 24/12, de 04:00 a 20:00 | Copia del 17/12 con lo real del 24/12 |

Se saltan **el 15/05, el 22/05 y el 29/05/2021**, porque su tramo incluye el hueco real. Quedan 100, y la media de sus errores es el MAE: **1.188 MW**.

### Fase 2: aplicarlo al 22/05/2021
- **Copia de:** 15/05/2021, de 04:00 a 20:00.
- **Oculta:** nada, porque esas horas ya faltan.
- **Compara:** nada, porque no hay valor real.

## Semana anterior ajustada
Usa las mismas fechas, pero multiplica la copia por una **escala, que se calcula de nuevo para cada sábado**. Para el 22/05/2021 sale de las 7 horas que sí tienen dato:

| Hora | 15/05 | 22/05 |
|---|---|---|
| 00:00 | 25.840 | 26.232 |
| 01:00 | 24.265 | 24.690 |
| 02:00 | 23.002 | 23.635 |
| 03:00 | 22.466 | 23.394 |
| 21:00 | 27.971 | 27.781 |
| 22:00 | 27.458 | 27.486 |
| 23:00 | 25.664 | 25.607 |
| **Suma** | **176.666** | **178.825** |

> Escala = 178.825 / 176.666 = **1,012**

Cada hora vacía es la del 15/05 multiplicada por 1,012. A las 12:00: 29.009 × 1,012 = **29.364**.

**¿Por qué esas 7 horas?** Porque son las únicas del 22/05 que conocemos, y nos dicen si ese sábado iba más alto o más bajo que el anterior. Iba un 1,2 % más alto, así que suponemos lo mismo para las horas que faltan.

**En la prueba** se hace igual: para el 12/06/2021, las 7 horas sin ocultar suman 189.907, frente a 179.876 el 05/06, y la escala es **1,056**. Nunca usa las horas ocultas, porque sería hacer trampa.

**¿Por qué mejora tanto?** El 12/06 a las 12:00 la demanda real fue de 30.952:
- `ffill`: 29.168, error de **1.784**.
- Ajustada: 29.168 × 1,056 = 30.794, error de **157**.

En los 100 sábados, el MAE baja de 1.188 a **498 MW**.

**Su limitación:** supone la misma diferencia en todo el día, y no siempre se cumple. El propio 22/05 va por encima del 15/05 de madrugada (un 4 % a las 03:00), pero casi igual por la noche. El 1,2 % es un término medio.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 09:05:29 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
el ffill entre sabados no entiendo de donde obtiene el valor del mae aun
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
El MAE de `ffill` entre sábados es, sencillamente, **la diferencia media entre un sábado y el sábado anterior**. Vamos a calcularlo a mano con uno.

## Un sábado: 12/06/2021
El método copia el 05/06, y nosotros sabemos lo que pasó de verdad el 12/06. Se restan hora a hora:

| Hora | Copia (05/06) | Real (12/06) | Diferencia |
|---|---|---|---|
| 04 | 22.800 | 24.120 | 1.320 |
| 05 | 22.579 | 23.818 | 1.239 |
| 06 | 22.710 | 23.897 | 1.187 |
| 07 | 23.172 | 24.446 | 1.274 |
| 08 | 24.875 | 26.413 | 1.538 |
| 09 | 26.824 | 28.556 | 1.732 |
| 10 | 28.333 | 30.020 | 1.687 |
| 11 | 29.034 | 30.549 | 1.515 |
| 12 | 29.168 | 30.952 | 1.784 |
| 13 | 29.390 | 31.266 | 1.876 |
| 14 | 28.780 | 30.732 | 1.952 |
| 15 | 27.273 | 29.663 | 2.390 |
| 16 | 26.475 | 29.043 | 2.568 |
| 17 | 25.971 | 28.739 | 2.768 |
| 18 | 25.864 | 28.652 | 2.788 |
| 19 | 25.998 | 28.870 | 2.872 |
| 20 | 26.583 | 29.066 | 2.483 |
| | | **Suma** | **32.973** |

> MAE de ese sábado = 32.973 / 17 horas = **1.940 MW**

## Los 100 sábados
Se hace la misma resta con cada sábado y su anterior, y salen 100 números como ese 1.940. Su media es **1.188 MW**, el MAE que ves en la gráfica.

## Compruébalo tú
Sin bucles ni funciones, solo una resta:

```python
copia = horario["demanda_real"].loc["2021-06-05"].values[4:21]    # sábado anterior, de 04:00 a 20:00
verdad = horario["demanda_real"].loc["2021-06-12"].values[4:21]   # lo que pasó de verdad

diferencias = abs(copia - verdad)
print(diferencias.mean())      # 1940
```

Y para ver los 100 números y su media:

```python
ffill_sabados = errores[errores["método"] == "ffill entre sábados"]
print(ffill_sabados[["sábado", "MAE (MW)"]])     # un MAE por sábado
print(ffill_sabados["MAE (MW)"].mean())          # 1188
```

**¿Y el 22/05/2021?** No aparece en esa lista. Para hacer la resta necesitarías la columna «Real», y ese día no existe. El 1.188 solo te dice cuánto *suele* fallar copiar el sábado anterior.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 09:08:04 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
y el de lineal entre sabados?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Es la misma resta, pero en vez de copiar el sábado anterior, rellena con **la media del sábado anterior y el siguiente**.

## Un sábado: 12/06/2021

- **Sábado anterior:** 05/06 (visible)
- **Sábado siguiente:** 19/06 (visible)
- **Oculto:** 12/06, de 04:00 a 20:00
- **Compara:** la media de los dos con lo real del 12/06

| Hora | Anterior (05/06) | Siguiente (19/06) | Relleno (media) | Real (12/06) | Diferencia |
|---|---|---|---|---|---|
| 04 | 22.800 | 23.675 | 23.238 | 24.120 | 882 |
| 08 | 24.875 | 25.867 | 25.371 | 26.413 | 1.042 |
| 12 | 29.168 | 30.017 | 29.592 | 30.952 | 1.359 |
| 16 | 26.475 | 27.509 | 26.992 | 29.043 | 2.051 |
| 20 | 26.583 | 28.028 | 27.306 | 29.066 | 1.760 |

La tabla muestra 5 de las 17 horas. Las 17 diferencias suman 23.678:

> MAE de ese sábado = 23.678 / 17 = **1.393 MW**

## Los 100 sábados
Se repite con cada sábado, su anterior y su siguiente. La media de los 100 resultados es **908 MW**.

## Compruébalo tú

```python
anterior = horario["demanda_real"].loc["2021-06-05"].values[4:21]     # de 04:00 a 20:00
siguiente = horario["demanda_real"].loc["2021-06-19"].values[4:21]
verdad = horario["demanda_real"].loc["2021-06-12"].values[4:21]       # lo que pasó de verdad

relleno = (anterior + siguiente) / 2        # punto medio entre los dos sábados
diferencias = abs(relleno - verdad)
print(diferencias.mean())                   # 1393
```

**¿Por qué «lineal» es hacer la media?** Porque traza una recta entre los dos sábados, y el oculto está justo en el centro, a 7 días de cada uno.

## Los tres métodos, el mismo sábado

| Método | Relleno | MAE del 12/06 | MAE de los 100 sábados |
|---|---|---|---|
| `ffill` entre sábados | Anterior | 1.940 | 1.188 |
| Lineal entre sábados | (Anterior + siguiente) / 2 | 1.393 | 908 |
| Semana anterior ajustada | Anterior × escala | **503** | **498** |

En el **22/05/2021**, el relleno es la media del 15/05 y el 29/05. Ahí no hay columna «Real», así que no se puede calcular la diferencia.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 09:10:59 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
y el de semana anterior ajustada?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Es como `ffill` entre sábados, pero antes de comparar multiplica la copia por una **escala**. Seguimos con el mismo sábado.

## Un sábado: 12/06/2021

- **Sábado anterior:** 05/06 (visible). El siguiente no se usa.
- **Oculto:** 12/06, de 04:00 a 20:00
- **Visible del 12/06:** 7 horas, de 00:00 a 03:00 y de 21:00 a 23:00
- **Compara:** la copia ajustada con lo real del 12/06

**Paso 1. La escala, con las 7 horas visibles**

| | 05/06 | 12/06 |
|---|---|---|
| Suma de las 7 horas | 179.876 | 189.907 |

> Escala = 189.907 / 179.876 = **1,056**. El 12/06 iba un 5,6 % más alto.

**Paso 2. Rellenar y comparar las 17 horas ocultas**

| Hora | Anterior (05/06) | Relleno (× 1,056) | Real (12/06) | Diferencia |
|---|---|---|---|---|
| 04 | 22.800 | 24.071 | 24.120 | 49 |
| 08 | 24.875 | 26.262 | 26.413 | 151 |
| 12 | 29.168 | 30.794 | 30.952 | 157 |
| 16 | 26.475 | 27.951 | 29.043 | 1.092 |
| 20 | 26.583 | 28.066 | 29.066 | 1.000 |

La tabla muestra 5 de las 17 horas. Las 17 diferencias suman 8.554:

> MAE de ese sábado = 8.554 / 17 = **503 MW**

## Los 100 sábados
Se repite con cada sábado, **calculando una escala nueva cada vez**. La media de los 100 resultados es **498 MW**.

## Compruébalo tú

```python
anterior = horario["demanda_real"].loc["2021-06-05"].values      # las 24 horas
sabado = horario["demanda_real"].loc["2021-06-12"].values

# Paso 1: escala, solo con las horas visibles
visibles = [0, 1, 2, 3, 21, 22, 23]
escala = sabado[visibles].sum() / anterior[visibles].sum()
print(escala)                               # 1.056

# Paso 2: rellenar de 04:00 a 20:00 y comparar con lo real
relleno = anterior[4:21] * escala
diferencias = abs(relleno - sabado[4:21])
print(diferencias.mean())                   # 503
```

**¿Por qué falla menos?** Ese sábado hubo más demanda que el anterior. `ffill` no lo sabe y se queda corto a todas las horas (MAE de 1.940). La ajustada lo detecta en las horas visibles y sube la copia. Por la tarde aún se queda corta, porque la diferencia real fue mayor que ese 5,6 %.

## En el 22/05/2021
1. Escala con sus 7 horas conocidas: 178.825 / 176.666 = **1,012**.
2. Relleno: el 15/05, de 04:00 a 20:00, × 1,012.
3. No hay comparación, porque falta el valor real. Los **498 MW** son lo que suele fallar este método en un hueco igual.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 09:18:01 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>


<pasted_content id="a6e9">
# Rellenar hueco real
tramo = real.loc["2021-05-15":"2021-05-29"]
es_dia = tramo.index.strftime("%Y-%m-%d") == "2021-05-22"
rellenos = rellenar(tramo, es_dia)

fig, axs = plt.subplots(5, 2, figsize=(16, 20), sharex=True, sharey=True)

for ax, nombre in zip(axs.flatten(), mae.index):
    # Solo del 21 al 23, sin zona horaria para que el eje muestre la hora local
    relleno = rellenos[nombre].loc["2021-05-21":"2021-05-23"].tz_localize(None)
    conocido = tramo.loc["2021-05-21":"2021-05-23"].tz_localize(None)
    hueco = conocido[conocido.isna()].index

    ax.axvspan(hueco.min(), hueco.max(), color="tab:red", alpha=0.1)      # horas sin dato
    ax.plot(relleno, color="tab:orange", linewidth=2.5, linestyle="--", label="Relleno")
    ax.plot(conocido, color="tab:blue", linewidth=2.5, label="Demanda real")

    media = rellenos[nombre][es_dia].mean()
    ax.set_title(f"{nombre} (MAE estimado: {mae[nombre]:.0f} MW, media del día: {media:.0f} MW)")
    ax.set_ylabel("MW")
    ax.tick_params(axis="x", rotation=30)

axs[0, 0].legend(loc="upper right")
fig.suptitle("Relleno del 22/05/2021 con cada método, del menor al mayor error", y=1)
fig.tight_layout()
plt.show()
</pasted_content id="a6e9">

vale aqui quede, entonces necesito rellenar con el valor de semana anterior ajustada. y luego agregar los datos de hora a dias
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Pega estas celdas justo después de la gráfica. Las he ejecutado a continuación de las tuyas y el resultado es **idéntico al de la serie que usan los modelos**.

## 1. Rellenar las horas que faltan

```python
# Primero, la prevista de REE: cubre 5 de los 6 días
demanda_rellena = horario["demanda_real"].fillna(horario["demanda_prevista"])
print(f"Horas sin dato tras usar la prevista: {demanda_rellena.isna().sum()}")      # 17

# Después, el 22/05/2021 con el método de menor MAE
demanda_rellena = demanda_rellena.fillna(rellenos["semana anterior ajustada"])
print(f"Horas sin dato al final: {demanda_rellena.isna().sum()}")                   # 0
```

`fillna` empareja las horas por fecha y solo cambia las vacías: los valores que ya tenías no se tocan. Parto de `horario` y no de `real` para conservar también 2023.

## 2. Pasar de horas a días

```python
# Media de las horas de cada día natural, en hora peninsular
demanda_diaria = demanda_rellena.resample("D").mean()

# Ya son días: se quita la zona horaria y se fija la frecuencia diaria
demanda_diaria.index = demanda_diaria.index.tz_localize(None)
demanda_diaria = demanda_diaria.asfreq("D")

print(f"Días: {len(demanda_diaria)} | Sin dato: {demanda_diaria.isna().sum()}")     # 1095 | 0
```

**¿Por qué la media y no la suma?**
- `demanda_real` es una **potencia media** en MW, y la media del día sigue estando en MW.
- Los días de cambio de hora tienen 23 o 25 horas. Con la suma parecerían tener menos o más demanda solo por su duración.

## 3. Separar 2021 y 2022 para el análisis

```python
# 2023 es el test: a partir de aquí no se mira
y = demanda_diaria.loc[:"2022-12-31"]
print(f"Días para el análisis: {len(y)}")      # 730
y.describe().round(0)                          # media 29054, mínimo 20692, máximo 36930
```

## Por qué había que rellenar antes de agregar
Sin rellenar, pandas habría hecho la media con solo 7 horas, casi todas de poca demanda:

| Día | Sin rellenar (MW) | Rellenado (MW) | Diferencia |
|---|---|---|---|
| 22/05/2021 | 25.546 | 26.094 | 548 |
| 07/11/2021 | 25.718 | 25.832 | 114 |
| 27/07/2022 | 31.164 | 33.496 | 2.332 |
| 13/12/2022 | 27.384 | 30.782 | **3.398** |

Para el markdown:

> Rellenamos las 102 horas sin `demanda_real`: 85 con la demanda prevista de REE y las 17 del 22/05/2021 con la semana anterior ajustada. Después agregamos por días con la media, porque la demanda es una potencia en MW y hay días de 23 y 25 horas. Para el análisis usamos solo 2021 y 2022 (730 días).

Ya tienes `y`, que equivale a `google_serie` en el notebook de clase. Lo siguiente es dibujar la serie completa y los diagramas de cajas por mes y por año (celdas 30 a 39). Guarda antes con **Ctrl+S**.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 09:24:04 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/clases/1_AnalisisSeriesTemporales.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
como se que dias tenian una cantidad de horas diferentes de 24?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Cuenta las filas de cada día y quédate con los que no tengan 24:

```python
# Número de horas (filas) de cada día, en hora peninsular
horas_por_dia = horario.resample("D").size()

# Solo los días que no tienen 24
horas_por_dia[horas_por_dia != 24]
```

Con los tres años deben salir 6 días, que son los cambios de hora:

| Día | Horas | Cambio |
|---|---|---|
| 28/03/2021 | 23 | A horario de verano: de las 02:00 se pasa a las 03:00 |
| 31/10/2021 | 25 | A horario de invierno: la hora de las 02:00 se repite |
| 27/03/2022 | 23 | A verano |
| 30/10/2022 | 25 | A invierno |
| 26/03/2023 | 23 | A verano |
| 29/10/2023 | 25 | A invierno |

Hazlo con `horario`, que conserva las horas y la zona horaria. En `demanda_diaria` ya no se puede, porque cada día es una sola fila.

## `size()` no es lo mismo que `count()`
- **`size()`** cuenta las filas, aunque estén vacías: te dice **cuántas horas tiene el día**.
- **`count()`** cuenta solo los valores no nulos: te dice **cuántas horas tienen dato**.

Para ver los días a los que les falta `demanda_real`, compara los dos:

```python
horas = pd.DataFrame({"horas del día": horario["demanda_real"].resample("D").size(),
                      "horas con dato": horario["demanda_real"].resample("D").count()})

horas[horas["horas con dato"] < horas["horas del día"]]
```

Ahí salen otros 6 días distintos, los de los huecos, con 24 horas pero solo 7 con dato.

**No hay que corregir los días de 23 y 25 horas**: están bien, porque duran eso. La media diaria ya los trata correctamente.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 09:25:36 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
y esa modificacion de paso de horas de invierno a verano no la estoy considerando?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Sí la estás considerando, en dos sitios de tu código.

**1. Al cargar los datos**

```python
horario["fecha_hora"] = (pd.to_datetime(horario["fecha_hora"], utc=True)
                           .dt.tz_convert("Europe/Madrid"))
```

`Europe/Madrid` incluye el calendario de cambios de hora. Pandas sabe que en invierno el desfase es `+01:00` y en verano `+02:00`, y qué día cambia.

**2. Al pasar a días**

```python
demanda_diaria = demanda_rellena.resample("D").mean()
```

Como el índice conserva la zona horaria, `resample("D")` corta cada día en **su medianoche local** y reúne las horas que tiene de verdad: 23, 24 o 25. Después, `mean()` divide entre ese número:

| Día | Cálculo |
|---|---|
| 28/03/2021 | Suma de 23 horas / **23** |
| Un día normal | Suma de 24 horas / **24** |
| 31/10/2021 | Suma de 25 horas / **25** |

Por eso no hay que añadir la hora que falta en marzo ni borrar la repetida de octubre: la de marzo no existió y las dos de octubre son consumo real.

## Compruébalo

```python
# Madrugada del cambio a verano: de la 01:00 se pasa a las 03:00
print(demanda_rellena.loc["2021-03-28"].head(4))

# Madrugada del cambio a invierno: las 02:00 salen dos veces, con +02:00 y con +01:00
print(demanda_rellena.loc["2021-10-31"].head(5))
```

## Cuándo estaría mal
- **Si te quedaras en UTC:** los días se cortarían a la 01:00 o a las 02:00 de España, según la época.
- **Si usaras la suma:** el día de 25 horas parecería tener más demanda solo por durar más.
- **Si quitaras la zona horaria antes de agrupar:** aquí la media diaria saldría igual, pero las dos 02:00 de octubre quedarían como fechas repetidas. Por eso el `tz_localize(None)` va **después** del `resample`.

**Para la entrevista:** «Convertimos las fechas a hora peninsular, así que cada día agrupa sus horas reales, 23 o 25 en los cambios de hora, y usamos la media para que la duración del día no altere el resultado».
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 09:30:21 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_selection>The user selected the lines 1 to 12 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb:
plt.figure(figsize=(10, 5))
sns.set_palette('pastel')

# Gráfico de cajas
sns.boxplot(x='Dia', y='demanda_real', data=demanda_diaria)

# Añadir etiquetas y título
plt.xlabel('Día')
plt.ylabel('Demanda Real')
plt.title('Boxplot de demanda real en cada día')
plt.xticks(rotation=45)  # Rotar etiquetas del eje x si es necesario
plt.show()

This may or may not be related to the current task.</ide_selection>
google_months_years = pd.DataFrame(demanda_diaria)
google_months_years['YearMonth'] = demanda_diaria.index.to_period('D')
google_months_years

<pasted_content id="a6e9">
plt.figure(figsize=(10, 5))
sns.set_palette('pastel')

# Gráfico de cajas
sns.boxplot(x='Dia', y='demanda_real', data=demanda_diaria)

# Añadir etiquetas y título
plt.xlabel('Día')
plt.ylabel('Demanda Real')
plt.title('Boxplot de demanda real en cada día')
plt.xticks(rotation=45)  # Rotar etiquetas del eje x si es necesario
plt.show()
</pasted_content id="a6e9">

modificalo para dia
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Agrúpalo por **día de la semana**. Con `to_period('D')` cada fecha es un grupo distinto con un solo valor, así que no habría cajas, sino una raya por día.

```python
# Copia de la serie diaria de 2021 y 2022, para añadirle columnas sin modificarla
demanda_dias = pd.DataFrame(y).copy()

# dayofweek da 0 = lunes … 6 = domingo; lo cambiamos por el nombre
nombres = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
demanda_dias["Dia"] = demanda_dias.index.dayofweek.map(dict(enumerate(nombres)))
demanda_dias
```

```python
plt.figure(figsize=(10, 5))
sns.set_palette('pastel')

# Gráfico de cajas; order pone los días de lunes a domingo
sns.boxplot(x='Dia', y='demanda_real', data=demanda_dias, order=nombres)

# Añadir etiquetas y título
plt.xlabel('Día de la semana')
plt.ylabel('Demanda media diaria (MW)')
plt.title('Boxplot de la demanda real por día de la semana (2021-2022)')
plt.xticks(rotation=45)
plt.show()
```

- **Uso `y` y no `demanda_diaria`**, porque esta incluye 2023, que es el test. Si no la tienes: `y = demanda_diaria.loc[:"2022-12-31"]`.
- **He cambiado `google_months_years` por `demanda_dias`**, para que no quede el nombre del ejemplo de clase.

## Qué se ve

| Día | Mediana (MW) |
|---|---|
| Lunes | 29.631 |
| Martes | 30.358 |
| Miércoles | 30.424 |
| Jueves | 30.193 |
| Viernes | 29.955 |
| Sábado | 27.135 |
| Domingo | **25.576** |

- **Hay un patrón semanal claro:** de martes a viernes la demanda es parecida, el lunes algo menor, y baja el sábado y aún más el domingo.
- **Los puntos bajos en días laborables** podrían ser festivos, pero hay que comprobarlo mirando las fechas.
- **Los puntos altos** también conviene identificarlos, por ejemplo con `y.nlargest(5)`.

Para el markdown:

> La demanda depende del día de la semana: la mediana ronda los 30.000 MW en los laborables, baja a unos 27.100 el sábado y a unos 25.600 el domingo. Esto apunta a una estacionalidad semanal, que comprobaremos con la descomposición y la ACF.

A diferencia de Google, donde no había una estacionalidad relevante, aquí el día de la semana sí importa. Para verlo por mes, el código es el mismo con `demanda_dias["Mes"] = demanda_dias.index.month` y `x='Mes'`, sin `order`.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 09:32:00 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
pero lo quiero para todo el horizonte temporal
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Entiendo que lo quieres de 2021 a 2023. Te doy dos gráficas: una **a lo largo del tiempo**, como la `YearMonth` de clase, y otra **por día de la semana y año**. Ambas usan `demanda_diaria` en vez de `y`:

```python
# Los tres años completos
demanda_dias = pd.DataFrame(demanda_diaria).copy()

nombres = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
demanda_dias["Dia"] = demanda_dias.index.dayofweek.map(dict(enumerate(nombres)))
demanda_dias["YearMonth"] = demanda_dias.index.strftime("%Y-%m")      # 2021-01, 2021-02…
demanda_dias["Año"] = demanda_dias.index.year
```

## 1. A lo largo del tiempo
Una caja por mes, 36 en total, cada una con los valores diarios de ese mes:

```python
plt.figure(figsize=(20, 5))
sns.boxplot(x='YearMonth', y='demanda_real', data=demanda_dias, color=sns.color_palette('pastel')[0])
plt.xlabel('Mes')
plt.ylabel('Demanda media diaria (MW)')
plt.title('Boxplot de la demanda real por mes y año (2021-2023)')
plt.xticks(rotation=45)
plt.show()
```

## 2. Por día de la semana y año

```python
plt.figure(figsize=(15, 5))
# hue separa cada día en una caja por año
sns.boxplot(x='Dia', y='demanda_real', hue='Año', data=demanda_dias, order=nombres, palette='pastel')
plt.xlabel('Día de la semana')
plt.ylabel('Demanda media diaria (MW)')
plt.title('Boxplot de la demanda real por día de la semana y año (2021-2023)')
plt.show()
```

**¿Por qué no una caja por cada fecha?** Con datos diarios, cada fecha tiene un solo valor. Podrías hacerla con las 24 horas de `demanda_rellena`, pero serían 1.095 cajas y no se leería nada. Para ver cada día a lo largo del tiempo, usa una línea: `demanda_diaria.plot(figsize=(15, 5))`.

## Ojo con 2023
Estas gráficas ya no solo localizan huecos: **muestran cómo se comporta la demanda en el test**. El grupo acordó no mirarlo hasta la evaluación final, y en la entrevista os pueden preguntar si influyó en el modelo.

Mi recomendación es entregar el EDA con 2021 y 2022. Solo tienes que cambiar la primera línea, y los años de los títulos:

```python
demanda_dias = pd.DataFrame(demanda_diaria.loc[:"2022-12-31"]).copy()
```

Si prefieres dejar los tres años, háblalo antes con Pablo y Rodrigo, indícalo en el markdown y no bases en 2023 ninguna decisión: ni retardos, ni variables, ni transformaciones.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 09:32:46 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_selection>The user selected the lines 1 to 6 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb:
demanda_dias = pd.DataFrame(demanda_diaria).copy()

# dayofweek da 0 = lunes … 6 = domingo; lo cambiamos por el nombre
nombres = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
demanda_dias["YearMonth"] = demanda_dias.index.dayofweek.map(dict(enumerate(nombres)))
demanda_dias

This may or may not be related to the current task.</ide_selection>
Pero me quedará muy grande asi que hazlo por yearmonth
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
En tu celda, `YearMonth` está guardando el día de la semana (lunes, martes…), no el mes. Cámbiala por esta:

```python
demanda_dias = pd.DataFrame(demanda_diaria).copy()

# Año y mes de cada fecha: 2021-01, 2021-02…
demanda_dias["YearMonth"] = demanda_dias.index.to_period("M")
demanda_dias
```

Y la gráfica, con una caja por mes:

```python
plt.figure(figsize=(20, 5))

# Gráfico de cajas: cada caja resume los días de un mes
sns.boxplot(x='YearMonth', y='demanda_real', data=demanda_dias, color=sns.color_palette('pastel')[0])

# Añadir etiquetas y título
plt.xlabel('Mes')
plt.ylabel('Demanda media diaria (MW)')
plt.title('Boxplot de la demanda real por mes y año')
plt.xticks(rotation=45)
plt.show()
```

`to_period("M")` es lo mismo que se usa en clase. La `"M"` agrupa por mes; con la `"D"` que tenías antes, cada fecha era un grupo.

Salen **36 cajas** con los tres años, o 24 si usas solo 2021 y 2022, que es lo que te recomiendo para no mirar el test:

```python
demanda_dias = pd.DataFrame(demanda_diaria.loc[:"2022-12-31"]).copy()
```

## Qué se ve en 2021 y 2022
- **Dos picos al año:** en invierno (enero) y en verano (julio).
- **Mínimos en primavera y otoño**, sobre todo en abril, mayo y octubre.
- **Enero de 2021 es el mes más alto**, y coincide con la borrasca Filomena.

Para el markdown:

> La demanda tiene un patrón anual con dos máximos, en invierno y en verano, y mínimos en primavera y otoño. Es compatible con el uso de calefacción y aire acondicionado, aunque no tenemos datos de temperatura para comprobarlo.

Esta gráfica muestra el patrón **anual**, pero no el **semanal**, porque cada caja mezcla laborables y fines de semana. Conserva también la de los días de la semana: son solo 7 cajas y es la que justifica el ciclo de 7 días.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 09:42:21 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
hazme ahora la descomposicion de la serie de demanda
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Es la misma función de clase con `period=7` en vez de 5: la bolsa abre 5 días por semana, pero la demanda existe los 7.

## 1. Descomposición

```python
import statsmodels.api as sm      # si no lo tienes ya en los imports

# Solo 2021 y 2022: de aquí salen decisiones de modelado
y = demanda_diaria.loc[:"2022-12-31"]

# Aditivo: demanda = tendencia + estacionalidad + residuo
demanda_dec = sm.tsa.seasonal_decompose(y, model='additive', period=7)

fig = demanda_dec.plot()
fig.set_size_inches((16, 12))
fig.tight_layout()
plt.show()
```

## 2. Fuerza de cada componente
Como se vio en clase, la función **siempre** dibuja una estacionalidad, aunque no exista. Por eso hay que medirla:

```python
R = demanda_dec.resid.dropna()            # residuo (los 3 primeros y 3 últimos días no tienen)
T = demanda_dec.trend.loc[R.index]        # tendencia
S = demanda_dec.seasonal.loc[R.index]     # estacionalidad

# Cerca de 1: componente fuerte. Cerca de 0: no existe
F_T = max(0, 1 - R.var() / (T + R).var())
F_S = max(0, 1 - R.var() / (S + R).var())
print(f"Fuerza de la tendencia: {F_T:.3f}")             # 0.889
print(f"Fuerza de la estacionalidad: {F_S:.3f}")        # 0.869
```

## 3. Qué suma o resta cada día

```python
nombres = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
semana = demanda_dec.seasonal.iloc[:7]      # el patrón se repite cada 7 días
pd.Series(semana.values, index=[nombres[d] for d in semana.index.dayofweek]).reindex(nombres).round(0)
```

| Lunes | Martes | Miércoles | Jueves | Viernes | Sábado | Domingo |
|---|---|---|---|---|---|---|
| +511 | +1.311 | +1.347 | +1.280 | +1.034 | −1.843 | **−3.640** |

## Cómo leer la gráfica
- **Tendencia:** es una media móvil de 7 días. No sube ni baja de forma constante, sino que ondula con las estaciones. Su fuerza (0,889) **no significa que la demanda crezca**: con periodo 7, el patrón anual queda dentro de la tendencia.
- **Estacionalidad:** el ciclo semanal, con una fuerza de **0,869**. En Google era prácticamente nula.
- **Residuo:** lo que no explican las otras dos. La mayoría está cerca de 0, pero hay caídas fuertes el 6 de enero, el 12 de octubre y el 1 de noviembre. Son **festivos nacionales**, lo que sugiere incluir el festivo como variable.

## Para el markdown

> Descomponemos la serie con un modelo aditivo y periodo 7. La estacionalidad semanal es fuerte ($F_S$ = 0,869): el domingo resta unos 3.600 MW y los días centrales suman unos 1.300. La tendencia ($F_T$ = 0,889) recoge sobre todo la variación anual, no un crecimiento sostenido. Los mayores residuos negativos coinciden con festivos nacionales.

**Te pueden preguntar por qué aditivo.** Es adecuado si el tamaño del ciclo semanal no crece con el nivel de la demanda. Aquí lo asumimos, y falta comprobarlo. ¿Lo hacemos ahora, o seguimos con el test de Dickey-Fuller, que es lo siguiente en clase?
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 09:47:45 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_selection>The user selected the lines 1 to 6 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb:
google_dec = sm.tsa.seasonal_decompose(demanda_diaria, model='additive', period=7)  # semana de negociación
#model puedo cambiarlo a modelo multiplicativo. Averiguar bien ambos como deben funcionar
fig = google_dec.plot()
fig.set_size_inches((16, 12))
fig.tight_layout()
plt.show()

This may or may not be related to the current task.</ide_selection>


<pasted_content id="a6e9">
google_dec = sm.tsa.seasonal_decompose(demanda_diaria, model='additive', period=7)  # semana de negociación
#model puedo cambiarlo a modelo multiplicativo. Averiguar bien ambos como deben funcionar
fig = google_dec.plot()
fig.set_size_inches((16, 12))
fig.tight_layout()
plt.show()
</pasted_content id="a6e9">

para mi caso es modelo aditivo o multiplicativo? y debo indicarle que empiece el dia lunes ?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**Usa el aditivo, y no hace falta que empiece en lunes.**

## ¿Aditivo o multiplicativo?
La pregunta es si el ciclo semanal **se hace más grande cuando sube la demanda**:

- **Aditivo** (tendencia **+** estacionalidad + residuo): el domingo baja siempre unos MW parecidos, por ejemplo 3.600.
- **Multiplicativo** (tendencia **×** estacionalidad × residuo): el domingo baja siempre un porcentaje parecido, por ejemplo un 12 %, así que baja más MW cuando la demanda es alta. Es el caso de los souvenirs de clase.

Para comprobarlo:

```python
y = demanda_diaria.loc[:"2022-12-31"]      # sin 2023, que es el test

# Nivel y amplitud (máximo - mínimo) de cada semana completa, de lunes a domingo
semanas = y.resample("W-SUN").agg(["mean", "max", "min", "count"])
semanas = semanas[semanas["count"] == 7]
semanas["amplitud"] = semanas["max"] - semanas["min"]

print(f"Correlación nivel-amplitud: {semanas['mean'].corr(semanas['amplitud']):.2f}")     # 0.18
```

| Semanas | Demanda media (MW) | Amplitud media (MW) |
|---|---|---|
| Demanda baja | 27.076 | 5.404 |
| Demanda media | 29.065 | 5.579 |
| Demanda alta | 31.199 | 5.667 |

La demanda sube un 15 % de las semanas bajas a las altas, pero la amplitud solo un 5 %. La correlación es débil (**0,18**), así que la amplitud apenas depende del nivel.

**La diferencia entre ambos es mínima:** el residuo medio es de 435 MW con el aditivo y 434 con el multiplicativo. Con un empate así, elijo el aditivo porque es más simple, se interpreta en MW y es el que requieren las medidas de fuerza $F_T$ y $F_S$ de clase.

## ¿Tiene que empezar en lunes?
No. Tu serie empieza en **viernes** (01/01/2021), y `period=7` solo indica que el patrón se repite cada 7 días. La función compara cada día con el de 7 días antes y después, así que los viernes se agrupan con los viernes.

Lo he probado empezando el lunes 04/01/2021 y el patrón es casi el mismo: el domingo resta 3.644 MW en vez de 3.640. La pequeña diferencia se debe a quitar 3 días. Lo que sí importa es que **no falte ningún día**, y ya lo comprobaste.

## Tu celda corregida

```python
# Aditivo: la amplitud semanal apenas depende del nivel de la demanda (r = 0,18)
# period=7: el patrón se repite cada semana
demanda_dec = sm.tsa.seasonal_decompose(y, model='additive', period=7)

fig = demanda_dec.plot()
fig.set_size_inches((16, 12))
fig.tight_layout()
plt.show()
```

He cambiado `google_dec` por `demanda_dec`, el comentario «semana de negociación», que era de la bolsa, y `demanda_diaria` por `y`, para no decidir el modelo mirando 2023.

**Para la entrevista:** «Elegimos el aditivo porque la amplitud semanal casi no cambia con el nivel de la demanda: la correlación es 0,18. Probamos el multiplicativo y el residuo era prácticamente igual, así que nos quedamos con el más simple».
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 09:51:02 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/clases/1_AnalisisSeriesTemporales.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
que pasa si pongo el 2023 tambien para analizar?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**El código funciona igual, pero estarías mirando el test antes de tiempo.** Mi recomendación es dejar 2023 fuera del análisis.

## Por qué es un problema
2023 hace de «futuro desconocido»: sirve para medir cómo predice el modelo con datos que nadie ha visto. El EDA no entrena nada, pero **de él salen decisiones**:

| Lo que ves en el EDA | Lo que decides |
|---|---|
| Ciclo semanal, ACF | Qué retardos usar |
| Amplitud según el nivel | Si transformar la serie |
| Tendencia | Si diferenciar |
| Días raros | Qué variables añadir (festivos, mes) |

Si tomas esas decisiones viendo 2023, el modelo queda adaptado en parte al test. El error final puede salir **mejor de lo que sería en la realidad**, y ya no hay otro año con el que comprobarlo. Es una fuga de información, aunque el modelo nunca se entrene con 2023.

Además, rompería lo que acordó el grupo: 2021 y 2022 para decidir, y 2023 una sola vez, al final.

## Qué puedes hacer con 2023

| Uso | ¿Se puede? |
|---|---|
| Contar nulos, buscar huecos y fechas repetidas | Sí |
| Rellenar sus huecos con la regla decidida en 2021 y 2022 | Sí |
| Pasarlo de horas a días | Sí |
| Cajas, descomposición, ACF, ADF y transformaciones | **No**, hasta la evaluación final |

Lo que ya has hecho con los datos faltantes está bien. El corte va justo después de crear `demanda_diaria`:

```python
# A partir de aquí, todo el análisis usa y
y = demanda_diaria.loc[:"2022-12-31"]
```

Usa `y` en las cajas, la descomposición y todo lo que venga después.

## «Pero en clase usaron toda la serie»
Sí, porque ese notebook solo **analiza** la serie y no evalúa ningún modelo. El propio notebook avisa al hablar de Box-Cox: si la transformación forma parte de un modelo de predicción, λ debe estimarse solo con el entrenamiento.

**¿Y si ya has visto las gráficas con 2023?** No pasa nada grave: rehazlas con `y` y basa las decisiones solo en 2021 y 2022. Si quieres analizar 2023, hazlo al final, después de evaluar los modelos, para explicar **por qué** fallan donde fallan.

**Para la entrevista:** «Revisamos la calidad de los tres años, pero el análisis y las decisiones se hicieron solo con 2021 y 2022, para que 2023 fuera un test no visto».
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 09:57:18 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_selection>The user selected the lines 1 to 33 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb:
# Las dos demandas, sin zona horaria para que el eje muestre la hora local
demandas = horario[["demanda_real", "demanda_prevista"]].tz_localize(None)

# Horas sin demanda_real y los 6 días a los que pertenecen
horas_nulas = demandas[demandas["demanda_real"].isna()].index
dias_nulos = horas_nulas.normalize().unique()

fig, axs = plt.subplots(3, 2, figsize=(16, 12), sharey=True)

for ax, dia in zip(axs.flatten(), dias_nulos):
    # Trozo de 3 días: el anterior, el del hueco y el siguiente
    inicio = dia - pd.Timedelta(days=1)
    fin = dia + pd.Timedelta(days=2)
    trozo = demandas[(demandas.index >= inicio) & (demandas.index < fin)]

    ax.plot(trozo["demanda_prevista"], color="tab:orange", linewidth=2, linestyle="--", label="demanda_prevista")
    ax.plot(trozo["demanda_real"], color="tab:blue", linewidth=2, label="demanda_real")

    # Sombrear las horas sin demanda_real
    nulas = horas_nulas[horas_nulas.normalize() == dia]
    ax.axvspan(nulas.min(), nulas.max(), color="tab:red", alpha=0.15, label="Sin demanda_real")

    # En cuántas de esas horas sí hay demanda_prevista
    con_prevista = demandas.loc[nulas, "demanda_prevista"].notna().sum()
    ax.set_title(f"{dia:%d/%m/%Y}: hay prevista en {con_prevista} de las {len(nulas)} horas sin dato")
    ax.set_ylabel("MW")
    ax.tick_params(axis="x", rotation=30)

# Una sola leyenda para toda la figura
handles, labels = axs[0, 0].get_legend_handles_labels()
fig.legend(handles, labels, loc="upper center", ncol=3)
fig.tight_layout(rect=(0, 0, 1, 0.96))      # deja sitio arriba para la leyenda
plt.show()

This may or may not be related to the current task.</ide_selection>


<pasted_content id="a6e9">
# Las dos demandas, sin zona horaria para que el eje muestre la hora local
demandas = horario[["demanda_real", "demanda_prevista"]].tz_localize(None)

# Horas sin demanda_real y los 6 días a los que pertenecen
horas_nulas = demandas[demandas["demanda_real"].isna()].index
dias_nulos = horas_nulas.normalize().unique()

fig, axs = plt.subplots(3, 2, figsize=(16, 12), sharey=True)

for ax, dia in zip(axs.flatten(), dias_nulos):
    # Trozo de 3 días: el anterior, el del hueco y el siguiente
    inicio = dia - pd.Timedelta(days=1)
    fin = dia + pd.Timedelta(days=2)
    trozo = demandas[(demandas.index >= inicio) & (demandas.index < fin)]

    ax.plot(trozo["demanda_prevista"], color="tab:orange", linewidth=2, linestyle="--", label="demanda_prevista")
    ax.plot(trozo["demanda_real"], color="tab:blue", linewidth=2, label="demanda_real")

    # Sombrear las horas sin demanda_real
    nulas = horas_nulas[horas_nulas.normalize() == dia]
    ax.axvspan(nulas.min(), nulas.max(), color="tab:red", alpha=0.15, label="Sin demanda_real")

    # En cuántas de esas horas sí hay demanda_prevista
    con_prevista = demandas.loc[nulas, "demanda_prevista"].notna().sum()
    ax.set_title(f"{dia:%d/%m/%Y}: hay prevista en {con_prevista} de las {len(nulas)} horas sin dato")
    ax.set_ylabel("MW")
    ax.tick_params(axis="x", rotation=30)

# Una sola leyenda para toda la figura
handles, labels = axs[0, 0].get_legend_handles_labels()
fig.legend(handles, labels, loc="upper center", ncol=3)
fig.tight_layout(rect=(0, 0, 1, 0.96))      # deja sitio arriba para la leyenda
plt.show()
</pasted_content id="a6e9">

entonces aqui debe saltarse el 2023
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
No es obligatorio, porque esta gráfica es de calidad de datos, pero **yo lo quitaría**: con ella justificas usar la prevista para rellenar, y queda más limpio decidirlo solo con 2021 y 2022.

Cambia dos líneas. La primera, para filtrar los datos:

```python
# Las dos demandas, sin zona horaria para que el eje muestre la hora local
demandas = horario[["demanda_real", "demanda_prevista"]].tz_localize(None)
demandas = demandas[demandas.index < "2023-01-01"]      # 2023 es el test
```

La segunda, porque ahora son **4 días** en vez de 6 y con 3 × 2 quedarían dos paneles vacíos:

```python
fig, axs = plt.subplots(2, 2, figsize=(16, 9), sharey=True)
```

El resto de la celda no cambia. Corrige solo el comentario «los 6 días» por «los 4 días». Deben salir el 22/05/2021, el 07/11/2021, el 27/07/2022 y el 13/12/2022.

**No filtres `horario`**, solo `demandas`. El relleno sí debe aplicarse a los tres años, porque 2023 también tiene 34 horas sin dato (el 18/04 y el 05/11) y hacen falta para evaluar los modelos al final:

```python
demanda_rellena = horario["demanda_real"].fillna(horario["demanda_prevista"])      # los tres años
```

Para el markdown:

> Decidimos cómo rellenar los huecos mirando solo 2021 y 2022. Después aplicamos la misma regla a 2023, sin usar sus datos para elegirla.

Haz lo mismo en la otra gráfica de los días con huecos, la que solo dibuja `demanda_real`: añade `serie = serie[serie.index < "2023-01-01"]` después de crear `serie` y cambia también a `2, 2`.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 10:04:02 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_selection>The user selected the lines 1 to 7 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb:
# Primero, la prevista de REE: cubre 5 de los 6 días
horario = horario["demanda_real"].fillna(horario["demanda_prevista"])
print(f"Horas sin dato tras usar la prevista: {horario.isna().sum()}")

# Después, el 22/05/2021 con el método de menor MAE
horario = horario.fillna(rellenos["semana anterior ajustada"])
print(f"Horas sin dato al final: {horario.isna().sum()}")

This may or may not be related to the current task.</ide_selection>


<pasted_content id="a6e9">
# Primero, la prevista de REE: cubre 5 de los 6 días
horario = horario["demanda_real"].fillna(horario["demanda_prevista"])
print(f"Horas sin dato tras usar la prevista: {horario.isna().sum()}")

# Después, el 22/05/2021 con el método de menor MAE
horario = horario.fillna(rellenos["semana anterior ajustada"])
print(f"Horas sin dato al final: {horario.isna().sum()}")
</pasted_content id="a6e9">

debes filtrar para no rellenar datos que sean superiores a la fecha de 2023
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
De acuerdo: en tu EDA puedes dejar 2023 fuera también del relleno, porque los modelos ya rellenan ese año con [series.py](practica2_demanda_electrica/src/utils/series.py). Con esto, olvida lo que te dije antes de rellenar los tres años aquí.

```python
# Solo 2021 y 2022: 2023 es el test y no se usa en el análisis
horario_eda = horario[horario.index < "2023-01-01"]

# Primero, la prevista de REE: cubre 3 de los 4 días
demanda_rellena = horario_eda["demanda_real"].fillna(horario_eda["demanda_prevista"])
print(f"Horas sin dato tras usar la prevista: {demanda_rellena.isna().sum()}")      # 17

# Después, el 22/05/2021 con el método de menor MAE
demanda_rellena = demanda_rellena.fillna(rellenos["semana anterior ajustada"])
print(f"Horas sin dato al final: {demanda_rellena.isna().sum()}")                   # 0
```

## Tu celda tenía además un error
`horario = horario["demanda_real"].fillna(...)` **sobrescribe la tabla entera con una sola columna**. Pierdes `demanda_prevista`, `precio_spot` y `pvpc`, y si ejecutas la celda dos veces da `KeyError: 'demanda_real'`. Por eso guardo el resultado en `demanda_rellena`.

**Si ya la ejecutaste**, vuelve a ejecutar la celda que carga `horario` desde el CSV y la que convierte `fecha_hora` antes de usar esta.

## El paso a días

```python
demanda_diaria = demanda_rellena.resample("D").mean()
demanda_diaria.index = demanda_diaria.index.tz_localize(None)
demanda_diaria = demanda_diaria.asfreq("D")

print(f"Días: {len(demanda_diaria)} | Sin dato: {demanda_diaria.isna().sum()}")     # 730 | 0
```

Ahora `demanda_diaria` ya **solo tiene 2021 y 2022**, así que puedes usarla directamente en las cajas, la descomposición y lo que sigue, sin crear `y`. Si en alguna celda ya usas `y`, añade `y = demanda_diaria` y funcionará igual.

Para el markdown:

> En 2021 y 2022 faltan 68 horas de `demanda_real`: 51 se rellenan con la demanda prevista de REE y las 17 del 22/05/2021, con la semana anterior ajustada. 2023 se reserva como test y no se usa en este análisis.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 10:34:22 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
no se si deberia hacer la interpolacion en el año 2023 o no tocarlo? porque entiendo que el test no se debe tocar pero si los datos vienen mal agregados de fecha que hago? por ejemplo la correccion de la zone madrid y tal del añó 2023 no la estaria haciendo en el test
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**Sí hay que corregir 2023 igual que los otros años.** «No tocar el test» significa no usarlo para **decidir ni aprender**, no dejarlo sin preparar. Si entrenas con días en hora peninsular y evalúas con días mal cortados, la comparación no vale.

## Preparar no es aprender

| Acción | ¿En 2023? | Motivo |
|---|---|---|
| Convertir a `Europe/Madrid` | **Sí** | Es una corrección fija, no depende de los datos |
| Pasar de horas a días con la media | **Sí** | Misma definición para todos los años |
| Rellenar huecos con la regla ya elegida | **Sí** | La regla se eligió con 2021 y 2022 |
| Elegir el método de relleno con 2023 | **No** | Sería decidir mirando el test |
| Calcular con 2023 medias, escalado o λ de Box-Cox | **No** | Sería aprender del test |
| Cajas, descomposición o ACF de 2023 | **No** | De ahí salen decisiones de modelado |

## En tu caso
- **La zona horaria ya la corriges en los tres años**, porque la conversión va al cargar `horario`, antes de filtrar.
- **Los huecos de 2023 no necesitan interpolación.** Son dos días, el 18/04 y el 05/11, y los dos tienen `demanda_prevista` en las 17 horas.
- **Los modelos ya usan 2023 preparado:** [series.py](practica2_demanda_electrica/src/utils/series.py) corrige la zona, rellena y agrega los tres años con la misma regla.

## Qué haría en tu EDA
Es mejor preparar los tres años y separar 2023 **al final** que filtrar antes de rellenar, como te puse en el mensaje anterior. Así se ve que todos reciben el mismo tratamiento:

```python
# 1. PREPARAR: la misma regla para los tres años
demanda_rellena = horario["demanda_real"].fillna(horario["demanda_prevista"])
demanda_rellena = demanda_rellena.fillna(rellenos["semana anterior ajustada"])     # solo afecta al 22/05/2021

demanda_diaria = demanda_rellena.resample("D").mean()
demanda_diaria.index = demanda_diaria.index.tz_localize(None)
demanda_diaria = demanda_diaria.asfreq("D")
print(f"Días: {len(demanda_diaria)} | Sin dato: {demanda_diaria.isna().sum()}")     # 1095 | 0

# 2. SEPARAR: a partir de aquí solo se analiza y
y = demanda_diaria.loc[:"2022-12-31"]
print(f"Días para el análisis: {len(y)}")                                           # 730
```

Desde ahí, usa siempre `y` en las gráficas y en los tests.

**Una limitación que conviene mencionar:** en esos dos días de 2023, parte del valor «real» con el que se evalúan los modelos es una estimación de REE. Son 2 de 365 y, según la simulación del grupo con 2021 y 2022, rellenar con la prevista desvía la media del día unos 34 MW (0,12 %), así que el efecto es mínimo.

**Para la entrevista:** «Aplicamos a 2023 la misma preparación que a los demás años, con reglas elegidas solo con 2021 y 2022. Lo que no hicimos fue analizarlo ni usarlo para tomar decisiones».
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 11:10:51 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_selection>The user selected the lines 1 to 7 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb:
fig, axs = plt.subplots(2, 1, figsize=(15, 9))
sm.graphics.tsa.plot_acf(demanda_diaria, lags=365, ax=axs[0], title="ACF de la demanda diaria (365 retardos)")
for ax in axs:
    ax.set_xticks(range(0, 365, 7))
    ax.set_xlabel("Retardo (días)")
fig.tight_layout()
plt.show()

This may or may not be related to the current task.</ide_selection>


<pasted_content id="a6e9">
fig, axs = plt.subplots(2, 1, figsize=(15, 9))
sm.graphics.tsa.plot_acf(demanda_diaria, lags=365, ax=axs[0], title="ACF de la demanda diaria (365 retardos)")
for ax in axs:
    ax.set_xticks(range(0, 365, 7))
    ax.set_xlabel("Retardo (días)")
fig.tight_layout()
plt.show()
</pasted_content id="a6e9">

hazme un solo grafico
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
```python
# Un solo gráfico: plt.subplots sin filas ni columnas, y ax en vez de axs[0]
fig, ax = plt.subplots(figsize=(15, 5))
sm.graphics.tsa.plot_acf(y, lags=365, ax=ax, markersize=3,
                         title="ACF de la demanda diaria (365 retardos)")

ax.set_xticks(range(0, 366, 28))      # una marca cada 4 semanas, para que se lean
ax.set_xlabel("Retardo (días)")
ax.set_ylabel("Autocorrelación")
fig.tight_layout()
plt.show()
```

El segundo panel salía vacío porque `subplots(2, 1)` creaba dos y solo dibujabas en `axs[0]`. También he cambiado `demanda_diaria` por `y`, para no incluir 2023, y las marcas del eje: cada 7 días eran 53 etiquetas y se amontonaban.

## Qué se ve

| Retardo | ACF | Significado |
|---|---|---|
| 1 | 0,68 | El día anterior |
| **7** | **0,76** | **El mismo día de la semana anterior** |
| 14 | 0,62 | Hace dos semanas |
| 182 | 0,51 | Hace medio año |
| 364 | 0,36 | Hace un año, el mismo día de la semana |

- **Picos cada 7 días:** confirman el ciclo semanal. Un día se parece más al mismo día de la semana anterior (0,76) que al día de ayer (0,68).
- **Los picos vuelven a subir hacia los 182 días:** encaja con los dos máximos de demanda al año, en invierno y en verano.
- **La zona sombreada** es la banda de confianza: los valores que quedan dentro no se distinguen de cero.

**Cuidado con los retardos altos:** con 730 días, el retardo 364 se calcula con solo 366 pares de días, así que es menos fiable que el 7.

Con 365 retardos, los picos semanales quedan muy juntos. Si quieres verlos con claridad, cambia a `lags=60` y `ax.set_xticks(range(0, 61, 7))`. Para justificar el periodo 7, esa versión es la mejor.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 11:32:19 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
como compruebo si mi serie tiene tendencia?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**Tu serie tiene una ligera tendencia a la baja (−2,6 % de 2021 a 2022), pero no una tendencia fuerte y sostenida.** Compruébalo con estas tres pruebas.

## 1. Media móvil de 365 días
Promedia un año completo, así que elimina los ciclos semanal y anual. Lo que queda es la tendencia:

```python
fig, ax = plt.subplots(figsize=(15, 5))
ax.plot(y, color="lightsteelblue", linewidth=1, label="Demanda diaria")
ax.plot(y.rolling(7).mean(), color="tab:blue", linewidth=1.5, label="Media móvil de 7 días")
ax.plot(y.rolling(365).mean(), color="tab:red", linewidth=3, label="Media móvil de 365 días")
ax.set_title("Demanda diaria y tendencia (2021-2022)")
ax.set_ylabel("MW")
ax.set_xlabel("Fecha")
ax.legend()
plt.show()
```

La línea roja empieza a finales de 2021, porque necesita 365 días previos. Está casi plana durante buena parte de 2022 y baja en el último trimestre: de 29.437 a 28.671 MW en total.

## 2. El mismo mes de cada año
Comparar enero con enero evita confundir la tendencia con las estaciones:

```python
# Media de cada mes, con un año en cada columna
meses = y.groupby([y.index.month, y.index.year]).mean().unstack()
meses["cambio (%)"] = (meses[2022] / meses[2021] - 1) * 100
meses.round(1)
```

**10 de los 12 meses bajan en 2022.** Las mayores caídas son noviembre (−9,4 %), diciembre (−7,3 %) y enero (−5,7 %, frente a un enero de 2021 muy alto). Solo suben junio y julio, un 2 %.

## 3. Test de Dickey-Fuller, como en clase

```python
from statsmodels.tsa.stattools import adfuller

# result_object=False: devuelve los valores como en clase y evita un aviso
resultado = adfuller(y, result_object=False)
print(f"Estadístico ADF: {resultado[0]:.3f}")      # -3.488
print(f"p-valor: {resultado[1]:.4f}")              # 0.0083
```

- $H_0$: la serie no es estacionaria.
- p = 0,008 < 0,05, así que **se rechaza $H_0$**: hay evidencia de que es estacionaria.

**El ADF no mide directamente la tendencia.** Comprueba si la serie deriva sin volver a su nivel, como la cotización de Google. Por eso es compatible con una bajada ligera.

## Cuidado con $F_T$ = 0,889
Parece indicar una tendencia fuerte, pero con `period=7` la «tendencia» incluye también las subidas y bajadas de invierno y verano. No la uses como prueba de que la demanda crece o decrece.

## Para el markdown

> La demanda media baja un 2,6 % de 2021 a 2022, y 10 de los 12 meses son inferiores a los del año anterior. La caída se concentra en el último trimestre. El test ADF rechaza la no estacionariedad (p = 0,008), por lo que la diferenciación no parece imprescindible. Con solo dos años no podemos saber si la bajada es una tendencia a largo plazo o algo puntual de 2022.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 11:35:15 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
algun test estadistico para comprobar la tendencia?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Sí. Te recomiendo una **regresión con la tendencia**, que además de decir si existe, da su tamaño. No necesitas instalar nada.

## 1. Regresión con errores robustos

$H_0$: no hay tendencia (la pendiente es 0). $H_1$: sí la hay.

```python
import statsmodels.formula.api as smf

datos = pd.DataFrame({"demanda": y.values,
                      "años": np.arange(len(y)) / 365,     # tiempo transcurrido, en años
                      "mes": y.index.month,
                      "dia": y.index.dayofweek})

# C(mes) y C(dia) descuentan las estaciones y el ciclo semanal: "años" mide solo la tendencia
# HAC: corrige los errores porque un día se parece al anterior (30 = retardos considerados)
modelo = smf.ols("demanda ~ años + C(mes) + C(dia)", data=datos).fit(cov_type="HAC", cov_kwds={"maxlags": 30})

print(f"Pendiente: {modelo.params['años']:.0f} MW al año")      # -758
print(f"p-valor: {modelo.pvalues['años']:.4f}")                 # 0.0049
print(modelo.conf_int().loc["años"].round(0).tolist())          # [-1285, -230]
```

Como p = 0,005 < 0,05, **se rechaza $H_0$: hay una tendencia a la baja de unos 758 MW al año**, con un intervalo del 95 % de entre −1.285 y −230. Con otros retardos, de 7 a 90, el p-valor no pasa de 0,014.

## 2. KPSS, que complementa al ADF
Aquí $H_0$ va **al revés que en el ADF**: la serie es estacionaria.

```python
from statsmodels.tsa.stattools import kpss

print(f"Alrededor de un nivel fijo: p = {kpss(y, regression='c', nlags='auto')[1]:.3f}")       # 0.022
print(f"Alrededor de una tendencia: p = {kpss(y, regression='ct', nlags='auto')[1]:.3f}")      # 0.079
```

- **Nivel fijo (p = 0,022):** se rechaza, así que la media no es del todo constante.
- **Con tendencia (p = 0,079):** no se rechaza. Es compatible con una serie estable alrededor de una recta con pendiente.

## ¿Y Mann-Kendall?
Es el test de tendencia más conocido, pero supone que los datos son independientes, y los tuyos no lo son (ACF de 0,68 en el retardo 1). Aplicado a los datos diarios da p ≈ 0,000000003, una seguridad exagerada. Es lo que evita la corrección HAC.

## No exageres la conclusión
**La significación depende del final de 2022.** Si quitas el último trimestre, la pendiente baja a −348 MW al año y deja de ser significativa (p = 0,14). Más que una bajada constante, parece una caída concentrada en esos meses.

Para el markdown:

> Una regresión que descuenta el mes y el día de la semana, con errores HAC, detecta una tendencia a la baja de 758 MW al año (p = 0,005). El KPSS también rechaza que el nivel sea constante (p = 0,022). Sin embargo, sin el último trimestre de 2022 la tendencia deja de ser significativa (p = 0,14), y con dos años no podemos asegurar que continúe.

**Para la entrevista:** «El ADF rechaza que la serie derive sin control y la regresión detecta una bajada ligera. No se contradicen: la serie oscila de forma estable alrededor de un nivel que baja un poco».
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 11:40:01 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
ahora, como puedo saber si es encesario ahcer transformacion de potencia de la serie?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**En tu caso no es necesaria.** Una transformación de potencia sirve para estabilizar la varianza cuando las oscilaciones crecen con el nivel, y aquí no hay evidencia de que eso ocurra.

## Cómo comprobarlo, como en clase
Para cada mes se compara el **nivel** (demanda media) con la **dispersión** (cuánto varía la demanda de un día a otro):

```python
from scipy.stats import boxcox, pearsonr

# La serie original y las tres transformaciones de clase
valores_boxcox, lambda_ = boxcox(y)
transformaciones = {
    "Original": y,
    "Raíz cuadrada": np.sqrt(y),
    "Logaritmo": np.log(y),
    f"Box-Cox (λ = {lambda_:.2f})": pd.Series(valores_boxcox, index=y.index),
}

meses = y.index.to_period("M")
nivel = y.groupby(meses).mean()                          # demanda media de cada mes

fig, axs = plt.subplots(1, 4, figsize=(20, 4.5))
for ax, (nombre, serie) in zip(axs, transformaciones.items()):
    dispersion = serie.diff().groupby(meses).std()       # variación de un día a otro en cada mes
    r, p = pearsonr(nivel, dispersion)                   # H0: no hay relación lineal

    sns.regplot(x=nivel, y=dispersion, ax=ax)
    ax.set_title(f"{nombre}\nr = {r:.2f}, p = {p:.3f}")
    ax.set_xlabel("Demanda media del mes (MW)")
    ax.set_ylabel("Desv. típica de las variaciones diarias")

fig.tight_layout()
plt.show()
```

Lo que buscas es **r cerca de 0**: la dispersión no depende del nivel.

| Serie | r | p-valor | Lectura |
|---|---|---|---|
| **Original** | **0,22** | 0,297 | Relación débil y no significativa |
| Raíz cuadrada | −0,14 | 0,524 | Parecida a la original, sin una mejora clara |
| Logaritmo | −0,45 | 0,026 | **Empeora:** crea una relación inversa |
| Box-Cox (λ = 1,69) | 0,56 | 0,004 | **Empeora:** aumenta la relación |

## Por qué no transformar
- **La relación original se debe a un solo mes.** Sin enero de 2021, el de la borrasca Filomena, r pasa de 0,22 a −0,12.
- **La raíz cuadrada no compensa:** pasa de 0,22 a −0,14, y ninguno de los dos es significativo. A cambio, habría que deshacer la transformación en cada predicción.
- **Encaja con la descomposición:** la amplitud semanal tampoco dependía del nivel (r = 0,18), y por eso elegimos el modelo aditivo.

**¿Por qué Box-Cox empeora, si elige λ automáticamente?** Porque `scipy` busca que los valores se parezcan a una distribución normal, no que la varianza sea constante. Es lo mismo que se vio en clase con Google.

**No compares las varianzas totales** de cada serie: el logaritmo siempre da un número mucho menor, pero solo por el cambio de escala.

## Para el markdown

> La dispersión de las variaciones diarias no depende de forma significativa del nivel de la demanda (r = 0,22, p = 0,30), y la relación desaparece al excluir enero de 2021 (r = −0,12). El logaritmo y Box-Cox la empeoran, y la raíz cuadrada no aporta una mejora clara. No aplicamos ninguna transformación de potencia.

**Una limitación:** son solo 24 meses, así que el test tiene poca capacidad para detectar relaciones débiles. No demuestra que no exista ninguna, sino que no hay motivos para transformar.

Lo siguiente en clase es la **diferenciación**, que no corrige la varianza, sino los cambios de nivel.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 11:58:35 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>


<pasted_content id="a6e9">
demanda_diaria_dif = demanda_diaria.diff().dropna()

ax = demanda_diaria_dif.plot(figsize=(10, 5))
ax.set_title('Diferenciación de la demanda diaria')
ax.get_legend().set_visible(False)
</pasted_content id="a6e9">

?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Si te sale `AttributeError: 'NoneType' object has no attribute 'set_visible'`, el fallo está en la **última línea: bórrala**. En clase `google_serie` era un DataFrame y su gráfica traía leyenda. `demanda_diaria` es una Serie, no tiene leyenda y no hay nada que ocultar.

```python
# Cambio de un día al siguiente: demanda de hoy - demanda de ayer
y_dif = y.diff().dropna()

fig, ax = plt.subplots(figsize=(15, 5))
ax.plot(y_dif, linewidth=1)
ax.axhline(0, color="grey", linewidth=1)
ax.set_title("Demanda diaria diferenciada: diff(1)")
ax.set_ylabel("Cambio respecto al día anterior (MW)")
ax.set_xlabel("Fecha")
plt.show()
```

Uso `y` para no incluir 2023. `dropna()` quita el primer día, que no tiene día anterior, y quedan 729.

## En tu caso falta un paso: la diferencia semanal
`diff()` resta el día anterior, pero el ciclo semanal sigue ahí: cada sábado baja y cada lunes sube. Para quitarlo, se resta el **mismo día de la semana anterior**:

```python
# Demanda de hoy - demanda de hace 7 días: lunes con lunes, domingo con domingo
y_dif7 = y.diff(7).dropna()

fig, ax = plt.subplots(figsize=(15, 5))
ax.plot(y_dif7, linewidth=1)
ax.axhline(0, color="grey", linewidth=1)
ax.set_title("Demanda diaria con diferenciación estacional: diff(7)")
ax.set_ylabel("Cambio respecto a la semana anterior (MW)")
ax.set_xlabel("Fecha")
plt.show()
```

## Qué consigue cada una

```python
from statsmodels.tsa.stattools import acf, adfuller

for nombre, serie in {"original": y, "diff(1)": y_dif, "diff(7)": y_dif7}.items():
    p = adfuller(serie, result_object=False)[1]
    print(f"{nombre}: desv. típica = {serie.std():.0f}, ACF(7) = {acf(serie, nlags=7)[7]:.2f}, p-valor ADF = {p:.4f}")
```

| Serie | Desv. típica (MW) | ACF en el retardo 7 | p-valor ADF |
|---|---|---|---|
| Original | 2.795 | 0,76 | 0,0083 |
| `diff(1)` | 2.239 | **0,84** | < 0,0001 |
| `diff(7)` | **1.856** | **−0,19** | < 0,0001 |

- **`diff(1)` no elimina el ciclo semanal**: la ACF en el retardo 7 incluso sube a 0,84.
- **`diff(7)` sí lo quita** casi por completo y deja la serie con menos variación.

**¿Hace falta diferenciar?** Según el ADF, no es imprescindible: la serie original ya rechaza la no estacionariedad (p = 0,008), a diferencia de Google. El ciclo semanal también se puede recoger con los retardos y el día de la semana como variable. Decídelo al comparar los modelos, no solo con el EDA.

Para el markdown:

> La diferenciación de orden 1 no elimina la estacionalidad semanal (ACF de 0,84 en el retardo 7), mientras que la estacional de orden 7 la reduce a −0,19. Como la serie original ya es estacionaria según el ADF, la diferenciación no es imprescindible y se valorará en el modelado.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 12:00:29 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_selection>The user selected the lines 1 to 11 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb:
_, axs = plt.subplots(1, 2, figsize=(15, 5))
series = [demanda_diaria,y_dif7]
titulos = ['Original','Diferenciación']
axs = axs.flatten()
sns.set(font_scale = 1)
for df, ax, titulo in  zip(series,axs,titulos):
    sns.histplot(df,kde=True,stat='count', ax=ax)
    ax.set_title(titulo)
    ax.set_xlabel('Demanda diaria')
    ax.get_legend().set_visible(False)
plt.show()

This may or may not be related to the current task.</ide_selection>


<pasted_content id="a6e9">
_, axs = plt.subplots(1, 2, figsize=(15, 5))
series = [demanda_diaria,y_dif7]
titulos = ['Original','Diferenciación']
axs = axs.flatten()
sns.set(font_scale = 1)
for df, ax, titulo in  zip(series,axs,titulos):
    sns.histplot(df,kde=True,stat='count', ax=ax)
    ax.set_title(titulo)
    ax.set_xlabel('Demanda diaria')
    ax.get_legend().set_visible(False)
plt.show()
</pasted_content id="a6e9">
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Es el mismo error de antes: `ax.get_legend().set_visible(False)` falla porque tus series no generan leyenda. Aquí tienes la celda corregida y probada:

```python
fig, axs = plt.subplots(1, 2, figsize=(15, 5))

series = [y, y_dif7]
titulos = ["Original", "Diferenciación estacional: diff(7)"]
etiquetas = ["Demanda media diaria (MW)", "Cambio respecto a la semana anterior (MW)"]

for ax, serie, titulo, etiqueta in zip(axs, series, titulos, etiquetas):
    sns.histplot(serie, kde=True, stat="count", ax=ax)      # kde=True añade la curva suavizada
    ax.axvline(serie.mean(), color="tab:red", linestyle="--", label=f"Media: {serie.mean():.0f} MW")
    ax.set_title(titulo)
    ax.set_xlabel(etiqueta)
    ax.set_ylabel("Número de días")
    ax.legend()

fig.tight_layout()
plt.show()
```

Además del error, he cambiado:
- **`demanda_diaria` por `y`**, para que las dos series sean de 2021 y 2022.
- **La etiqueta del eje X**, distinta en cada gráfica: la segunda no es demanda, sino un **cambio** de demanda.
- **`axs.flatten()` y `sns.set(...)`**, que he quitado: el primero no hace falta con una sola fila y el segundo cambia el estilo de todas las gráficas siguientes.

## Qué se ve

| | Original | `diff(7)` |
|---|---|---|
| Media | 29.054 MW | **−60 MW** |
| Desviación típica | 2.795 MW | 1.856 MW |
| Rango | 20.692 a 36.930 | −7.352 a 11.228 |

- **La serie diferenciada se centra casi en 0:** de media, un día se parece mucho al mismo día de la semana anterior. El 58 % de los días cambia menos de 1.000 MW.
- **Tiene colas largas:** unos pocos días cambian muchísimo. Las mayores caídas son el 26/12/2022, el Viernes Santo de 2022 y de 2021, y la Navidad de 2021.
- **Un festivo afecta dos veces:** baja ese día y «sube» a la semana siguiente, al compararse con él. La mayor subida (11.228 MW) es la del 08/01/2021, porque se compara con Año Nuevo.

**No buscamos que sea una distribución normal.** Como dice el notebook de clase, el objetivo de diferenciar es que la serie deje de depender del tiempo.

Para el markdown:

> Tras la diferenciación estacional, la serie queda centrada cerca de cero (media de −60 MW) y con menos dispersión. Las colas corresponden sobre todo a festivos, que provocan una caída ese día y una subida una semana después. Esto refuerza la idea de incluir los festivos como variable.

Lo siguiente en clase es la ACF de la serie diferenciada, para ver si queda estructura.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 12:06:41 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/clases/1_AnalisisSeriesTemporales.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
pero que hago, la dejo diferenciada o no? ya que veo que la serie no tiene tendencia
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**No, déjala sin diferenciar.** Usa `y` como serie principal y deja `y_dif7` en el EDA solo como análisis.

## Por qué
1. **Ya es estacionaria según el ADF** (p = 0,008). En clase se diferenciaba Google porque no lo era.
2. **La tendencia es pequeña.** Un matiz: no es que no tenga, sino que baja un 2,6 % de 2021 a 2022, sobre todo en el último trimestre. No justifica por sí sola diferenciar.
3. **El ciclo semanal se puede recoger sin diferenciar**, con los retardos 1 a 7 y el día de la semana como variable.
4. **Diferenciar tiene un coste:** los festivos afectan dos veces, el día que caen y una semana después, y hay que deshacer la diferencia para obtener la predicción en MW.

## ¿Y en los modelos?
El EDA orienta, pero **lo decide el backtesting**. En Ridge, el grupo ya probó `differentiation=1`: quitaba el sesgo, pero aumentaba el error, así que no la usó.

En tu modelo, pruébalo como una opción más, sin diferenciar tú la serie a mano:

```python
# skforecast diferencia al entrenar y deshace la diferencia al predecir
ForecasterRecursive(estimator=..., lags=7, differentiation=None)      # punto de partida
ForecasterRecursive(estimator=..., lags=7, differentiation=1)         # alternativa a comparar
```

Compara las dos con el backtesting de 2022 y quédate con la de menor error. En un SVR con kernel RBF o un k-NN merece la pena probarlo, porque no extrapolan bien a niveles que no han visto en el entrenamiento.

**Ojo:** `differentiation=1` equivale a `diff(1)`, no a `diff(7)`. No elimina el ciclo semanal, así que seguirías necesitando los retardos y el día de la semana.

## Para el markdown

> No diferenciamos la serie. El ADF rechaza la no estacionariedad en la serie original (p = 0,008), la tendencia es ligera (−2,6 % entre 2021 y 2022) y la estacionalidad semanal se puede recoger con los retardos y el calendario. La diferenciación se probará como opción en los modelos y se decidirá con el backtesting de 2022.

**Para la entrevista:** «Analizamos la serie diferenciada, pero no la usamos por defecto porque la original ya es estacionaria según el ADF. Diferenciar es una opción del modelo, y la decidimos por el error de validación, no por la gráfica».
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 12:32:23 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_selection>The user selected the lines 1 to 6 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb:
plt.figure(figsize=(10, 6))
sm.graphics.tsa.plot_acf(y_dif7, lags=50)
plt.title('Función de Autocorrelación (ACF) de la serie diferenciada')
plt.xlabel('Lags')
plt.ylabel('Autocorrelación')
plt.show()

This may or may not be related to the current task.</ide_selection>


<pasted_content id="a6e9">
plt.figure(figsize=(10, 6))
sm.graphics.tsa.plot_acf(y_dif7, lags=50)
plt.title('Función de Autocorrelación (ACF) de la serie diferenciada')
plt.xlabel('Lags')
plt.ylabel('Autocorrelación')
plt.show()
</pasted_content id="a6e9">

arrojala con ejes de 7
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
```python
fig, ax = plt.subplots(figsize=(15, 5))

# ax=ax dibuja en nuestra figura; 56 retardos = 8 semanas
sm.graphics.tsa.plot_acf(y_dif7, lags=56, ax=ax, title="ACF de la serie diferenciada: diff(7)")

ax.set_xticks(range(0, 57, 7))      # una marca cada 7 días: 0, 7, 14… 56
ax.set_xlabel("Retardo (días)")
ax.set_ylabel("Autocorrelación")
fig.tight_layout()
plt.show()
```

He cambiado también `plt.figure(...)`: `plot_acf` crea su propia figura si no le pasas `ax`, así que la tuya salía vacía y sin aplicar el tamaño. Y he puesto 56 retardos en vez de 50 para que sean semanas completas.

## Qué se ve

| Retardo | ACF | ¿Fuera de la banda? |
|---|---|---|
| 1 | 0,76 | Sí |
| 2 | 0,56 | Sí |
| 3 | 0,42 | Sí |
| 7 | −0,19 | Sí, por poco |
| 14 | −0,18 | Sí, por poco |
| 21, 28, 35… | Casi 0 | No |

- **Ya no hay picos cada 7 días:** `diff(7)` ha eliminado el ciclo semanal. En la serie original, el retardo 7 tenía 0,76.
- **Queda dependencia a corto plazo:** los retardos 1 a 5 son significativos y van bajando. Si hoy la demanda está por encima de la semana pasada, mañana probablemente también lo estará.
- **Los valores negativos del 7 al 14** se deben, al menos en parte, a la propia diferenciación: un día atípico aparece con un signo ese día y con el contrario una semana después.

**Diferencia con Google:** allí la ACF quedaba casi toda dentro de la banda, sin nada que aprovechar. Aquí **sí queda información útil para predecir**, sobre todo en los días más recientes.

Para el markdown:

> Tras la diferenciación estacional desaparecen los picos cada 7 días, pero queda una dependencia a corto plazo (0,76 en el retardo 1, decreciente hasta el 5). Por tanto, para predecir interesan tanto los días más recientes como el mismo día de la semana anterior, lo que apoya usar los retardos 1 a 7.

Esto no cambia la decisión anterior: la serie sigue **sin diferenciar** y esta gráfica sirve para justificar los retardos.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 12:36:35 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
vale, ahora necesito ver los dias que se salen del patron, no se para que lo haces
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**Sirve para descubrir qué le falta saber al modelo.** La tendencia y el ciclo semanal explican los días normales. Un día que se aparta mucho tiene otra causa, y si esa causa se conoce de antemano, como un festivo, se la puedes dar al modelo como variable.

## 1. Buscar los días raros
Se usa el **residuo** de la descomposición: demanda real menos lo que tocaba por tendencia y día de la semana.

```python
import holidays      # ya está instalada en el proyecto

nombres = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
festivos = holidays.Spain(years=[2021, 2022], language="es")      # solo los nacionales
residuo = demanda_dec.resid.dropna()

dias = pd.DataFrame({"demanda (MW)": y.loc[residuo.index].round(0),
                     "residuo (MW)": residuo.round(0),
                     "día": [nombres[d] for d in residuo.index.dayofweek],
                     "festivo": [festivos.get(d, "") for d in residuo.index]})      # "" si no es festivo

# Día raro: se aparta más de 3 desviaciones típicas
limite = 3 * residuo.std()
raros = dias[dias["residuo (MW)"].abs() > limite].sort_values("residuo (MW)")
print(f"Límite: ±{limite:.0f} MW | Días raros: {len(raros)}")      # ±2116 | 18
raros
```

## 2. Dibujarlos

```python
es_festivo = dias["festivo"] != ""

fig, ax = plt.subplots(figsize=(15, 5))
ax.scatter(dias.index[~es_festivo], dias.loc[~es_festivo, "residuo (MW)"], s=12, color="grey", label="No festivo")
ax.scatter(dias.index[es_festivo], dias.loc[es_festivo, "residuo (MW)"], s=45, color="tab:red", label="Festivo nacional")
ax.axhline(limite, color="black", linestyle="--", linewidth=1, label="±3 desviaciones típicas")
ax.axhline(-limite, color="black", linestyle="--", linewidth=1)
ax.set_title("Días que se salen del patrón")
ax.set_ylabel("Residuo (MW)")
ax.set_xlabel("Fecha")
ax.legend()
plt.show()
```

## 3. Cuánto cambia la demanda en festivo

```python
dias.groupby(es_festivo)["residuo (MW)"].agg(["count", "mean"]).round(0)
```

| | Días | Residuo medio (MW) |
|---|---|---|
| No festivo | 708 | +68 |
| **Festivo nacional** | 16 | **−2.987** |

## Qué se ve
- **De los 18 días raros, 14 son festivos nacionales.** Los mayores son Reyes, Todos los Santos y el 12 de octubre.
- **Otros 3 son días señalados que la lista nacional no incluye:** Nochebuena de 2021, Jueves Santo de 2022 y el lunes 26/12/2022, festivo en muchas comunidades.
- **Solo uno se sale por arriba:** el 04/01/2021 (+2.126 MW). Está junto a Año Nuevo y Reyes, que bajan la tendencia de esa semana.

**No los elimines:** no son errores, sino demanda real que el modelo tendrá que predecir. Lo que se hace es añadir una variable `festivo` (0 o 1). No es fuga de información, porque el calendario de los próximos 7 días ya se conoce.

El efecto real de un festivo es incluso mayor que −2.987 MW, porque la tendencia es una media de 7 días y el propio festivo la baja.

Para el markdown:

> 18 días se apartan más de 3 desviaciones típicas de lo esperado, y 14 son festivos nacionales, con una caída media de unos 3.000 MW en los festivos. No los eliminamos, porque son valores reales, pero incluiremos el festivo como variable. La lista nacional no recoge los festivos autonómicos ni días como Nochebuena, y es una limitación.

**Para la entrevista:** «Buscamos los días que el patrón semanal no explica, vimos que casi todos eran festivos y por eso añadimos esa variable».
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 12:41:41 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
esa caida es que se tiene menos demanda energetica en esos dias? y por que es importante saberlo?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**Sí: esos días se consume menos electricidad de lo normal.** Lo más probable es que sea porque cierran fábricas, oficinas, colegios y muchos comercios, aunque tus datos solo muestran la bajada, no la causa.

Por ejemplo, el **miércoles 12/10/2022**:

| | MW |
|---|---|
| Lo que tocaba un miércoles de esas fechas | ≈ 27.009 |
| Lo que se consumió | 23.542 |
| **Diferencia (residuo)** | **−3.467** |

Un miércoles festivo se comporta más como un domingo que como un miércoles.

## Por qué es importante

**1. Sin esa información, el modelo falla ese día.** Solo ve que es miércoles y predice una demanda de miércoles, unos 3.500 MW de más. Con `festivo = 1` puede aprender a bajar la predicción.

**2. También puede fallar los días siguientes.** Los modelos usan la demanda de días anteriores. El miércoles 19/10, el retardo 7 es el festivo, con un valor anormalmente bajo, y puede arrastrar la predicción hacia abajo.

**3. Tiene consecuencias reales.** El enunciado dice que la predicción sirve para programar centrales y comprar energía. Si prevés de más, programas y compras energía que no hace falta.

**4. Es información que sí tendrás al predecir.** Hoy ya sabes si alguno de los próximos 7 días es festivo. Con el precio o la generación no pasa: no conoces los valores de toda la semana siguiente.

## Cómo encaja en tu EDA
Cada análisis te ha dado una pista para el modelo:

| Lo que viste | Lo que usará el modelo |
|---|---|
| Ciclo semanal y ACF alta en 1 y 7 | Retardos 1 a 7 y día de la semana |
| Picos en invierno y verano | Mes |
| **Caídas en festivos** | **Variable `festivo`** |
| Varianza estable | Sin transformación de potencia |

**Para la entrevista:** «En los festivos la demanda baja unos 3.000 MW respecto a lo esperado. Si el modelo no sabe que es festivo, predice de más. Como el calendario se conoce de antemano, lo añadimos como variable sin fuga de información».
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 12:45:13 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
vale, ahora, con el dataset de generación no he hecho analisis exploratorio, solo con la demanda, debo hacer esto mismo que hice o con correlaciones entre demanda y la generacion de energia basta?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**Basta con revisar su calidad, que ya la hiciste, y las correlaciones con la demanda, pero también con retardo.** No repitas la descomposición, la ACF y el ADF con 16 series: el enunciado pide describir la **serie objetivo**, y la generación es solo una candidata a variable explicativa.

## La pregunta importante
No es «¿se parece la generación a la demanda?», sino **«¿me ayuda a predecirla con lo que sé hoy?»**. Para predecir el día t+7 no conoces la generación de ese día, solo la de hoy, 7 días antes. Por eso se miran tres correlaciones:

```python
# Sin gen_fuel_gas (casi vacía) y sin 2023 (test)
generacion = generacion_diaria.drop(columns="gen_fuel_gas", errors="ignore").loc[:"2022-12-31"]

correlaciones = pd.DataFrame({
    # Generación y demanda del mismo día: no disponible al predecir
    "mismo día": generacion.corrwith(y),
    # Generación de hace 7 días con la demanda de hoy: sí disponible
    "7 días antes": generacion.shift(7).corrwith(y),
    # Lo mismo con los cambios semanales, para quitar el ciclo que comparten
    "7 días antes, sin patrón semanal": generacion.diff(7).shift(7).corrwith(y.diff(7)),
}).sort_values("mismo día", ascending=False)

fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(correlaciones, annot=True, fmt=".2f", cmap="RdBu_r", vmin=-1, vmax=1, ax=ax)
ax.set_title("Correlación de la generación con la demanda (2021-2022)")
fig.tight_layout()
plt.show()
```

## Qué se ve

| Variable | Mismo día | 7 días antes | Sin patrón semanal |
|---|---|---|---|
| Generación total | **0,72** | 0,54 | −0,06 |
| Ciclo combinado | 0,36 | 0,22 | −0,14 |
| Hidráulica | 0,31 | 0,24 | −0,18 |
| Eólica | 0,03 | 0,03 | 0,07 |
| Solar térmica | −0,01 | 0,08 | 0,21 |
| Solar fotovoltaica | −0,10 | −0,05 | 0,10 |

- **La generación total se parece a la demanda el mismo día (0,72)**, como cabe esperar: la electricidad se genera según se consume. Pero ese dato no lo tienes al predecir.
- **Con 7 días de retardo baja a 0,54**, menos que la propia demanda de hace 7 días (**0,78**).
- **Sin el patrón semanal casi desaparece (−0,06):** lo que compartían era sobre todo el calendario, que el modelo ya conoce.
- **Por tecnología, las relaciones son débiles.** La mayor sin patrón semanal es la solar térmica, con 0,21.

Encaja con lo que ya vio el grupo en Ridge: añadir el precio y la generación total **no mejoró** el modelo (p = 0,22).

## Para el markdown

> La generación total está correlacionada con la demanda del mismo día (r = 0,72), pero ese valor no se conoce al predecir. Con 7 días de retardo la correlación baja a 0,54, menor que la de la propia demanda (0,78), y casi desaparece al quitar el patrón semanal (−0,06). Esperamos que aporte poco, aunque lo decidirán la selección de variables y el backtesting.

**No la descartes solo por esto:** la correlación mide relaciones lineales, y un modelo no lineal como el SVR podría aprovechar otras.

Para completar esta parte, haz lo mismo con `precio_spot`, pasado a diario con la media. `demanda_prevista` y `demanda_programada` déjalas fuera: son casi una copia de la demanda del mismo día.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 12:47:42 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_selection>The user selected the lines 1 to 7 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb:
fig, axs = plt.subplots(1, 2, figsize=(14, 5))
for ax, col in zip(axs, otras.columns):
    sns.scatterplot(x=otras[col], y=y, hue=y.index.year, palette="deep", s=12, ax=ax)
    ax.set_title(f"Demanda frente a {col}")
    ax.set_ylabel("Demanda (MW)")
fig.tight_layout()
plt.show()

This may or may not be related to the current task.</ide_selection>


<pasted_content id="a6e9">
fig, axs = plt.subplots(1, 2, figsize=(14, 5))
for ax, col in zip(axs, otras.columns):
    sns.scatterplot(x=otras[col], y=y, hue=y.index.year, palette="deep", s=12, ax=ax)
    ax.set_title(f"Demanda frente a {col}")
    ax.set_ylabel("Demanda (MW)")
fig.tight_layout()
plt.show()
</pasted_content id="a6e9">

swolo quiero un grafico de correlacion entre las fuentes de energia con la demanda, y tambien la demanda con el spot y los otros de su mismo dataframe
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Esta figura sustituye a las de dispersión: a la izquierda, las fuentes de energía; a la derecha, el resto de columnas de `horario`.

```python
# Columnas de horario pasadas a días con la media, como la demanda
otras_horario = horario[["demanda_prevista", "demanda_programada", "precio_spot", "pvpc"]].resample("D").mean()
otras_horario.index = otras_horario.index.tz_localize(None)

# Correlación de cada variable con la demanda del mismo día; y.index deja solo 2021 y 2022
corr_horario = otras_horario.loc[y.index].corrwith(y).sort_values()
corr_generacion = (generacion_diaria.drop(columns="gen_fuel_gas", errors="ignore")
                   .loc[y.index].corrwith(y).sort_values())

fig, axs = plt.subplots(1, 2, figsize=(17, 7))
for ax, corr, titulo in zip(axs, [corr_generacion, corr_horario],
                            ["Fuentes de generación", "Otras variables del fichero horario"]):
    colores = ["tab:red" if r < 0 else "tab:blue" for r in corr]      # rojo: correlación negativa
    barras = ax.barh(corr.index, corr, color=colores)
    ax.bar_label(barras, fmt="%.2f", padding=3)                       # valor junto a cada barra
    ax.axvline(0, color="black", linewidth=1)
    ax.set_xlim(-0.3, 1.15)
    ax.set_title(titulo)
    ax.set_xlabel("Correlación con demanda_real")

fig.suptitle("Correlación con la demanda del mismo día (2021-2022)")
fig.tight_layout()
plt.show()
```

Necesita `horario` con todas sus columnas. Si lo sobrescribiste con la celda de relleno, vuelve a cargarlo.

## Qué se ve
- **`demanda_prevista` y `demanda_programada` (1,00):** son casi una copia de la demanda del mismo día. Parecen las mejores variables, pero **usar sus valores de los días que predices sería fuga de información**, porque no los tienes para toda la semana siguiente.
- **Generación total (0,72):** es la más relacionada de las fuentes, porque se genera según se consume.
- **Ciclo combinado (0,36) e hidráulica (0,31):** relación moderada o débil.
- **Eólica (0,03) y solar (−0,01 y −0,10):** casi nula. Es lógico, porque dependen del tiempo y no de la demanda.
- **`precio_spot` (0,10):** relación lineal muy débil.
- **`pvpc` (0,35):** calculada solo con 579 días, porque no tiene datos hasta junio de 2021. No es del todo comparable con las demás.

## Para el markdown

> Las variables más correlacionadas con la demanda son la prevista y la programada (r ≈ 1,00) y la generación total (r = 0,72). Son correlaciones del mismo día, y esos valores no se conocen para los 7 días que se predicen, por lo que no pueden usarse directamente. El precio spot (0,10), la eólica (0,03) y la solar (entre −0,10 y −0,01) apenas tienen relación lineal con la demanda.

**Conserva también la tabla con 7 días de retardo** del mensaje anterior, aunque no la dibujes. Esta figura dice qué variables se parecen a la demanda; aquella, cuáles pueden servir para predecirla.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 12:48:35 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
arrojó error
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Ya veo tu notebook guardado. El error (`KeyError: None of [Index(['demanda_prevista', ...`) viene de celdas anteriores, y hay dos causas. He ejecutado tus celdas con estos cambios en una copia aparte y la gráfica funciona.

## 1. `horario` se queda con una sola columna
En «Rellenar los huecos», `horario = horario["demanda_real"].fillna(...)` borra el resto de columnas. Cambia esa celda por:

```python
# La misma regla para los tres años; horario no se modifica
demanda_rellena = horario["demanda_real"].fillna(horario["demanda_prevista"])
print(f"Horas sin dato tras usar la prevista: {demanda_rellena.isna().sum()}")      # 17

demanda_rellena = demanda_rellena.fillna(rellenos["semana anterior ajustada"])
print(f"Horas sin dato al final: {demanda_rellena.isna().sum()}")                   # 0
```

Y en «Agrupar valores», la primera línea por:

```python
demanda_diaria = demanda_rellena.resample("D").mean()
```

Esto responde a tu comentario «Preguntar si relleno o no»: **sí, rellena también 2023**. Ahora te quedan 34 horas vacías y, aunque ponga «Sin dato: 0», la media de esos dos días sale con solo 7 horas. El 18/04/2023 da 24.964 MW en vez de 26.301.

## 2. Las fechas de generación no coinciden con las de la demanda
Las cargas con `utc=True`, así que tienen zona horaria y las de `demanda_diaria` no. Al ser días, no la necesitan:

```python
generacion_diaria["fecha"] = pd.to_datetime(generacion_diaria["fecha"])      # sin utc=True
generacion_diaria = generacion_diaria.set_index("fecha").sort_index()
generacion_diaria.info()
```

## 3. La gráfica
En tu notebook nuevo no se crea `y`, así que uso `demanda_diaria`, que ya recortas a 2022 en el apartado 4.1:

```python
otras_horario = horario[["demanda_prevista", "demanda_programada", "precio_spot", "pvpc"]].resample("D").mean()
otras_horario.index = otras_horario.index.tz_localize(None)

# Correlación de cada variable con la demanda del mismo día
corr_horario = otras_horario.loc[demanda_diaria.index].corrwith(demanda_diaria).sort_values()
corr_generacion = (generacion_diaria.drop(columns="gen_fuel_gas", errors="ignore")
                   .loc[demanda_diaria.index].corrwith(demanda_diaria).sort_values())

fig, axs = plt.subplots(1, 2, figsize=(17, 7))
for ax, corr, titulo in zip(axs, [corr_generacion, corr_horario],
                            ["Fuentes de generación", "Otras variables del fichero horario"]):
    colores = ["tab:red" if r < 0 else "tab:blue" for r in corr]
    barras = ax.barh(corr.index, corr, color=colores)
    ax.bar_label(barras, fmt="%.2f", padding=3)
    ax.axvline(0, color="black", linewidth=1)
    ax.set_xlim(-0.3, 1.15)
    ax.set_title(titulo)
    ax.set_xlabel("Correlación con demanda_real")

fig.suptitle("Correlación con la demanda del mismo día (2021-2022)")
fig.tight_layout()
plt.show()
```

**Después de cambiarlo, pulsa Restart y ejecuta en orden desde el principio hasta esta gráfica.** Si solo ejecutas las celdas cambiadas, `horario` seguirá siendo la versión de una columna.

## Antes de entregar
- **Del apartado 7 en adelante siguen las celdas del EDA antiguo.** Usan variables que ya no existen (`y`, `stl`, `tabla`, `datos`) y fallarán con Run All. Sustitúyelas por las nuevas de festivos y correlaciones, o bórralas.
- **Quita `from utils import ...`** de los imports cuando ya no queden celdas antiguas, porque querías un EDA independiente.
- **Las cajas por mes y por año incluyen 2023.** Mueve el recorte `demanda_diaria.loc[:"2022-12-31"]` justo después de «Agrupar valores».
- **En 4.4 pones «se descarta tendencia».** Es más exacto decir «hay una ligera bajada del 2,6 %, sin una tendencia sostenida».
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 12:55:11 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>


<pasted_content id="a6e9">
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
Cell In[409], line 2
      1 # Aditivo: demanda = tendencia + estacionalidad + residuo
----> 2 demanda_dec = sm.tsa.seasonal_decompose(demanda_diaria, model='additive', period=7)
      3 
      4 fig = demanda_dec.plot()
      5 fig.set_size_inches((16, 12))

File ~/projects/machine_learning/practica2_demanda_electrica/.venv/lib/python3.12/site-packages/statsmodels/tsa/seasonal/_seasonal.py:184, in seasonal_decompose(x, model, filt, period, two_sided, extrapolate_trend)
    181 nobs = len(x)
    183 if not np.all(np.isfinite(x)):
--> 184     raise ValueError("This function does not handle missing values")
    185 model = string_like(model, "model", options=("additive", "multiplicative", "add", "mul"), lower=True)
    186 model = "additive" if model in ("additive", "add") else "multiplicative"

ValueError: This function does not handle missing values
</pasted_content id="a6e9">

?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Casi seguro que cambiaste la celda del relleno, pero **en «Agrupar valores» sigue poniendo `horario`** en vez de `demanda_rellena`. Lo he reproducido y da exactamente ese error. No lo puedo confirmar en tu notebook porque los últimos cambios no están guardados.

Ahora `horario` conserva sus 5 columnas, así que `horario.resample("D").mean()` las agrupa todas, incluida `pvpc`, que tiene **151 días vacíos**. Eso es lo que rechaza `seasonal_decompose`.

Deja la celda «Agrupar valores» así:

```python
# demanda_rellena, no horario: solo la demanda, ya sin huecos
demanda_diaria = demanda_rellena.resample("D").mean()

# Ya son días: se quita la zona horaria y se fija la frecuencia diaria
demanda_diaria.index = demanda_diaria.index.tz_localize(None)
demanda_diaria = demanda_diaria.asfreq("D")

print(type(demanda_diaria).__name__)                                                # Series
print(f"Días: {len(demanda_diaria)} | Sin dato: {demanda_diaria.isna().sum()}")     # 1095 | 0
```

Después ejecuta, en este orden:

1. La celda del relleno, que crea `demanda_rellena`.
2. Esta celda.
3. La del recorte: `demanda_diaria = demanda_diaria.loc[:"2022-12-31"]`.
4. La de la descomposición.

Si la primera línea imprime `DataFrame` en vez de `Series`, sigue entrando la tabla completa.

Cambia también `horario` por `demanda_rellena` en la celda de comprobación del cambio de hora:

```python
print(demanda_rellena.loc["2021-03-28"].head(4))
print(demanda_rellena.loc["2021-10-31"].head(5))
```

**No uses `demanda_diaria.dropna()` para quitar el error:** con la tabla completa borraría los 151 primeros días, de enero a mayo de 2021, solo porque falta `pvpc`.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 13:04:41 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
analizame el eda de nuevo, la parte 9. tiene que arrojarla bien en la correlacion
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
El apartado 9 falla porque usa **`datos` e `y`, dos variables del EDA antiguo que tu notebook nuevo ya no crea**. He revisado la versión guardada a las 11:53; lo que cambiaras después sin guardar no lo veo.

## Apartado 9 corregido
Borra las dos celdas de código del apartado, la de `otras = ...` y la de dispersión, y pon esta. Solo necesita `demanda_diaria`: el resto lo lee del CSV, así que funciona aunque `horario` se haya quedado con una columna. La he probado ejecutando tu notebook desde cero:

```python
# 1. Variables del fichero horario, pasadas a días con la media
precios_demanda = pd.read_csv("../data/ree_horario.csv")
precios_demanda["fecha_hora"] = pd.to_datetime(precios_demanda["fecha_hora"], utc=True).dt.tz_convert("Europe/Madrid")
precios_demanda = precios_demanda.set_index("fecha_hora").drop(columns="demanda_real").resample("D").mean()
precios_demanda.index = precios_demanda.index.tz_localize(None)

# 2. Fuentes de generación, que ya son diarias
fuentes = pd.read_csv("../data/ree_generacion_diaria.csv", parse_dates=["fecha"], index_col="fecha")
fuentes = fuentes.drop(columns="gen_fuel_gas")

# 3. Todo junto, solo 2021 y 2022
demanda = demanda_diaria.loc[:"2022-12-31"]
variables = precios_demanda.join(fuentes).loc[:"2022-12-31"]

# 4. Correlación con la demanda: el mismo día y con el valor de 7 días antes
correlaciones = pd.DataFrame({
    "mismo día": variables.corrwith(demanda),
    "7 días antes": variables.shift(7).corrwith(demanda),
}).sort_values("mismo día", ascending=False)

fig, ax = plt.subplots(figsize=(9, 10))
sns.heatmap(correlaciones, annot=True, fmt=".2f", cmap="RdBu_r", vmin=-1, vmax=1, ax=ax)
ax.set_title("Correlación con la demanda real (2021-2022)")
fig.tight_layout()
plt.show()
```

| Variable | Mismo día | 7 días antes |
|---|---|---|
| `demanda_prevista` y `demanda_programada` | 1,00 | 0,78 |
| `gen_generación_total` | 0,72 | 0,54 |
| `gen_ciclo_combinado` | 0,36 | 0,22 |
| `pvpc` (solo desde junio de 2021) | 0,35 | 0,20 |
| `precio_spot` | 0,10 | 0,02 |
| `gen_eólica` | 0,03 | 0,03 |
| `gen_solar_fotovoltaica` | −0,10 | −0,05 |

Cambia también el markdown del apartado, porque el actual habla de dividir entre 24 y ya no se hace:

> Comparamos la demanda con las fuentes de generación y con las demás variables del fichero horario. La columna «mismo día» muestra cuáles se parecen a la demanda, y «7 días antes», cuáles se conocerían al predecir. La generación total pasa de 0,72 a 0,54, y el precio spot apenas tiene relación (0,10 y 0,02).

## El resto del notebook
Al ejecutarlo desde cero, **todo funciona hasta el apartado 7**. Esto es lo que falta:

| Apartado | Problema | Qué hacer |
|---|---|---|
| Relleno | Quedan 34 horas vacías de 2023 y se sobrescribe `horario` | Usar `demanda_rellena`, como te pasé |
| 7 | Falla (`y`) y repite lo que ya hiciste en 4.4 | Borrarlo |
| 8 | Falla (`y`, `stl`, `tabla`) | Poner las celdas de festivos que te pasé, con `demanda_diaria` en lugar de `y` |
| 10 | Conclusiones del EDA antiguo, con cifras de STL y PACF que ya no calculas | Reescribirlas con tus resultados |

Los apartados 7 y 8 pueden parecer correctos porque conservan las salidas antiguas, pero fallan al reiniciar el kernel.

Guarda con **Ctrl+S** cuando lo cambies. ¿Te preparo las conclusiones del apartado 10 con los resultados de tu EDA nuevo?
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 13:06:09 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>


<pasted_content id="a6e9">
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In[521], line 17
     13 variables = precios_demanda.join(fuentes).loc[:"2022-12-31"]
     14 
     15 # 4. Correlación con la demanda: el mismo día y con el valor de 7 días antes
     16 correlaciones = pd.DataFrame({
---> 17     "mismo día": variables.corrwith(demanda),
     18     "7 días antes": variables.shift(7).corrwith(demanda),
     19 }).sort_values("mismo día", ascending=False)
     20 

File ~/projects/machine_learning/practica2_demanda_electrica/.venv/lib/python3.12/site-packages/pandas/core/frame.py:11322, in DataFrame.corrwith(self, other, axis, drop, method, numeric_only)
  11318         axis = self._get_axis_number(axis)
  11319         this = self._get_numeric_data() if numeric_only else self
  11320 
  11321         if isinstance(other, Series):
> 11322             return this.apply(lambda x: other.corr(x, method=method), axis=axis)
  11323 
  11324         if numeric_only:
  11325             other = other._get_numeric_data()

File ~/projects/machine_learning/practica2_demanda_electrica/.venv/lib/python3.12/site-packages/pandas/core/frame.py:10401, in DataFrame.apply(self, func, axis, raw, result_type, args, by_row, engine, engine_kwargs, **kwargs)
  10397             engine_kwargs=engine_kwargs,
  10398             args=args,
...
   4607 if not self._is_multi and not other._is_multi:
   4608     # We have specific handling for MultiIndex below
   4609     pself, pother = self._maybe_downcast_for_indexing(other)

TypeError: Cannot join tz-naive with tz-aware DatetimeIndex
Output is truncated. View as a scrollable element or open in a text editor. Adjust cell output settings..
</pasted_content id="a6e9">
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Tu `demanda_diaria` **todavía tiene zona horaria** (`Europe/Madrid`) y las demás variables no, así que pandas no puede emparejar las fechas. He reproducido el error y se arregla con una línea.

## Arreglo rápido
En la celda del apartado 9, cambia la línea de `demanda` por esta:

```python
# tz_localize(None) quita la zona horaria; si ya no la tiene, no cambia nada
demanda = demanda_diaria.tz_localize(None).loc[:"2022-12-31"]
```

La correlación de la generación total debe salir **0,72**.

## Arreglo de raíz
En «Agrupar valores» falta ejecutar, o se ha borrado, la línea que quita la zona. La celda completa es:

```python
demanda_diaria = demanda_rellena.resample("D").mean()

# Esta es la línea que falta
demanda_diaria.index = demanda_diaria.index.tz_localize(None)
demanda_diaria = demanda_diaria.asfreq("D")

print(demanda_diaria.index.tz)      # None
```

El orden importa: primero `resample`, que necesita la zona para cortar bien cada día, y después quitarla.

## Para no seguir encontrando errores así
Los últimos fallos vienen casi todos de ejecutar celdas sueltas: el kernel recuerda versiones antiguas de `horario` y `demanda_diaria`. Para salir del bucle:

1. Aplica el arreglo de raíz.
2. **Guarda con Ctrl+S.** En el disco sigue la versión de las 11:53, por eso no puedo ver tus celdas actuales.
3. Pulsa **Restart** y después **Run All**.
4. Si alguna celda falla, pásame el error: será un fallo real del código y no un resto del kernel.

Los apartados 7 y 8 antiguos fallarán en ese Run All y **detendrán la ejecución antes de llegar al 9**. Borra el 7 y sustituye el 8 antes de lanzarlo.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 13:07:28 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
quiero un scatterplot
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Ponlo justo después de la celda de correlaciones del apartado 9, porque usa `variables`, `demanda` y `correlaciones`. Dibuja un panel por variable, de mayor a menor correlación:

```python
# 20 variables: cuadrícula de 5 x 4
fig, axs = plt.subplots(5, 4, figsize=(20, 22), sharey=True)

for ax, columna in zip(axs.flatten(), correlaciones.index):
    # Unidad de cada variable; la generación pasa de MWh a GWh para que el eje se lea bien
    valores, unidad = variables[columna], "MW"
    if columna.startswith("gen_"):
        valores, unidad = valores / 1000, "GWh"
    elif columna in ["precio_spot", "pvpc"]:
        unidad = "€/MWh"

    # Cada punto es un día; el color indica el año y la leyenda sale solo en el primer panel
    sns.scatterplot(x=valores, y=demanda, hue=demanda.index.year, palette="deep",
                    s=15, alpha=0.6, ax=ax, legend=(ax is axs[0, 0]))
    ax.set_title(f"{columna} (r = {correlaciones.loc[columna, 'mismo día']:.2f})")
    ax.set_xlabel(unidad)
    ax.set_ylabel("Demanda real (MW)")

axs[0, 0].legend(title="Año")
fig.suptitle("Demanda real frente a cada variable, el mismo día (2021-2022)", y=1)
fig.tight_layout()
plt.show()
```

Si quieres solo algunas, cambia `correlaciones.index` por una lista y ajusta la cuadrícula:

```python
fig, axs = plt.subplots(2, 2, figsize=(14, 10), sharey=True)
for ax, columna in zip(axs.flatten(), ["gen_generación_total", "gen_ciclo_combinado", "precio_spot", "gen_eólica"]):
```

## Cómo leerlo
Cuanto más se parezcan los puntos a una línea, más fuerte es la relación. Una nube sin forma indica que casi no la hay.

- **`demanda_prevista` y `demanda_programada`:** una recta casi perfecta. Los pocos puntos que se salen son días con horas sin dato, en los que la media está sesgada.
- **`gen_generación_total`:** la relación creciente más clara de las fuentes. Los puntos de 2022 quedan a la derecha de los de 2021: con la misma demanda se generó más.
- **`gen_cogeneración`:** los dos años se comportan distinto. En 2022 bajó mucho, y por eso su correlación conjunta (0,29) resume mal la relación.
- **`gen_nuclear`:** los puntos forman columnas porque produce a niveles casi fijos, sea cual sea la demanda.
- **`precio_spot`, eólica y solar:** nubes sin una forma clara.

Para el markdown:

> Los gráficos de dispersión confirman las correlaciones: la generación total crece con la demanda, mientras que el precio spot, la eólica y la solar no muestran una relación clara. En algunas variables, como la cogeneración, la relación cambia de 2021 a 2022, por lo que podrían ser poco estables para predecir.

Recuerda que son valores **del mismo día**: sirven para describir la relación, no para decidir por sí solos qué variables entran en el modelo.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 13:08:46 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
sacame conclusiones
````

## 2026-12-08 13:09:34 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
dame en el apartado 4 de mi eda las concluisiones de mi analisis
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Escrito para: el profesorado que evaluará el notebook y tus compañeros de grupo.

Pégalo en una celda markdown al final del apartado 4, después de las transformaciones:

```markdown
## 4.5. Conclusiones del análisis de la serie

Análisis de la demanda diaria de 2021 y 2022 (730 días). 2023 se reserva como test.

- **Estacionalidad semanal fuerte.** La descomposición aditiva con periodo 7 da una fuerza estacional de 0,869. La ACF lo confirma, con picos cada 7 días: la demanda se parece más a la del mismo día de la semana anterior (0,76) que a la del día anterior (0,68).
- **Patrón dentro del año.** La ACF vuelve a subir en torno a los 182 días (0,51), lo que encaja con los dos máximos anuales de demanda, en invierno y en verano. Con solo dos años de datos, este patrón es menos seguro que el semanal.
- **Ligera tendencia a la baja.** La media de 365 días pasa de 29.437 MW a 28.671 MW (−2,6 %), con la caída concentrada al final de 2022. La fuerza de la tendencia (0,889) no indica un descenso fuerte: con periodo 7, esa componente incluye también las variaciones entre estaciones.
- **Serie estacionaria según el test ADF.** Se rechaza la hipótesis de no estacionariedad (estadístico = −3,488; p = 0,008), por lo que no es imprescindible diferenciar.
- **Sin transformación de potencia.** La variabilidad no depende de forma significativa del nivel de la demanda (r = 0,22; p = 0,297). El logaritmo (r = −0,45) y Box-Cox (r = 0,56) empeoran la relación, y la raíz cuadrada (r = −0,14) no aporta una mejora clara.

**Decisiones para el modelado:** usar la serie original, sin transformar ni diferenciar de partida, e incluir como candidatos los retardos de 1 a 7 días, el día de la semana y el mes. La elección final se hará con el backtesting de 2022.
```

## Corrige dos frases para que no se contradigan
- **En 4.1**, «La información representa tendencia y estacionalidad» → «La estacionalidad semanal es fuerte. La componente de tendencia recoge sobre todo las variaciones entre estaciones».
- **En 4.4**, «se descarta tendencia» → «hay una ligera bajada, pero no una tendencia pronunciada».

Tal como están, en 4.1 dices que hay tendencia y en 4.4 que no, y es fácil que te lo pregunten.

Los festivos y las correlaciones no aparecen aquí porque van en los apartados 8 y 9. Las cifras son las que calculé con la serie rellenada de 2021 y 2022: comprueba que coinciden con las de tu notebook después de un **Restart** y **Run All**.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 13:11:45 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
por que backtesting de 2022 y no 2021 tambien¿
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Porque **2021 también se usa, pero para entrenar**. Para predecir el 1 de enero de 2022, el modelo necesita haber aprendido antes de algún sitio, y ese sitio es 2021.

## Cómo funciona
El backtesting simula que pasa el tiempo. Cada semana entrena con todo lo anterior y predice los 7 días siguientes:

| Vuelta | Entrena con | Predice |
|---|---|---|
| 1 | Todo 2021 | 1 al 7 de enero de 2022 |
| 2 | 2021 + 1 al 7 de enero de 2022 | 8 al 14 de enero de 2022 |
| 3 | 2021 + 1 al 14 de enero de 2022 | 15 al 21 de enero de 2022 |
| … | … | … |
| Última | 2021 + casi todo 2022 | Últimos días de 2022 |

El error de validación es el de las predicciones de 2022, y los datos de 2022 también se van sumando al entrenamiento. Es la configuración común del grupo en [constantes.py](practica2_demanda_electrica/src/utils/constantes.py): `inicio_validacion = "2022-01-01"`, reentrenando en cada vuelta y con ventana expansiva.

## ¿Por qué no validar también en 2021?
- **No hay datos anteriores:** para predecir enero de 2021 haría falta 2020, y el dataset empieza el 01/01/2021.
- **Entrenar con 2022 para predecir 2021 sería usar el futuro**, es decir, fuga de información.
- **Empezar a mitad de 2021 sería posible, pero peor:** si entrenas de enero a junio, el modelo predice otoño sin haber visto ninguno. Con 2021 completo ha visto todos los meses al menos una vez.
- **Validar un año entero es más justo:** 2022 incluye todas las estaciones y los festivos, así que el modelo no se elige solo por cómo predice en una época.

## El papel de cada año

| Año | Para qué sirve |
|---|---|
| 2021 | Primer entrenamiento |
| 2022 | Validación: comparar modelos, retardos e hiperparámetros |
| 2023 | Test: se usa una sola vez, al final |

**Una limitación:** las decisiones dependen de un solo año de validación, y 2022 tuvo una caída de demanda al final. Con tres años de datos, es el reparto más razonable.

**Para la entrevista:** «2021 es el entrenamiento inicial, porque para predecir hace falta un pasado y queríamos que el modelo viera un año completo. Validamos en 2022 semana a semana, siempre entrenando solo con datos anteriores, y reservamos 2023 para el test final».
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 13:14:32 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
consulta, el modelo se va a predecir solo a traves de su demanda, o tomaremos tambien la generacion total?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**La base es la propia demanda más el calendario. La generación total es una candidata que puedes probar, pero no esperaría que mejore mucho.**

## Qué ha decidido el grupo
Según [evolucion_planteamiento.md](practica2_demanda_electrica/docs/evolucion_planteamiento.md):

| Variable | ¿Entra? |
|---|---|
| Retardos de la demanda | Sí: en Ridge, los 7 días anteriores |
| Día de la semana, mes y festivo | Sí: se conocen de antemano |
| `precio_spot` y generación | Candidatas: cada uno las evalúa en su modelo |
| `demanda_prevista` y `demanda_programada` | No: con retardo no añaden nada a la demanda real |
| `pvpc` | No: no hay datos hasta junio de 2021 |

En Ridge ya se probó a añadir el precio y la generación total, y **no mejoró** al modelo equivalente con calendario (p = 0,22). Por eso el Ridge elegido usa solo demanda y calendario.

## Por qué se espera que aporte poco
- **El valor del mismo día (r = 0,72) no lo tienes**: para predecir el jueves que viene no conoces la generación de ese jueves.
- **Con 7 días de retardo baja a 0,54**, menos que la propia demanda de hace 7 días (0,78).
- **Lo que comparten es sobre todo el patrón semanal**, que el modelo ya conoce por los retardos y el calendario.

## Qué haría en tu modelo
Compara dos versiones con el mismo backtesting de 2022:

1. **Base:** retardos de la demanda + día de la semana, mes y festivo.
2. **Ampliada:** lo mismo + generación total de 7 días antes.

```python
# Desplazada 7 días: para cualquier día del horizonte, ese valor ya se conoce
exog["generacion_7"] = generacion_diaria["gen_generación_total"].shift(7)
```

Si la ampliada no mejora de forma clara, quédate con la base, que es más simple. Merece la pena probarlo aunque en Ridge no funcionara, porque un SVR puede captar relaciones no lineales.

**No la uses sin el `shift(7)`**: skforecast tomaría la generación del día que predices, y sería fuga de información. El error saldría muy bueno, pero falso. Tampoco metas a la vez el total y todas las tecnologías, porque el total ya las resume.

**Para la entrevista:** «Partimos de la demanda pasada y el calendario, que se conocen siempre. La generación solo puede entrar con retardo, y la dejamos dentro únicamente si mejora el error de validación».
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 13:24:28 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
quiero ahora hacer el svr, donde esta el script para anclarme y hacer mi modelo?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**Tu ancla es [ridge.ipynb](practica2_demanda_electrica/src/ridge.ipynb)**, el notebook de Pablo. Crea el tuyo en `practica2_demanda_electrica/src/svr.ipynb` con la misma estructura. No existe ningún script de SVR todavía: tu rama `p2/enzo/svr` está creada, pero sin trabajo tuyo.

| Archivo | Para qué lo usas |
|---|---|
| [ridge.ipynb](practica2_demanda_electrica/src/ridge.ipynb) | Plantilla: pasos y orden |
| [series.py](practica2_demanda_electrica/src/utils/series.py) | `tabla_diaria()` y `calendario()` |
| [evaluacion.py](practica2_demanda_electrica/src/utils/evaluacion.py) | Backtesting, métricas, sobreajuste y guardar resultados |
| [constantes.py](practica2_demanda_electrica/src/utils/constantes.py) | Fechas, horizonte y semilla |

Aquí **sí debes usar `utils`**, aunque el EDA sea independiente: todos los modelos tienen que evaluarse igual para poder compararlos.

## 1. Prepara la rama
Guarda `eda.ipynb` y haz commit de tus cambios en `p2/enzo/eda` antes de cambiar de rama. Después:

```bash
git fetch origin
git switch p2/enzo/svr
git merge --ff-only origin/main      # trae Ridge, LightGBM y los últimos cambios de evaluacion.py
```

Tu rama va 9 commits por detrás de `main`, así que sin el `merge` no tendrías ni el notebook de Ridge. El EDA no aparecerá en ella hasta que se fusione en `main`: no se ha perdido. No uses `git add .`, para no subir la carpeta `clases`.

## 2. Primeras celdas
Las he ejecutado con tus datos y funcionan:

```python
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.svm import SVR
from sklearn.preprocessing import StandardScaler
from skforecast.recursive import ForecasterRecursive

from utils import constantes as cte, evaluacion, series as ser
```

```python
# Datos comunes: 2021 y 2022. El test (2023) no se usa en este notebook
diario = ser.tabla_diaria()
train, _ = evaluacion.particion(diario)
y_train = train[cte.objetivo]

# Día de la semana y mes en columnas 0/1, y festivo
cal_train = ser.calendario(train.index, one_hot=True)
```

```python
def svr_recursivo(lags=7, C=1.0, epsilon=0.1, gamma="scale"):
    """SVR con kernel RBF. El escalado va dentro del forecaster: se aprende solo con el train de cada fold."""
    return ForecasterRecursive(estimator=SVR(kernel="rbf", C=C, epsilon=epsilon, gamma=gamma), lags=lags,
                               transformer_y=StandardScaler(), transformer_exog=StandardScaler())

# Modelos de referencia y SVR solo con retardos
candidatos = evaluacion.baselines() | {"SVR (solo lags)": svr_recursivo()}
tabla_lags, pred_lags = evaluacion.evaluar_validacion(candidatos, train)

# SVR con retardos y calendario
tabla_cal, pred_cal = evaluacion.evaluar_validacion({"SVR + calendario": svr_recursivo()}, train, exog=cal_train)

pd.concat([tabla_lags, tabla_cal]).round(2).sort_values("MAE")
```

| Modelo (validación en 2022) | MAE (MW) | MASE |
|---|---|---|
| Ridge ya ajustado, de Pablo | 858 | 0,68 |
| **SVR + calendario, sin ajustar** | **945** | 0,75 |
| SVR solo con retardos | 1.269 | 1,01 |
| Naïve estacional | 1.334 | 1,06 |

Es un buen punto de partida: sin ajustar nada ya mejora un 29 % al naïve estacional. **El escalado es imprescindible** en el SVR, porque trabaja con distancias entre días.

## 3. Lo que viene después
1. Comparar la estrategia recursiva con la directa y probar a añadir la generación.
2. Ajustar `C`, `epsilon`, `gamma` y los retardos con `grid_search_forecaster`.
3. Medir el sobreajuste y el error de t+1 a t+7.
4. Guardar con `evaluacion.guardar_resultados("svr", ...)`.

La entrega es el **13 de diciembre**, así que empezaría hoy con el SVR y dejaría los retoques del EDA para ratos sueltos.

Cuando te salga esta tabla, seguimos con los hiperparámetros. ¿Quieres que te explique antes cómo funciona el SVR y qué hace cada uno?
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 13:45:17 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
que arroja el calidad_datos sobre las variables de ree_generacion_diaria? que habia que corregir?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**Casi nada: lo único que se corrige es quitar `gen_fuel_gas`.** El resto del fichero está completo, y lo que parece raro se deja porque se considera real.

Esto es lo que concluye el apartado 3 de [calidad_datos.ipynb](practica2_demanda_electrica/src/calidad_datos.ipynb):

| Qué se encontró | Detalle | Qué se hizo |
|---|---|---|
| Días que faltan | Ninguno: están los 1.095 | Nada |
| **`gen_fuel_gas` vacía** | 1.085 días sin dato y los otros 10 valen ±0,001 MWh | **Se elimina** |
| Valores negativos | `gen_carbón`: 5 días, de unos −500 MWh. `gen_hidroeólica`: 31 días, de pocos MWh | Se dejan |
| Columna redundante | `gen_generación_total` es la suma de las tecnologías | Se deja, pero no se usan las dos cosas a la vez |
| Generación distinta de la demanda | El cociente va de 0,87 a 1,31 | Se deja |
| Cambios de nivel entre años | En 2022 sube el ciclo combinado (de 122 a 187 GWh al día) y baja la hidráulica (de 81 a 49) | Se dejan |

## Por qué no se corrigen
- **Los negativos:** se interpretan como generación **neta**. Una central parada sigue consumiendo electricidad, así que su saldo puede ser negativo. Ponerlos a 0 sería cambiar un dato válido.
- **Generación y demanda no coinciden** porque también se exporta e importa electricidad, se bombea agua y hay pérdidas en la red.
- **Los cambios de nivel** se atribuyen a cambios del sistema, como un año seco, y no a errores de medida.

## Qué implica para ti
**En el EDA** ya tienes lo importante: quitas `gen_fuel_gas` y compruebas el índice. Solo añadiría una línea sobre los negativos:

```python
# Días con generación negativa en cada tecnología
negativos = (generacion_diaria < 0).sum()
negativos[negativos > 0]      # gen_carbón 5, gen_hidroeólica 31
```

> `gen_carbón` (5 días) y `gen_hidroeólica` (31 días) tienen valores negativos. Los conservamos, porque son compatibles con una generación neta: la central puede consumir más de lo que produce.

Si ejecutas esa celda antes de eliminar `gen_fuel_gas`, también aparecerá esa columna, por sus valores de −0,001.

**En el SVR** no tienes que corregir nada: `ser.tabla_diaria()` ya devuelve la generación sin `gen_fuel_gas`. Si pruebas la generación, elige **el total o las tecnologías, no las dos**, y siempre con `shift(7)` si entra como exógena.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 13:48:02 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
vale, al final de mi eda genera el ree_generacion_diaria.csv y el ree_horario.csv preprocesado en data/ree_generacion_diaria_preprocesado.csv y ree_horario_preprocesado.csv
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Ya tienes los dos ficheros en `data/`, y los originales no han cambiado. **No he añadido la celda al notebook**: el archivo en disco es de las 11:53 y podría pisar lo que tengas sin guardar en VS Code. Pégala tú al final del EDA.

**Markdown:**

```markdown
## 11. Datos preprocesados

Guardamos los dos conjuntos con las correcciones decididas en este análisis. Incluyen los tres años: a 2023 se le
aplican las mismas reglas, pero no se ha usado para elegir el modelo.
```

**Código:**

```python
# --- Horario: se relee el original para conservar todas sus columnas y los tres años ---
horario_pre = pd.read_csv("../data/ree_horario.csv")
horario_pre["fecha_hora"] = (pd.to_datetime(horario_pre["fecha_hora"], utc=True)
                               .dt.tz_convert("Europe/Madrid"))
horario_pre = horario_pre.set_index("fecha_hora").sort_index()

# Huecos de demanda_real: primero la prevista de REE y, el 22/05/2021, la semana anterior ajustada
horario_pre["demanda_real"] = (horario_pre["demanda_real"]
                               .fillna(horario_pre["demanda_prevista"])
                               .fillna(rellenos["semana anterior ajustada"]))

# --- Generación: fecha sin zona horaria (ya son días) y sin gen_fuel_gas, casi toda vacía ---
generacion_pre = pd.read_csv("../data/ree_generacion_diaria.csv")
generacion_pre["fecha"] = pd.to_datetime(generacion_pre["fecha"])
generacion_pre = generacion_pre.set_index("fecha").sort_index().drop(columns="gen_fuel_gas")

# Comprobaciones: si algo falla, la celda se para antes de guardar
assert len(horario_pre) == 26280 and horario_pre["demanda_real"].notna().all()
assert len(generacion_pre) == 1095 and generacion_pre.notna().all().all()

# --- Guardar con otro nombre: los CSV originales no se tocan ---
horario_pre.to_csv("../data/ree_horario_preprocesado.csv")
generacion_pre.to_csv("../data/ree_generacion_diaria_preprocesado.csv")

print("Horario:", horario_pre.shape, "| Generación:", generacion_pre.shape)
print(horario_pre.isna().sum())
```

Solo necesita que hayas ejecutado antes la celda que crea `rellenos`. Relee los originales, así que funciona aunque `horario` esté sobrescrito o `demanda_diaria` recortada a 2022.

| Fichero | Tamaño | Qué cambia |
|---|---|---|
| `ree_horario_preprocesado.csv` | 26.280 horas × 5 columnas | `demanda_real` pasa de 102 nulos a 0 |
| `ree_generacion_diaria_preprocesado.csv` | 1.095 días × 16 columnas | Sin `gen_fuel_gas` y sin nulos |

En el horario siguen vacías 108 horas de `demanda_prevista`, 108 de `demanda_programada` y 3.623 de `pvpc`, porque decidimos no rellenarlas. Comprobé que, al pasar el horario a días, la demanda coincide con la de `series.tabla_diaria()`; la generación también.

**Para releer el horario**, convierte otra vez la fecha, porque el CSV la guarda como texto:

```python
horario = pd.read_csv("../data/ree_horario_preprocesado.csv")
horario["fecha_hora"] = pd.to_datetime(horario["fecha_hora"], utc=True).dt.tz_convert("Europe/Madrid")
horario = horario.set_index("fecha_hora")
```

**Antes de subirlos, ten en cuenta:**
- **Acuerdo del grupo:** [evolucion_planteamiento.md](practica2_demanda_electrica/docs/evolucion_planteamiento.md) (sección 5) dice que no se guardan ficheros intermedios y que todos los modelos parten de `series.tabla_diaria()`. Te recomiendo usar esa función en el SVR y dejar estos CSV como resultado del EDA. Si queréis usarlos en los modelos, habladlo y actualizad el documento.
- **Git:** no están ignorados, así que un `git add .` los incluiría en el repositorio público. Coméntalo con el grupo antes de hacer el commit.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 13:52:37 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
generacion_diaria.drop(columns=["gen_fuel_gas"], inplace=True)
este es el que debes expoertar de generacion_diaria 

demanda_diaria y este a ree_horario_preprocesado.csv
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Los dos CSV de `data/` ya salen de `demanda_diaria` y `generacion_diaria`, y sustituyen a los que generé antes. El notebook sigue sin tocar, así que te faltan dos cambios.

**1. Guarda una copia de los tres años antes de recortar.** Si exportas `demanda_diaria` al final tal cual, el CSV se queda sin 2023, que es el test. Cambia la celda del recorte por esta:

```python
# Copia con los tres años, para exportarla al final
demanda_completa = demanda_diaria.copy()

# Solo 2021 y 2022: de aquí salen decisiones de modelado
demanda_diaria = demanda_diaria.loc[:"2022-12-31"]
```

Reinicia el kernel y ejecuta desde el principio: si `demanda_diaria` ya estaba recortada, la copia también lo estará.

**2. Pega esta celda al final del EDA:**

```python
# Demanda diaria (MW medios) de los tres años, con los huecos rellenos
demanda_completa.rename_axis("fecha").to_csv("../data/ree_horario_preprocesado.csv")

# Generación diaria (MWh) sin gen_fuel_gas; tz_localize(None) deja la fecha sin zona horaria
generacion_diaria.tz_localize(None).to_csv("../data/ree_generacion_diaria_preprocesado.csv")

print("Demanda:", demanda_completa.shape, "| Generación:", generacion_diaria.shape)
```

Debe salir `Demanda: (1095,) | Generación: (1095, 16)`.

**Revisa también la celda del relleno.** En la versión guardada solo usa la prevista de 2021 y 2022, y quedan 34 horas vacías en 2023. No verás nulos en el resultado, porque la media diaria se calcula con las 7 horas que sí hay, pero dos días del test salen mal:

| Día | Con la celda guardada | Correcto |
|---|---|---|
| 18/04/2023 | 24.964 MW | 26.301 MW |
| 05/11/2023 | 23.746 MW | 23.375 MW |

Si no la has cambiado ya, debe quedar así:

```python
# Primero la prevista de REE; después, el 22/05/2021 con el método de menor MAE
demanda_rellena = horario["demanda_real"].fillna(horario["demanda_prevista"])
demanda_rellena = demanda_rellena.fillna(rellenos["semana anterior ajustada"])
print(f"Horas sin dato al final: {demanda_rellena.isna().sum()}")   # 0
```

Y en la celda siguiente, `demanda_diaria = demanda_rellena.resample("D").mean()`. Los CSV que he generado ya llevan esta corrección y coinciden con `series.tabla_diaria()`.

**Para leerlos**, ahora basta con esto, porque los dos son diarios:

```python
demanda = pd.read_csv("../data/ree_horario_preprocesado.csv", index_col="fecha", parse_dates=True).asfreq("D")
generacion = pd.read_csv("../data/ree_generacion_diaria_preprocesado.csv", index_col="fecha", parse_dates=True).asfreq("D")
```

`ree_horario_preprocesado.csv` ya no es horario: tiene una fila por día y solo la columna `demanda_real`, sin precios ni prevista. Acláralo en el markdown, porque el nombre puede confundir.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 13:54:21 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** f045b4cf

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
pero no me hagas ningun procesamiento extra, solo exporta lo que te dije en 2 lineas y ya
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
```python
demanda_diaria.to_csv("../data/ree_horario_preprocesado.csv")
generacion_diaria.to_csv("../data/ree_generacion_diaria_preprocesado.csv")
```

Pégalas al final del EDA; al ejecutarlas, sobrescriben los dos CSV que generé antes. Se exporta lo que haya en cada variable en ese momento: si `demanda_diaria` ya está recortada, el CSV llegará solo hasta 2022. Si quieres incluir 2023, pon la primera línea justo antes del recorte.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 13:59:24 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 058c123f

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>


<pasted_content id="4c68">
EDA con análisis de la demanda y producción en 3 puntos de la memoria:
1. Análisis exploratorio. Descripción de la serie objetivo. 
2. Preprocesamiento. Revisión de la calidad de los datos y preprocesamiento para el modelado.
4. Selección de variables que entran en el modelo.
</pasted_content id="4c68">

 describeme para mi git todo lo que se ha hecho, no solo esto
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Escrito para: tu grupo y el profesorado, como descripción del PR de `p2/enzo/eda` a `main`. Cubre los 3 commits de la rama.

**Título:** `EDA de la demanda y la generación, y datos preprocesados`

```markdown
EDA de la demanda y la generación (`src/eda.ipynb`), que cubre tres puntos de la memoria:

**1. Análisis exploratorio**
- Descripción de la demanda por mes y año, descomposición, ADF, ACF y tendencia.
- Ciclo semanal claro (periodo 7) y estacionalidad anual, con picos en invierno y verano.
- El ADF rechaza la no estacionariedad (p = 0,008). La media baja un 2,6 % de 2021 a 2022.
- Los festivos nacionales bajan la demanda unos 4.600 MW respecto a lo esperado.

**2. Preprocesamiento**
- Fechas en hora peninsular, para que los días de cambio de hora (23 o 25 horas) se agrupen bien.
- Faltan 102 horas de `demanda_real` en 6 días. En 2021-2022 se rellenan con `demanda_prevista`.
- El 22/05/2021 tampoco tiene prevista. Se comparan 10 métodos ocultando esas horas en 100 sábados y se elige la semana anterior ajustada (MAE de 498 MW).
- Las 34 horas que faltan en 2023 (test) no se rellenan.
- La demanda se agrupa como media diaria (MW).
- Se elimina `gen_fuel_gas`, casi siempre a 0.
- No se transforma la serie: la dispersión apenas depende del nivel (r = 0,22).

**4. Selección de variables**
- Propuesta: retardos de 1 a 7 días y calendario (día de la semana, mes y festivo).
- El precio spot casi no se relaciona con la demanda (r = 0,10).
- La generación total sí (r = 0,72), pero baja a 0,54 con 7 días de retardo y a -0,06 sobre `diff(7)`. Se espera que aporte poco.

**Otros cambios**
- Datos diarios de 2021 a 2023: `ree_horario_preprocesado.csv` (diario, pese al nombre) y `ree_generacion_diaria_preprocesado.csv`.
- Figuras del EDA en `docs/figuras/`.
- Registro de IA de Enzo actualizado.
- La carpeta `clases` se ignora en git.

**Pendiente**
- Volver a exportar `ree_horario_preprocesado.csv`: aún no incluye el relleno de los huecos.
- Definir en el notebook las variables que faltan en las secciones 7 a 9, para que se ejecute de principio a fin.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
```

Conviene arreglar esto antes de fusionar. Si lo haces, quita el apartado «Pendiente»:

1. **El CSV de demanda subido no tiene el relleno.** El 22/05/2021 vale 25.546 MW, que es la media de las 7 horas con dato. Además, el notebook no tiene ninguna línea `to_csv`: faltan las dos de exportación que te pasé antes. La de demanda debe ir antes del recorte a 2022 si quieres incluir 2023.
2. **El notebook falla con «Restart & Run All».** Las secciones 7 a 9 usan `y`, `stl`, `tabla`, `datos`, `dias_semana` y `guardar`, que ya no se definen. Sus resultados son de la versión anterior, y las figuras de `docs/figuras/` también.
3. **Las conclusiones dicen que 2023 «no se ha mirado», pero no es exacto.** Los boxplots por mes y año y los gráficos de datos faltantes incluyen 2023. Recórtalos a 2021-2022 o cambia la frase.

No he hecho commit ni he creado el PR. ¿Quieres que corrija estos tres puntos?
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 14:02:53 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 058c123f

**Prompt literal**

````text
como sabes que ree_horario_preprocesado aun no tiene los huecos llenos?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Porque sus valores coinciden con la media diaria **sin rellenar**. He recalculado esa media desde `ree_horario.csv` y es igual al CSV en los 1.095 días. Estos son los 6 días con huecos, cada uno con 17 horas sin dato:

| Día | CSV actual (MW) | Media sin rellenar (MW) | Media con relleno (MW) |
|---|---|---|---|
| 22/05/2021 | 25.546 | 25.546 | 26.094 (semana anterior ajustada) |
| 07/11/2021 | 25.718 | 25.718 | 25.832 |
| 27/07/2022 | 31.164 | 31.164 | 33.496 |
| 13/12/2022 | 27.384 | 27.384 | 30.782 |
| 18/04/2023 | 24.964 | 24.964 | 26.301 (no lo rellenas) |
| 05/11/2023 | 23.746 | 23.746 | 23.375 (no lo rellenas) |

**Por qué confunde:** el CSV no tiene nulos en `demanda_real`, así que parece relleno. En realidad, `resample("D").mean()` ignora los nulos y calcula la media con las 7 horas que quedan, casi todas de noche. Por eso la demanda sale demasiado baja en algunos días: el 13/12/2022 le faltan unos 3.400 MW.

**Otra pista:** el CSV tiene 5 columnas (`demanda_prevista`, `precio_spot`, `pvpc`, etc.). En tu notebook, `demanda_diaria` solo contiene `demanda_real`, porque al rellenar te quedas con esa columna. Por tanto, el CSV no salió de la `demanda_diaria` que calcula el notebook guardado.

**Cómo arreglarlo:** ejecuta el notebook desde el principio y añade esta línea justo después de la celda que crea `demanda_diaria` (3.1.3), antes del recorte a 2022:

```python
demanda_diaria.to_csv("../data/ree_horario_preprocesado.csv")
```

Para comprobarlo, el 22/05/2021 debe pasar de 25.546 a unos 26.094 MW. El CSV nuevo tendrá solo `demanda_real`; si algún modelo necesita `precio_spot`, hay que exportarlo también.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 14:04:09 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 058c123f

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
y ahora?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**Todavía no está bien.** El CSV de las 14:04 ya tiene solo `demanda_real`, pero sigue sin el relleno y ahora le falta 2023 (730 días en vez de 1.095).

El código guardado del notebook sí rellena. Lo he ejecutado aparte desde cero y solo difiere del CSV en los 4 días que se rellenan:

| Día | CSV actual (MW) | Lo que da el notebook (MW) |
|---|---|---|
| 22/05/2021 | 25.546 | 26.094 |
| 07/11/2021 | 25.718 | 25.832 |
| 27/07/2022 | 31.164 | 33.496 |
| 13/12/2022 | 27.384 | 30.782 |

Lo más probable es que exportaras con una `demanda_diaria` antigua en memoria, de antes de rellenar y ya recortada a 2022. Las celdas se han ejecutado sueltas o en otro orden.

**Cómo arreglarlo:**

1. Pon esta línea al final de la celda de 3.1.3 que crea `demanda_diaria`, justo después del `print`, y quita la exportación del final si la tienes:

   ```python
   demanda_diaria.to_csv("../data/ree_horario_preprocesado.csv")
   ```

2. Pulsa **Restart** para vaciar la memoria.
3. Ve a esa celda, ejecuta todas las anteriores (**Execute Above Cells**) y luego la propia celda. No uses «Run All» todavía: fallará en la sección 7, porque `y` no está definida.
4. Guarda el notebook con Ctrl+S. El archivo en disco es de las 11:53 y no incluye ninguna exportación.

Debe imprimir `Horas sin dato al final: 34` y `Días: 1095 | Sin dato: 0`. En el CSV, el 22/05/2021 tiene que valer unos 26.094 MW.

El CSV de generación está bien: 1.095 días, sin nulos y sin `gen_fuel_gas`. No subas el de demanda hasta repetir la exportación. Cuando lo hagas, avísame y lo compruebo.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 14:06:10 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 058c123f

**Prompt literal**

````text
ahora?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**Todavía no.** El CSV sigue siendo el de las 14:04, sin relleno y sin 2023. Antes te dije que lo más probable era una variable antigua en memoria, y me equivoqué: ahora que has guardado el notebook, se ve que el error está en la celda «Rellenar los huecos».

**Qué falla**

```python
demanda_diaria = horario["demanda_real"].fillna(...)   # rellena bien...
demanda_diaria = horario.fillna(rellenos[...])         # ...pero aquí vuelves a partir de horario y se pierde
```

Además, la segunda línea no rellena nada. `horario` es una tabla, y al pasarle una serie a `fillna`, pandas busca **nombres de columna**, no fechas. Tu propia salida lo muestra: `demanda_real 102` al final, los mismos huecos que al principio.

**1. Sustituye esa celda por esta:**

```python
# Solo 2021 y 2022: 2023 es el test y no se rellena
horario_train = horario[horario.index < "2023-01-01"]

# Copia, para no modificar los datos originales
demanda_diaria = horario.copy()

# Primero, la prevista de REE: cubre 3 de los 4 días
demanda_diaria["demanda_real"] = demanda_diaria["demanda_real"].fillna(horario_train["demanda_prevista"])
print(f"Horas sin dato tras usar la prevista: {demanda_diaria['demanda_real'].isna().sum()}")    # 51

# Después, el 22/05/2021 con el método de menor MAE
demanda_diaria["demanda_real"] = demanda_diaria["demanda_real"].fillna(rellenos["semana anterior ajustada"])
print(f"Horas sin dato al final: {demanda_diaria['demanda_real'].isna().sum()}")    # 34, de 2 días de 2023
```

**2. En la última celda, borra la línea `demanda_diaria_real.to_csv(...)`** y deja la de generación. Esa línea sobrescribe el CSV con la serie recortada a 2022. La exportación que añadiste en 3.1.3 ya es correcta y guarda las 5 columnas de 2021 a 2023.

**3. Pulsa Restart, luego Run All y guarda.** Ahora sí puedes usar Run All, porque ya no están las secciones que fallaban.

Con la celda corregida, he ejecutado aparte todas las celdas de análisis y no hay errores. El 22/05/2021 sale en 26.094 MW y el ADF vuelve a p = 0,008, como dicen tus conclusiones (ahora el notebook muestra 0,022 por los huecos). También se mantienen los 18 días raros, 14 de ellos festivos.

**La descripción del PR también hay que cambiarla**, porque has quitado el análisis del precio spot y de las correlaciones con la generación. Tus conclusiones aún dicen que la demanda y la generación total están correlacionadas, pero ya no hay ninguna celda que lo calcule. Recupera ese cálculo o quita la frase.

Avísame cuando lo ejecutes: compruebo el CSV y te paso la descripción actualizada.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 14:13:40 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 058c123f

**Prompt literal**

````text
<ide_selection>The user selected the lines 1 to 11 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb:
# Solo 2021 y 2022: 2023 es el test y no se usa en el análisis
#horario_train = horario[horario.index < "2023-01-01"] #Preguntar si relleno o no el train
horario_train = horario[horario.index]

# Primero, la prevista de REE: cubre 3 de los 4 días (no cuenta el 22/05/2021, que es el hueco real)
demanda_diaria = horario["demanda_real"].fillna(horario_train["demanda_prevista"])
print(f"Horas sin dato tras usar la prevista: {demanda_diaria.isna().sum()}")

# Después, el 22/05/2021 con el método de menor MAE
demanda_diaria = horario.fillna(rellenos["semana anterior ajustada"])
print(f"Horas sin dato al final: {demanda_diaria.isna().sum()}") #34 horas de 2 dias del año 2023

This may or may not be related to the current task.</ide_selection>


<pasted_content id="4c68">
# Solo 2021 y 2022: 2023 es el test y no se usa en el análisis
#horario_train = horario[horario.index < "2023-01-01"] #Preguntar si relleno o no el train
horario_train = horario[horario.index]

# Primero, la prevista de REE: cubre 3 de los 4 días (no cuenta el 22/05/2021, que es el hueco real)
demanda_diaria = horario["demanda_real"].fillna(horario_train["demanda_prevista"])
print(f"Horas sin dato tras usar la prevista: {demanda_diaria.isna().sum()}")

# Después, el 22/05/2021 con el método de menor MAE
demanda_diaria = horario.fillna(rellenos["semana anterior ajustada"])
print(f"Horas sin dato al final: {demanda_diaria.isna().sum()}") #34 horas de 2 dias del año 2023
</pasted_content id="4c68">

<pasted_content id="4c68">
---------------------------------------------------------------------------
KeyError                                  Traceback (most recent call last)
Cell In[565], line 3
      1 # Solo 2021 y 2022: 2023 es el test y no se usa en el análisis
      2 #horario_train = horario[horario.index < "2023-01-01"] #Preguntar si relleno o no el train
----> 3 horario_train = horario[horario.index]
      4 
      5 # Primero, la prevista de REE: cubre 3 de los 4 días (no cuenta el 22/05/2021, que es el hueco real)
      6 demanda_diaria = horario["demanda_real"].fillna(horario_train["demanda_prevista"])

File ~/projects/machine_learning/practica2_demanda_electrica/.venv/lib/python3.12/site-packages/pandas/core/frame.py:4119, in DataFrame.__getitem__(self, key)
   4115                 indexer = [indexer]
   4116         else:
   4117             if is_iterator(key):
   4118                 key = list(key)
-> 4119             indexer = self.columns._get_indexer_strict(key, "columns")[1]
   4120 
   4121         # take() does not accept boolean indexers
   4122         if getattr(indexer, "dtype", None) == bool:

File ~/projects/machine_learning/practica2_demanda_electrica/.venv/lib/python3.12/site-packages/pandas/core/indexes/base.py:6212, in Index._get_indexer_strict(self, key, axis_name)
   6209 else:
   6210     keyarr, indexer, new_indexer = self._reindex_non_unique(keyarr)
-> 6212 self._raise_if_missing(keyarr, indexer, axis_name)
   6214 keyarr = self.take(indexer)
   6215 if isinstance(key, Index):
   6216     # GH 42790 - Preserve name from an Index

File ~/projects/machine_learning/practica2_demanda_electrica/.venv/lib/python3.12/site-packages/pandas/core/indexes/base.py:6261, in Index._raise_if_missing(self, key, indexer, axis_name)
   6259 if nmissing:
   6260     if nmissing == len(indexer):
-> 6261         raise KeyError(f"None of [{key}] are in the [{axis_name}]")
   6263     not_found = list(ensure_index(key)[missing_mask.nonzero()[0]].unique())
   6264     raise KeyError(f"{not_found} not in index")

KeyError: "None of [DatetimeIndex(['2021-01-01 00:00:00+01:00', '2021-01-01 01:00:00+01:00',\n               '2021-01-01 02:00:00+01:00', '2021-01-01 03:00:00+01:00',\n               '2021-01-01 04:00:00+01:00', '2021-01-01 05:00:00+01:00',\n               '2021-01-01 06:00:00+01:00', '2021-01-01 07:00:00+01:00',\n               '2021-01-01 08:00:00+01:00', '2021-01-01 09:00:00+01:00',\n               ...\n               '2023-12-31 14:00:00+01:00', '2023-12-31 15:00:00+01:00',\n               '2023-12-31 16:00:00+01:00', '2023-12-31 17:00:00+01:00',\n               '2023-12-31 18:00:00+01:00', '2023-12-31 19:00:00+01:00',\n               '2023-12-31 20:00:00+01:00', '2023-12-31 21:00:00+01:00',\n               '2023-12-31 22:00:00+01:00', '2023-12-31 23:00:00+01:00'],\n              dtype='datetime64[ns, Europe/Madrid]', name='fecha_hora', length=26280, freq=None)] are in the [columns]"
</pasted_content id="4c68">

que pasa?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**El error está en `horario[horario.index]`.** En una tabla, los corchetes con una lista de valores buscan **columnas**. Pandas busca una columna llamada `2021-01-01 00:00`, no la encuentra y da `KeyError`. La línea comentada sí funcionaba porque `horario.index < "2023-01-01"` es una lista de True/False, y con eso pandas filtra filas.

Para usar todos los años no hace falta filtrar: usa `horario` directamente.

La celda conserva además el fallo de antes: `demanda_diaria = horario.fillna(...)` descarta el primer relleno. Sustitúyela entera por esta:

```python
# Copia de los tres años, para no modificar los datos originales
demanda_diaria = horario.copy()

# Primero, la prevista de REE de esa misma hora: cubre 5 de los 6 días
demanda_diaria["demanda_real"] = demanda_diaria["demanda_real"].fillna(demanda_diaria["demanda_prevista"])
print(f"Horas sin dato tras usar la prevista: {demanda_diaria['demanda_real'].isna().sum()}")    # 17

# Después, el 22/05/2021 con el método de menor MAE
demanda_diaria["demanda_real"] = demanda_diaria["demanda_real"].fillna(rellenos["semana anterior ajustada"])
print(f"Horas sin dato al final: {demanda_diaria['demanda_real'].isna().sum()}")    # 0
```

Como `horario_train` desaparece, en la celda del cambio de hora («Comprobación de lo anterior») pon `horario`:

```python
print(horario.loc["2021-03-28"].head(4))
print(horario.loc["2021-10-31"].head(5))
```

**¿Se puede rellenar 2023? Sí, y es lo que decidió el grupo.** Está en la sección 5 de [evolucion_planteamiento.md](practica2_demanda_electrica/docs/evolucion_planteamiento.md#L46): se rellenan los 6 días antes de separar train y test. El relleno solo usa datos de ese día o anteriores y no ajusta nada con el test. La celda que te pasé antes dejaba 2023 sin rellenar, así que usa esta.

Después:
1. Borra `demanda_diaria_real.to_csv(...)` de la última celda, porque recorta el CSV a 2022.
2. Pulsa **Restart**, luego **Run All** y guarda.

En el CSV, el 18/04/2023 debe salir en unos 26.301 MW y el 05/11/2023 en unos 23.375 MW.

**Para los modelos**, el grupo ya tiene `ser.tabla_diaria()` en [series.py](practica2_demanda_electrica/src/utils/series.py), que hace este mismo relleno y añade la generación. Mejor que todos carguen los datos con esa función, para no tener dos versiones. El CSV puede quedarse como resultado del EDA.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-08 14:15:24 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 058c123f

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/eda.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
ahora el ree_horario_preprocesado es distinto al ree_horario normal?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
**Sí, ahora es distinto y el relleno ya está bien.** Solo le falta 2023.

| | `ree_horario.csv` | `ree_horario_preprocesado.csv` (14:14) |
|---|---|---|
| Filas | 26.280, una por hora | 730, una por día |
| Periodo | 2021 a 2023 | **2021 y 2022** |
| Columnas | 5 (demandas y precios) | Solo `demanda_real`, media diaria |
| Huecos de `demanda_real` | 102 horas | Rellenos |

El relleno solo cambia los 4 días con huecos de ese periodo:

| Día | Sin rellenar (MW) | CSV actual (MW) |
|---|---|---|
| 22/05/2021 | 25.546 | 26.094 |
| 07/11/2021 | 25.718 | 25.832 |
| 27/07/2022 | 31.164 | 33.496 |
| 13/12/2022 | 27.384 | 30.782 |

Los 730 días coinciden con la tabla común del grupo, `ser.tabla_diaria()`.

**Te quedan dos cosas:**

1. **Decidir si quieres 2023 en el CSV.** Si es solo para el EDA, puede quedarse así. Si alguien va a evaluar los modelos con él, necesita 2023. En ese caso, exporta `demanda_diaria` en lugar de `demanda_diaria_real`, que está recortada:

   ```python
   demanda_diaria.to_csv("../data/ree_horario_preprocesado.csv")
   ```

   Yo incluiría 2023, porque el CSV de generación ya llega hasta el 31/12/2023 y así los dos cubren los mismos días.

2. **Guardar el notebook (Ctrl+S).** La versión en disco es de las 14:07, anterior al CSV. Todavía tiene la celda de relleno con el fallo y la exportación de la demanda comentada. Si haces commit ahora, el notebook subido no generaría ese CSV.

Antes del commit, haz **Restart**, **Run All** y guarda, para confirmar que el notebook genera los dos CSV desde cero.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-09 21:01:55 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 02229aa5

**Prompt literal**

````text
como hago para traerme los cambios ultimos a mi local
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Ya he consultado el remoto con `git fetch`. Esto es lo que hay:

- Tu rama `p2/enzo/eda` está al día con `origin/p2/enzo/eda`. Ahí no tienes nada que traerte.
- Los cambios nuevos están en `main`, que va 5 commits por delante. Entre ellos están el merge de tu PR #24, el PR #23 de Rodrigo con LightGBM y el commit `cd23fbe`, que mide el error por día de la semana.
- Tienes un cambio sin commitear en `docs/ia/registro_ia_enzo.md`. Es la entrada de este prompt, que añadió el hook.

Tu rama ya está mergeada en `main`, así que lo normal es pasarte a `main` y actualizarla:

```bash
git switch main
git pull
```

`git switch` se lleva el cambio del registro a `main` sin problema, salvo que `main` haya tocado ese mismo archivo. En ese caso Git no te deja cambiar de rama. Guarda antes el cambio con `git stash`, y cuando termines del todo recupéralo con `git stash pop`.

Para seguir trabajando después, crea una rama nueva desde el `main` actualizado:

```bash
git switch -c p2/enzo/<tema>
```

Si en cambio quieres seguir en `p2/enzo/eda` con lo último de `main` incorporado:

```bash
git merge origin/main
```

Si quieres, lo hago yo.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-09 21:11:43 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 02229aa5

**Prompt literal**

````text
<pasted_content id="6d1e">
git switch main
git pull
error: Your local changes to the following files would be overwritten by checkout:
        practica2_demanda_electrica/docs/ia/registro_ia_enzo.md
Please commit your changes or stash them before you switch branches.
Aborting
Already up to date.
(practica2-demanda-electrica) enzoc@enzo:~/projects/machine_learning$
</pasted_content id="6d1e">
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Ya tienes los últimos cambios en local. Estás en `main`, al día con `origin/main` (último commit `cd23fbe`).

Tu `main` local iba 15 commits por detrás, así que se han bajado bastantes cosas. Entre ellas están el EDA, los notebooks de Ridge y LightGBM, los CSV de `resultados/` y las figuras.

El cambio de tu registro de IA sigue sin commitear. Lo guardé aparte con stash antes de cambiar de rama y lo recuperé sin conflictos. Contiene las entradas de estos prompts, que el hook añade solo.

Para seguir trabajando, crea una rama nueva desde aquí y el registro se viene con ella:

```bash
git switch -c p2/enzo/<tema>
```

La rama `p2/enzo/eda` ya está mergeada en `main`. Puedes borrarla en local con `git branch -d p2/enzo/eda` cuando quieras.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-09 21:13:01 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 02229aa5

**Prompt literal**

````text
que cosas se bajaron?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Se han bajado 12 commits de los tres. Algunos ya los tenías en tu rama `p2/enzo/eda`, pero no en tu `main` local.

**Pablo: modelo Ridge (PR #22)**
- `src/ridge.ipynb`: el notebook de Ridge, con grupos de variables, selección, ajuste, variantes y sobreajuste.
- `src/utils/series.py`: una función común para el calendario (día de la semana, mes y festivos), en one-hot o como números.
- `resultados/ridge*.csv`: los resultados de validación en el formato común.
- Ha actualizado las conclusiones y `docs/evolucion_planteamiento.md` con las decisiones de Ridge.

**Rodrigo: LightGBM (PR #23 y un commit posterior)**
- `src/modelos_rodrigo.ipynb`: LightGBM en versión directa, recursiva y multivariante, y la medición del sobreajuste en los modelos directos con diferenciación.
- `resultados/lightgbm_*.csv`, `naive*.csv`: sus resultados y los de las líneas base, cada uno con el detalle por fold y por paso.
- `src/utils/evaluacion.py` y `src/evaluacion.ipynb`: ahora el error se mide por día de la semana, con un origen de predicción por día.
- Ha añadido LightGBM a la evolución del planteamiento.

**Tú: EDA (PR #24, ya lo tenías en tu rama)**
- `src/eda.ipynb` y las figuras `docs/figuras/eda_*.png`.
- `data/ree_horario_preprocesado.csv` y `data/ree_generacion_diaria_preprocesado.csv`.
- Ignorar la carpeta `clases/`, que tiene los materiales del curso.

También se han actualizado los registros de IA tuyo y de Rodrigo.

Para ver el detalle de un commit concreto, usa `git show --stat <hash>`. Por ejemplo, `git show --stat cd23fbe`.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-09 21:14:52 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 02229aa5

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/svr.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
vale, entonces nada se perdio?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
No, no se ha perdido nada. Lo he comprobado:

- **Tu trabajo del EDA**: todos los commits de `p2/enzo/eda` están en `main`. No queda ninguno solo en tu rama.
- **El registro de IA**: el cambio sin commitear sigue en tu copia local (`M registro_ia_enzo.md`).
- **El stash**: no queda ninguno pendiente, porque `git stash pop` lo aplicó y después lo borró.
- **`src/svr.ipynb`**, el que tienes abierto: es un archivo nuevo que Git aún no sigue (untracked), modificado a las 21:14. No está en ningún commit de nadie, así que es tuyo y solo existe en tu máquina. `git switch` y `git pull` no tocan los archivos sin seguimiento, así que está intacto. Cuando quieras subirlo, haz commit en una rama nueva (`p2/enzo/svr`, por ejemplo) para que no se pierda.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-09 21:25:33 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 02229aa5

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/svr.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
explicame ahora que datos deberia tomar para hacer mi svr, los de series y evaluacion y constantes?
me faltaría aplicar el preprocesamiento hecho en el eda para compelemtnar? que cosas estan hechas en series, evaluacion y constantes que no esten hechas en eda y que cosas en eda que no este en el resto?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
Ya he leído `series.py`, `evaluacion.py`, `constantes.py`, el EDA y tu `svr.ipynb`. Esto es lo que hay.

## Qué datos usar para el SVR

**No tienes que aplicar el preprocesamiento del EDA.** Para el SVR basta con lo común de `utils`, que es lo mismo que usan Pablo en `ridge.ipynb` y Rodrigo en `modelos_rodrigo.ipynb`:

```python
diario = ser.tabla_diaria()                          # datos ya limpios y diarios
train, test = evaluacion.particion(diario)           # 2021-2022 / 2023
cal_train = ser.calendario(train.index, one_hot=True)  # one-hot, igual que Ridge
```

Los CSV `*_preprocesado.csv` del EDA no los lee ningún notebook. No los uses: tienen diferencias con `tabla_diaria()`, que explico más abajo. Que todo el grupo parta de la misma tabla es lo que permite comparar los modelos entre sí.

## Qué hace cada archivo

| Archivo | Qué contiene |
|---|---|
| `constantes.py` | Las decisiones fijas del grupo: horizonte 7, semilla 42, test en 2023, validación desde 2022, `periodo_estacional = 7`, ventana expansiva con reentrenamiento y las rutas. |
| `series.py` | El preprocesamiento. `tabla_diaria()` lee el horario con zona horaria y rellena `demanda_real`: primero con la prevista y luego con la "semana anterior ajustada", el método que ganó en tu EDA. Después pasa a medias diarias, anula los días incompletos, une la generación y quita `gen_fuel_gas`. `calendario()` añade el día de la semana, el mes y los festivos. |
| `evaluacion.py` | Todo lo de evaluar: partición, CV (`crear_cv`, `crear_cv_horizonte`), baselines, métricas (MAE, RMSE, MAPE, MASE…), `sobreajuste`, `curva_validacion`, los tests de Wilcoxon y Diebold-Mariano, el error por tipo de día y `guardar_resultados`. |

## Qué está en utils y no en el EDA

- **Rellenar todos los años igual.** Tu EDA rellena la prevista solo con `horario_train`, y en 2023 quedan 34 horas sin dato. `rellenar_demanda_real` lo aplica a toda la serie, y eso es válido porque no aprende nada de los datos.
- **Anular los días incompletos.** El `resample("D").mean()` del EDA no anula un día al que le faltan horas, así que la media sale sesgada. `a_diario` sí lo anula.
- **Índice diario de la generación.** El EDA la lee con `utc=True`, y el índice queda como `2021-01-01 00:00:00+00:00`, que no cuadra con las fechas sin zona de la demanda. `cargar_diario` la deja como fecha simple.
- **Calendario y festivos** como variables exógenas, y **toda la evaluación**.

## Qué está en el EDA y no en utils

El EDA no aporta transformaciones que te falten. Aporta **las justificaciones** que tendrás que citar en el SVR:

- **Comparación de métodos de imputación**, con el MAE ocultando sábados. Justifica el relleno que usa `series.py`.
- **Comprobación del cambio de hora**: los días de 23 y 25 horas.
- **Estacionalidad semanal fuerte** (F_S = 0,869) y ACF con picos cada 7 días. Justifica `lags = 7` y `periodo_estacional = 7`. Fíjate en que `constantes.py` dice "a confirmar con el EDA": tu EDA es el que lo confirma.
- **ADF estacionaria, sin tendencia marcada.** Por eso no diferencias.
- **Box-Cox, log y raíz cuadrada sin efecto significativo.** Por eso no transformas la `y`.
- **Días atípicos**: de 18, 14 son festivos nacionales. Esto justifica la columna `festivo`. Hay además una limitación que conviene mencionar: Nochebuena, Jueves Santo y el 26/12 no salen como festivos, porque `calendario()` solo tiene los nacionales.

## Lo específico del SVR

- **El escalado es obligatorio.** El SVR trabaja con distancias, así que usa `transformer_y=StandardScaler()` y `transformer_exog=StandardScaler()`, como hace Ridge. Escalar dentro del forecaster cumple la regla de estimarlo solo con el train.
- El calendario va en **one-hot**: el docstring de `calendario()` ya nombra el SVR.
- Ahora mismo `svr.ipynb` es una copia del de Ridge: el título dice "Modelo Ridge" e importa `Ridge`. La estructura te sirve tal cual (defecto → grupos de variables → ajuste → sobreajuste → guardar). Tendrías que cambiar el estimador por `SVR()` y ajustar `C`, `epsilon` y `gamma` en vez de `alpha`.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_


---

## 2026-12-09 23:59:29 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 02229aa5

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/clases/2_Predicci_nSeriesTemporales_I.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>


<pasted_content id="6d1e">
forecaster_baseline = ForecasterEquivalentDate(offset=12, n_offsets=1)
forecaster_baseline.fit(y=gift_train)
predicciones_baseline = forecaster_baseline.predict(steps=steps)
#steps = horizontes
predicciones_baseline
</pasted_content id="6d1e">

como funciona?
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
`ForecasterEquivalentDate` es un **modelo de referencia (baseline)**. No aprende nada: predice cada fecha copiando el valor de una **fecha equivalente del pasado**.

## Línea a línea

```python
forecaster_baseline = ForecasterEquivalentDate(offset=12, n_offsets=1)
```
- **`offset=12`**: cuántos periodos hacia atrás está la "fecha equivalente". La serie `gift` es **mensual**, así que 12 significa "el mismo mes del año anterior".
- **`n_offsets=1`**: cuántas fechas equivalentes usa. Con 1, copia el valor tal cual. Con `n_offsets=3`, por ejemplo, tomaría el mismo mes de los 3 años anteriores y los combinaría con `agg_func`, que por defecto es la media.

```python
forecaster_baseline.fit(y=gift_train)
```
No entrena nada. Solo **guarda los últimos valores del train**, los que necesitará para copiar. Con `offset=12` y `n_offsets=1`, le bastan los últimos 12 meses.

```python
predicciones_baseline = forecaster_baseline.predict(steps=steps)
```
Predice `steps` periodos hacia delante; `steps` es el horizonte. Cada predicción es el valor de 12 meses antes:

| Se predice | Copia el valor de |
|---|---|
| enero de 2024 | enero de 2023 |
| febrero de 2024 | febrero de 2023 |
| … | … |

Si `steps > 12`, a partir del mes 13 la fecha equivalente cae dentro de lo que se está prediciendo. En ese caso reutiliza sus propias predicciones, así que repite el último año una y otra vez.

```python
predicciones_baseline
```
Muestra la serie con las predicciones, indexada por fecha.

## Para qué sirve

Es el **mínimo que un modelo tiene que superar**. Si un SVR o un Ridge no mejora a "copiar lo del año pasado", no aporta nada. La regla de la práctica lo exige: siempre se compara con al menos el naïve estacional.

## En vuestra práctica

Es justo lo que hace `evaluacion.baselines()`, pero con datos diarios:

```python
"Naïve": ForecasterEquivalentDate(offset=1, n_offsets=1),                          # el último día, repetido 7 veces
"Naïve estacional": ForecasterEquivalentDate(offset=cte.periodo_estacional, n_offsets=1)  # offset=7: el mismo día de la semana anterior
```

En la clase, el periodo estacional es 12 porque la serie es mensual con ciclo anual. En vuestra serie es 7, porque es diaria con ciclo semanal; tu EDA lo confirma con la ACF. Por eso el MASE del SVR (0,66) significa que se equivoca un 34 % menos que el naïve estacional.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-10 00:24:26 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** a2b85b5d

**Prompt literal**

````text
<ide_selection>The user selected the lines 1 to 4 from /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/svr.ipynb:
**Conclusiones**

El SVR en directo es el que menos variabilidad presenta, con 1356 MW ± 980.48, pero 
_Pendiente: redactar tras ejecutar el notebook._ Mirar si el SVR solo con retardos mejora al naïve estacional (MASE < 1), si hay diferencia entre recursivo y directo, el sesgo (ME) y la variación entre folds.

This may or may not be related to the current task.</ide_selection>


<pasted_content id="9604">
**Conclusiones**

El SVR en directo es el que menos variabilidad presenta, con 1356 MW ± 980.48, pero 
_Pendiente: redactar tras ejecutar el notebook._ Mirar si el SVR solo con retardos mejora al naïve estacional (MASE < 1), si hay diferencia entre recursivo y directo, el sesgo (ME) y la variación entre folds.
</pasted_content id="9604">

redactamelo
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.337)

**Respuesta final**

````markdown
He redactado las conclusiones de la sección 3 (celda `svr-09`) en [svr.ipynb](practica2_demanda_electrica/src/svr.ipynb), con las cifras de las celdas 7 y 8. Son cuatro puntos:

1. **Frente al naïve estacional:** el SVR directo baja el MAE un 14 % (MASE 0,91). El recursivo (MASE 1,01) apenas mejora. Ojo: en validación, el propio naïve estacional tiene un MASE de 1,06, así que el umbral de 1 no es la referencia justa.
2. **Recursivo frente a directo:** el directo gana en todas las métricas, quizá porque el recursivo acumula errores al usar sus propias predicciones. A cambio tarda unas 8 veces más. Como en la sección 3 no hay prueba de Wilcoxon, no digo que la diferencia sea significativa y lo dejo para la sección 4.
3. **Sesgo:** el recursivo no tiene sesgo (ME = 20 MW). El directo predice de media 286 MW por encima de lo real, en torno al 1 % de la demanda. Encaja con que la demanda bajó de 2021 a 2022. Lo he comprobado en `evaluacion.py`: ME = real − predicción, así que un ME negativo significa que el modelo se pasa.
4. **Variación entre folds:** tu frase decía que el directo «es el que menos variabilidad presenta», y la he matizado. Es verdad en valor absoluto, pero en los tres modelos la desviación del MAE es en torno al 70 % de su media. Así que el directo no es más estable, solo tiene menos error.

Dos cosas que debes revisar:
- **Tu frase sin terminar:** en el archivo guardado no estaba, así que no la he continuado y he escrito la celda entera. Si tienes el notebook abierto con cambios sin guardar, VS Code puede avisarte de un conflicto. Quédate con la versión del disco o copia el texto a mano.
- **Registro de IA:** el hook ya había guardado el prompt en `registro_ia_enzo.md`, así que no he añadido otra entrada. El `Análisis crítico` te toca rellenarlo a ti.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-10 01:07:12 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** e1b06fd6

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/src/svr.ipynb in the IDE. This may or may not be related to the current task.</ide_opened_file>
quiero conectarme a la rama svr enzo
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.340)

**Respuesta final**

````markdown
Ya estás en la rama `p2/enzo/svr`.

- **Qué hice:** antes de cambiarme, puse la rama al día con `main` (commit `cd23fbe`), porque se había quedado en un commit antiguo. No tenía commits propios, así que no se ha perdido nada.
- **Tus cambios sin commit siguen intactos:** el notebook `src/svr.ipynb`, los tres CSV de `resultados/svr*.csv` y los cambios de tu registro de IA.
- **Ojo:** las 5 figuras del EDA de `docs/figuras/` (y su `.gitkeep`) aparecen como borradas en tu copia local. Si no las borraste a propósito, puedes recuperarlas con `git restore practica2_demanda_electrica/docs/figuras/`. Si estás a punto de hacer un commit, evita meter ese borrado sin querer.
- La rama todavía no existe en GitHub. Cuando hagas el primer push, usa `git push -u origin p2/enzo/svr`.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-10 18:06:47 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 36935407

**Prompt literal**

````text
<ide_opened_file>The user opened the file /home/enzoc/projects/machine_learning/practica2_demanda_electrica/docs/ia/registro_ia_enzo.md in the IDE. This may or may not be related to the current task.</ide_opened_file>
quiero solo exportar los multivariantes que ya hay, no como rodrigo, sino como estan evaluados hasta el momento en svr y en ridge
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.340)

**Respuesta final**

````markdown
El Ridge multivariante ya está guardado: 952,5 MW, el mismo valor que en la sección 4, con sus 52 folds. El SVR sigue ejecutándose en segundo plano y te aviso cuando termine.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-10 18:11:43 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 36935407

**Prompt literal**

````text
<task-notification>
<task-id>b36oeth8j</task-id>
<tool-use-id>toolu_015JUojrozi7c1v4mznFPzBU</tool-use-id>
<output-file>/tmp/claude-1000/-home-enzoc-projects-machine-learning/36935407-1b61-4880-ad50-b35ede5016d5/tasks/b36oeth8j.output</output-file>
<status>completed</status>
<summary>Background command "Execute SVR notebook in place (background)" completed (exit code 0)</summary>
</task-notification>
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.340)

**Respuesta final**

````markdown
He guardado los dos multivariantes tal como estaban evaluados en la sección 4, con los valores por defecto. No he ajustado nada ni he añadido secciones. Los dos notebooks se han ejecutado enteros sin errores.

**El único cambio en los notebooks** está en la sección 8 (Guardar resultados) de [ridge.ipynb](src/ridge.ipynb) y [svr.ipynb](src/svr.ipynb):
- En la celda de código he añadido tres líneas. Toman la fila del multivariante de `tabla_mv` y sus errores por fold de `folds`, los dos ya calculados en la sección 4, y los guardan sin volver a evaluarlo.
- En el texto de la sección he añadido una frase que lo explica.

**Ficheros nuevos en `resultados/`:**

| Modelo | MAE | MASE | Ficheros |
|---|---|---|---|
| Ridge multivariante | 952,5 MW | 0,76 | `ridge_multivariante.csv` y `_folds.csv` |
| SVR multivariante | 1.022,2 MW | 0,81 | `svr_multivariante.csv` y `_folds.csv` |

Los valores coinciden con los de la sección 4 de cada notebook.

**Qué tienes que saber:**
- **No hay `_pasos.csv`.** En la sección 4 no se calculó el error por paso, así que la comparación final no tendrá la curva por paso de estos dos modelos. Si la quieres, se calcula con `evaluar_horizonte` y son unas pocas líneas más.
- **He cambiado el nombre del modelo** de "… multivariante + calendario" a "Ridge multivariante" y "SVR multivariante", para que coincida con "LightGBM multivariante" en la tabla común.
- **Los CSV de los univariantes no cambian.** Al reejecutar solo variaba el tiempo de ejecución, así que los he dejado como estaban.
- **No he hecho commit.** Los cambios son los dos notebooks y los cuatro CSV nuevos.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-10 18:12:16 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 36935407

**Prompt literal**

````text
calcula los pasos tambien
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.340)

**Respuesta final**

````markdown
Ridge ya tiene `ridge_multivariante_pasos.csv`: 506 MW a un día vista y 1.240 MW a siete días. El SVR se está ejecutando en segundo plano y te aviso cuando termine.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-10 18:16:54 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 36935407

**Prompt literal**

````text
que comando hay para hacer el merge de este PR? no lo añadas al registro de IA enzoiç
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.340)

**Respuesta final**

````markdown
No tienes instalada la CLI de GitHub (`gh`), así que el comando de merge todavía no te funcionaría. Antes de hacerlo, ojo con una cosa.

**Aún no lo fusiones.** Has hecho el commit `191ca46 Export multivariantes` y ya está subido, pero el notebook del SVR todavía se está ejecutando en segundo plano. Por eso el commit no tiene `resultados/svr_multivariante_pasos.csv` ni las salidas nuevas de `svr.ipynb`. Cuando termine, que tarda unos minutos y te aviso, tendrás que hacer otro commit con esos dos archivos y subirlo. Después ya puedes fusionar.

**Para hacer el merge con comandos**, instala `gh` (en WSL/Ubuntu):

```bash
sudo apt install gh
gh auth login
```

Y desde la carpeta del repositorio:

```bash
gh pr create --base main --head p2/enzo/svr --fill   # solo si el PR todavía no existe
gh pr merge p2/enzo/svr --merge                      # fusiona el PR de esta rama con un merge commit
```

Uso `--merge` porque es como se han fusionado los PR anteriores (los commits "Merge pull request #…"). También puedes hacerlo en GitHub, con el botón **Merge pull request** de la página del PR.

**Registro de IA:** no he añadido nada. El hook captura cada prompt solo, así que puede que este ya esté al final de tu registro. Ten en cuenta que las normas de la práctica exigen registrar cada petición.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

## 2026-12-10 18:17:12 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 36935407

**Prompt literal**

````text
<task-notification>
<task-id>boxuatpql</task-id>
<tool-use-id>toolu_016RGzut7nitGDohr85Jj5zs</tool-use-id>
<output-file>/tmp/claude-1000/-home-enzoc-projects-machine-learning/36935407-1b61-4880-ad50-b35ede5016d5/tasks/boxuatpql.output</output-file>
<status>completed</status>
<summary>Background command "Execute SVR notebook in place (background)" completed (exit code 0)</summary>
</task-notification>
````

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.340)

**Respuesta final**

````markdown
El notebook del SVR ya ha terminado sin errores. El error por paso del SVR multivariante queda así:

| Paso | t+1 | t+2 | t+3 | t+4 | t+5 | t+6 | t+7 |
|---|---|---|---|---|---|---|---|
| MAE (MW) | 710 | 908 | 1.036 | 1.114 | 1.175 | 1.210 | 1.228 |

A un día vista se equivoca bastante más que el SVR univariante (486 MW). En cambio, a siete días queda cerca del Ridge multivariante (1.240 MW).

En los CSV que ya estaban en tu commit solo cambiaba el tiempo de ejecución, así que los he dejado como estaban.

**Te quedan dos cambios sin commit para completar el PR:**
- `resultados/svr_multivariante_pasos.csv`, que es nuevo.
- `src/svr.ipynb`, con las salidas de la ejecución completa.

```bash
git add src/svr.ipynb resultados/svr_multivariante_pasos.csv
git commit -m "AÑADIR el error por paso del SVR multivariante"
git push
```

Después ya puedes fusionar el PR con los comandos de antes.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---

**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.341)

**Respuesta final**

````markdown
Son dos formas de decir **con cuánta antelación se hace la predicción**.

- **A un día vista (t+1):** se predice mañana. Por ejemplo, el domingo por la noche se predice la demanda del lunes.
- **A 7 días vista (t+7):** se predice dentro de una semana. El mismo domingo por la noche se predice la demanda del domingo siguiente.

Cada día t el modelo predice los 7 días siguientes a la vez, de t+1 a t+7. El lunes 10 de abril, por ejemplo, se puede predecir de siete formas distintas:

| Cuándo se predice | Antelación |
|---|---|
| Domingo 9 | a 1 día vista |
| Sábado 8 | a 2 días vista |
| … | … |
| Lunes 3 | a 7 días vista |

**En el gráfico del test:**
- **La línea azul (a 1 día vista)** es, para cada fecha, la predicción hecha el día anterior. Está muy pegada a la real porque el modelo conoce la demanda de ayer.
- **La línea naranja (a 7 días vista)** es la predicción de cada fecha hecha una semana antes. Se separa más porque:
  - el modelo no sabe qué ha pasado en esos 6 días intermedios;
  - al ser recursivo, usa sus propias predicciones de esos días como si fueran datos reales, y los errores se van sumando.

Por eso el error crece con la antelación: en el test, el SVR se equivoca **477 MW a un día vista** y **1.067 MW a 7 días vista**.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

---
