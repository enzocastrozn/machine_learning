"""Código común de la práctica 2: carga de los datos de REE y paso de horas a días."""
import pandas as pd

from . import constantes as cte


def cargar_horario(ruta=cte.ruta_horario):
    """Lee el CSV horario con el instante en hora peninsular (índice con zona horaria).

    Las fechas llevan su desfase respecto a UTC, que no es siempre el mismo. Por eso se leen con utc=True
    (pandas 3 da error sin él) y después se pasan a hora peninsular.
    """
    df = pd.read_csv(ruta)
    instante = pd.to_datetime(df.pop("fecha_hora"), utc=True).dt.tz_convert(cte.zona_horaria)
    return df.set_index(instante).sort_index()


def auditar_horario(h):
    """Antes de agregar: instantes repetidos, horas que faltan y cuántas horas tiene cada día.

    Devuelve los nulos por columna y año.
    """
    esperado = pd.date_range(h.index.min(), h.index.max(), freq="h")      # rejilla horaria completa, con zona
    print(f"Filas: {len(h)} | instantes repetidos: {h.index.duplicated().sum()} | "
          f"horas que faltan: {len(esperado.difference(h.index))}")
    print("Días según su número de horas:", h.resample("D").size().value_counts().sort_index().to_dict())
    return h.isna().groupby(h.index.year).sum()


def rellenar_demanda_real(h):
    """Rellena las horas sin demanda_real antes de pasar a días.

    1. Con la demanda_prevista de REE de esa misma hora.
    2. Si tampoco hay prevista, con la misma hora de la semana anterior, escalada para que las horas que sí
       tienen dato ese día cuadren con las de la semana anterior.

    Solo usa información de ese día y de días anteriores, y no aprende nada de los datos (no hay medias ni
    parámetros ajustados), así que puede ir en la tabla común, antes de partir en train y test.
    """
    real = h["demanda_real"].fillna(h["demanda_prevista"])
    semana_antes = real.shift(7 * 24)                                   # la misma hora, 168 horas antes
    dia = pd.Series(real.index.tz_localize(None).normalize(), index=real.index)
    con_las_dos = real.notna() & semana_antes.notna()
    escala = (real[con_las_dos].groupby(dia[con_las_dos]).sum()
              / semana_antes[con_las_dos].groupby(dia[con_las_dos]).sum())   # cuánto más alto va el día que la semana anterior
    real = real.fillna(semana_antes * dia.map(escala))
    return h.assign(demanda_real=real)


def a_diario(h, agregacion):
    """Pasa la tabla horaria a días naturales en hora peninsular.

    agregacion = {"columna": "mean" | "sum" | "max" | "min"}: una función por variable, decidida y justificada.
    Un día en que a una columna le falta alguna hora queda nulo en esa columna: la media o la suma de solo
    unas horas da un valor sesgado que parece real.
    """
    columnas = list(agregacion)
    d = h[columnas].resample("D").agg(agregacion)
    incompleto = h[columnas].isna().resample("D").sum() > 0     # True: ese día a la columna le falta alguna hora
    d = d.mask(incompleto)
    d.index = d.index.tz_localize(None)                          # fechas sin zona, como las del fichero diario
    return d.asfreq(cte.frecuencia)


def cargar_diario(ruta=cte.ruta_diario):
    """Lee el CSV de generación diaria con la fecha como índice y frecuencia diaria."""
    return pd.read_csv(ruta, parse_dates=["fecha"], index_col="fecha").asfreq(cte.frecuencia)


# ── Tabla diaria común ───────────────────────────────────────────────────────────────────────────

AGREGACION = {                     # todas son medias de cada hora (MW o €/MWh), así que la media del día
    "demanda_real": "mean",
    "demanda_prevista": "mean",
    "demanda_programada": "mean",
    "precio_spot": "mean",
    "pvpc": "mean",
}
COLUMNAS_FUERA = ["gen_fuel_gas"]  # 1.085 días sin dato y los otros 10 valen ±0,001 MWh


def tabla_diaria():
    """Tabla diaria común: el fichero horario (con la demanda real rellenada) pasado a días y unido a la generación.

    Solo lleva decisiones que no dependen de qué días son train y cuáles test. Lo que se aprende de los datos
    (imputar con una media, escalar) va dentro de cada modelo, después de partir.
    """
    h = rellenar_demanda_real(cargar_horario())
    d = a_diario(h, AGREGACION)
    g = cargar_diario().drop(columns=COLUMNAS_FUERA)
    return d.join(g, how="left").asfreq(cte.frecuencia)


