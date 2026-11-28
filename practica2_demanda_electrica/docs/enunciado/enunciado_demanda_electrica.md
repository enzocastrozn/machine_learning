# Trabajo práctico: predicción de la demanda eléctrica en España (curso 2026/2027)

> **Transcripción** del PDF [`Practica_2_Machine_Learning_Demanda_Electrica.pdf`](Practica_2_Machine_Learning_Demanda_Electrica.pdf), para poder consultarlo desde el repositorio. El documento oficial es el PDF publicado en el Aula Virtual; en caso de duda, manda el PDF.

## 1. Contexto

Red Eléctrica de España (REE) es el operador del sistema eléctrico. Publica de forma abierta, a través de su servicio REData, la demanda de energía, los precios del mercado y la generación por tecnología. Una predicción fiable de la demanda a una semana vista es útil para planificar qué centrales se programan, para comprar energía con antelación y para anticipar situaciones de tensión en la red.

En este trabajo, tienes que construir y evaluar un modelo que prediga la demanda eléctrica diaria para los próximos 7 días.

## 2. Descripción del dataset

Se entregan dos ficheros en la carpeta «Trabajo 2. Predicción de Series Temporales/Data»:

- `ree_horario.csv`: demanda y precios, una fila por hora.
- `ree_generacion_diaria.csv`: generación por tecnología, una fila por día (REE no la publica con mayor detalle).

Periodo: del 1 de enero de 2021 al 31 de diciembre de 2023.

Origen: REData (https://www.ree.es/es/datos/todos-los-datos), sistema peninsular, descargado de su API pública.

### `ree_horario.csv` (26.280 filas)

La primera columna, `fecha_hora`, indica el instante (hora peninsular y su desfase respecto a UTC).

| Variable | Descripción | Unidad |
|---|---|---|
| `demanda_real` | Demanda eléctrica medida, media de la hora | MW |
| `demanda_prevista` | Demanda prevista por REE, media de la hora | MW |
| `demanda_programada` | Demanda programada por REE, media de la hora | MW |
| `precio_spot` | Precio del mercado diario de electricidad | €/MWh |
| `pvpc` | Precio voluntario para el pequeño consumidor | €/MWh |

### `ree_generacion_diaria.csv` (1.095 filas)

La primera columna, `fecha`, es el día natural.

| Variable | Descripción | Unidad |
|---|---|---|
| `gen_hidráulica`, `gen_nuclear`, `gen_carbón`, `gen_motores_diésel`, `gen_turbina_de_gas`, `gen_turbina_de_vapor`, `gen_ciclo_combinado`, `gen_hidroeólica`, `gen_eólica`, `gen_solar_fotovoltaica`, `gen_solar_térmica`, `gen_otras_renovables`, `gen_cogeneración`, `gen_residuos_no_renovables`, `gen_residuos_renovables` | Energía generada en el día por cada tecnología | MWh |
| `gen_generación_total` | Energía generada en el día por todas las tecnologías | MWh |
| `gen_fuel_gas` | Energía generada con fuel y gas | MWh |

### Notas sobre los datos

- Los datos proceden de una fuente real y se ofrecen tal como los proporciona la API, con las limitaciones habituales de este tipo de series. Forma parte del trabajo revisarlos y decidir cómo tratarlos.
- La demanda es una potencia media (MW), los precios se expresan en €/MWh y la generación es energía acumulada (MWh), por lo que no son directamente comparables entre sí.
- Los datos horarios y los diarios tienen frecuencias distintas.

## 3. Objetivo

Construir un modelo que, a partir de la información disponible hasta un día t, prediga la `demanda_real` diaria de los 7 días siguientes (t+1, …, t+7).

El modelo debe poder utilizarse en la práctica: al predecir, solo se dispone de la información que realmente existe en ese instante.

## 4. Qué hay que hacer

1. **Análisis exploratorio.** Describe la serie objetivo.
2. **Preprocesado.** Revisa la calidad de los datos y prepáralos para el modelado.
3. **Selección de variables.** Decide qué variables y qué transformaciones de ellas entran en el modelo. Justifica la elección en función del objetivo y del horizonte de predicción.
4. **Modelado.** Entrena al menos tres modelos distintos con skforecast.
5. **Evaluación.** Evalúa los modelos y compara los resultados con al menos 3 métricas distintas justificando su uso. Tendrás que realizar un proceso de ajuste de hiperparámetros justificando la selección de los valores explorados.
6. **Conclusiones.** Se deberán obtener conclusiones claras, justificadas y razonadas sobre el mejor modelo de predicción. Este análisis podrá realizarse desde diferentes puntos de vista, siempre que todos estén justificados en relación con el problema planteado. En estas conclusiones, sería interesante realizar una valoración tanto cualitativa como cuantitativa de los mejores modelos seleccionados, analizando aspectos como la complejidad, la interpretabilidad y/o la robustez. Resume qué has aprendido y cuáles son las limitaciones de tu solución.
7. **Análisis estadísticos.** Este apartado es opcional y se valorará positivamente.
