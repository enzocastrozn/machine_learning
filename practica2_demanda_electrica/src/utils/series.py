"""Código común de la práctica 2: carga de los datos de REE y paso de horas a días."""
import pandas as pd

from . import constantes as cte
from . import evaluacion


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


def calendario(indice, one_hot=True):
    """Variables de calendario de las fechas de `indice`: se conocen para todo el horizonte, así que van como exógenas.

    one_hot=True (Ridge, SVR): día de la semana (dia_0 … dia_6, 0 = lunes) y mes (mes_1 … mes_12) en columnas 0/1.
        Un modelo lineal o de distancias trataría un número del 0 al 6 como una cantidad (el domingo, «seis veces» el martes).
    one_hot=False (LightGBM): dia_semana (0-6) y mes (1-12) como números; a los árboles les basta, porque cortan por umbrales.
    En los dos casos, festivo (0/1) con los festivos nacionales de evaluacion.festivos(), la lista de la evaluación.
    """
    if one_hot:
        # categorías fijas: los 7 días que se predicen tienen las mismas columnas que el train (si no, skforecast da error)
        dia = pd.Categorical(indice.dayofweek, categories=range(7))        # 0 = lunes
        mes = pd.Categorical(indice.month, categories=range(1, 13))
        cal = pd.concat([pd.get_dummies(dia, prefix="dia", dtype=float),
                         pd.get_dummies(mes, prefix="mes", dtype=float)], axis=1)
        cal.index = indice
    else:
        cal = pd.DataFrame({"dia_semana": indice.dayofweek, "mes": indice.month}, index=indice, dtype=float)
    cal["festivo"] = indice.isin(evaluacion.festivos(sorted(set(indice.year)))).astype(float)
    return cal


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


