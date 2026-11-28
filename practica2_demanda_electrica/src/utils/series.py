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


def a_diario(h, agregacion):
    """Pasa la tabla horaria a días naturales en hora peninsular.

    agregacion = {"columna": "mean" | "sum" | "max" | "min"}: una función por variable, decidida y justificada.
    """
    d = h.resample("D").agg(agregacion)
    d.index = d.index.tz_localize(None)              # fechas sin zona, como las del fichero diario
    return d.asfreq(cte.frecuencia)


def cargar_diario(ruta=cte.ruta_diario):
    """Lee el CSV de generación diaria con la fecha como índice y frecuencia diaria."""
    return pd.read_csv(ruta, parse_dates=["fecha"], index_col="fecha").asfreq(cte.frecuencia)
