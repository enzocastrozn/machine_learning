"""Código común del grupo para evaluar los modelos."""
import time
from copy import deepcopy
from itertools import combinations

import holidays
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import mean_absolute_error
from skforecast.direct import ForecasterDirectMultiVariate
from skforecast.model_selection import TimeSeriesFold, backtesting_forecaster, backtesting_forecaster_multiseries
from skforecast.recursive import ForecasterEquivalentDate, ForecasterRecursive
from statsmodels.stats.multitest import multipletests

from . import constantes as cte

un_dia = pd.Timedelta(days=1)


def fecha(valor, nombre):
    """Devuelve la fecha indicada o, si no se indica, la de constantes.py; falla si ninguna está fijada."""
    valor = valor or getattr(cte, nombre)
    if valor is None:   # sin esta comprobación, pd.Timestamp(None) da NaT y los cortes salen mal sin avisar
        raise ValueError(f"Falta la fecha: pásala como argumento o fija {nombre} en constantes.py")
    return pd.Timestamp(valor)


# 1. Partición cronológica
def particion(datos, inicio_test=None):
    """Train hasta el día anterior a inicio_test y test desde ese día; sin indicarlo, usa el de constantes.py."""
    inicio_test = fecha(inicio_test, "inicio_test")
    return datos.loc[:inicio_test - un_dia], datos.loc[inicio_test:]


# 2. Medidas de error
def medidas_error(y_true, y_pred, y_train, m=cte.periodo_estacional):
    """ME, MAE, RMSE, MAPE y MASE (con denominador estacional de periodo m)."""
    y_true = np.asarray(y_true, dtype=float)
    # e = real - predicción: ME > 0 es que el modelo subpredice y ME < 0 que sobrepredice
    e = y_true - np.asarray(y_pred, dtype=float)
    # MAE del naïve estacional en el train; el MASE de skforecast usa el naïve a un paso, sin estacionalidad
    escala = np.mean(np.abs(y_train.values[m:] - y_train.values[:-m]))
    return {"ME": e.mean(),
            "MAE": np.abs(e).mean(),
            "RMSE": np.sqrt((e ** 2).mean()),
            # en %; es seguro porque la demanda nunca se acerca a 0 (dividir por valores pequeños lo dispararía)
            "MAPE": 100 * np.mean(np.abs(e / y_true)),
            "MASE": np.abs(e).mean() / escala}


def errores_por_paso(predicciones, metrica=mean_absolute_error):
    """Error de cada paso del horizonte a partir de las predicciones del backtesting."""
    # skforecast 0.27 indica en "step" el paso de cada predicción (1 = t+1 … 7 = t+7) y trae el real en "y_true"
    errores = pd.Series({paso: metrica(g["y_true"], g["pred"]) for paso, g in predicciones.groupby("step")})
    errores.index.name = "Paso del horizonte"
    return errores


def errores_por_fold(predicciones, y_train):
    """Medidas de error de cada fold, para comparar los modelos fold a fold."""
    return pd.DataFrame({fold: medidas_error(g["y_true"], g["pred"], y_train)
                         for fold, g in predicciones.groupby("fold")}).T.rename_axis("fold")


def media_desv(tabla):
    """Resume los errores por fold en 'media ± desviación' de cada métrica."""
    return tabla.mean().map("{:.2f}".format) + " ± " + tabla.std().map("{:.2f}".format)


def cobertura(predicciones, y):
    """Proporción de valores reales dentro del intervalo de predicción."""
    y_real = y.loc[predicciones.index]
    return ((y_real >= predicciones["lower_bound"]) & (y_real <= predicciones["upper_bound"])).mean()


# 3. Esquemas de backtesting
def crear_cv(inicio_validacion=None, window_size=None):
    """Validación cruzada expansiva, reentrenando en cada fold y con folds del tamaño del horizonte."""
    inicio = fecha(inicio_validacion, "inicio_validacion")
    return TimeSeriesFold(
        steps=cte.horizonte,
        initial_train_size=inicio - un_dia,   # skforecast 0.27 entrena hasta esta fecha incluida
        window_size=window_size,              # solo hace falta para ver las particiones con split()
        fold_stride=None,
        refit=cte.refit,
        fixed_train_size=cte.ventana_fija,
        gap=0,
        allow_incomplete_fold=False,          # el resto de 1 día pesaría como una semana en la media por fold y en Wilcoxon
        verbose=False,
    )


def crear_cv_horizonte(inicio_validacion=None, window_size=None):
    """Un origen por día y solo horizontes completos, para el error en cada paso del horizonte (y para el test)."""
    inicio = fecha(inicio_validacion, "inicio_validacion")
    return TimeSeriesFold(
        steps=cte.horizonte,
        initial_train_size=inicio - un_dia,
        window_size=window_size,
        fold_stride=1,
        refit=cte.refit_por_paso,             # reentrenar cada pocos folds reduce el coste
        fixed_train_size=cte.ventana_fija,
        gap=0,
        allow_incomplete_fold=False,
        verbose=False,
    )


# 4. Modelos de referencia
def baselines():
    """Naïve (todo el horizonte con el último valor) y naïve estacional (el mismo día de la semana anterior)."""
    return {"Naïve": ForecasterEquivalentDate(offset=1, n_offsets=1),
            "Naïve estacional": ForecasterEquivalentDate(offset=cte.periodo_estacional, n_offsets=1)}


# 5. Backtesting; en skforecast 0.27 ya no hace falta ajustar la diferenciación del cv
def backtesting_modelo(forecaster, datos, cv, **kwargs):
    """Backtesting univariante (serie objetivo) o multivariante (todas las series); kwargs van a skforecast (exog, interval…)."""
    if isinstance(forecaster, ForecasterDirectMultiVariate):
        _, pred = backtesting_forecaster_multiseries(forecaster=forecaster, series=datos, cv=cv,
                                                     metric="mean_absolute_error", n_jobs="auto",
                                                     verbose=False, show_progress=False, **kwargs)
        pred = pred.drop(columns="level")
    else:
        y = datos[cte.objetivo] if isinstance(datos, pd.DataFrame) else datos
        _, pred = backtesting_forecaster(forecaster=forecaster, y=y, cv=cv,
                                         metric="mean_absolute_error", n_jobs="auto",
                                         verbose=False, show_progress=False, **kwargs)
    return pred


def evaluar_validacion(candidatos, datos_train, cv=None, **kwargs):
    """Evalúa todos los modelos con el mismo procedimiento; devuelve la tabla de medidas y las predicciones."""
    # exog es común a todos los candidatos (los baselines la ignoran): si cada modelo lleva las suyas, una llamada por modelo
    cv = cv or crear_cv()
    y_train = datos_train[cte.objetivo] if isinstance(datos_train, pd.DataFrame) else datos_train
    resultados_cv, predicciones = {}, {}
    for nombre, forecaster in candidatos.items():
        inicio = time.perf_counter()
        pred = backtesting_modelo(forecaster, datos_train, cv, **kwargs)
        segundos = time.perf_counter() - inicio   # todo el backtesting (todos los reentrenamientos y predicciones)
        predicciones[nombre] = pred
        resultados_cv[nombre] = medidas_error(pred["y_true"], pred["pred"], y_train) | {"Tiempo (s)": segundos}
    return pd.DataFrame(resultados_cv).T, predicciones


def evaluar_horizonte(candidatos, datos_train, **kwargs):
    """MAE de cada paso del horizonte para varios modelos (un origen por día); devuelve la tabla y las predicciones."""
    errores_paso, predicciones = {}, {}
    for nombre, forecaster in candidatos.items():
        pred = backtesting_modelo(forecaster, datos_train, crear_cv_horizonte(), **kwargs)
        predicciones[nombre] = pred   # hacen falta para el sobreajuste y el test de Diebold-Mariano
        errores_paso[nombre] = errores_por_paso(pred)
    return pd.DataFrame(errores_paso), predicciones


# 6. Evaluación final
def evaluar_test(candidatos, datos, inicio_test=None, **kwargs):
    """Evaluación en test: solo una vez, con los modelos ya elegidos; datos es la serie completa (train + test).

    candidatos = {"nombre": forecaster}: conviene pasar también los baselines para ver si el modelo les sigue ganando.
    Si hay un multivariante, datos debe tener solo sus series (p. ej. datos[columnas_multi]): usa como serie cada
    columna que recibe, y los univariantes solo leen la columna objetivo.
    Se usa el mismo esquema que en evaluar_horizonte (un origen por día y reentrenando cada refit_por_paso orígenes),
    para que el error de test se pueda comparar con el de validación. Reentrenar dentro del test no es fuga:
    cada reentrenamiento solo usa días anteriores al origen, que en la práctica ya serían conocidos.
    """
    inicio_test = fecha(inicio_test, "inicio_test")
    cv_test = crear_cv_horizonte(inicio_validacion=inicio_test)
    y = datos[cte.objetivo] if isinstance(datos, pd.DataFrame) else datos
    y_train = y.loc[:inicio_test - un_dia]   # escala del MASE: solo con el train
    tabla, por_paso, predicciones = {}, {}, {}
    for nombre, forecaster in candidatos.items():
        pred = backtesting_modelo(forecaster, datos, cv_test, **kwargs)
        predicciones[nombre] = pred
        tabla[nombre] = medidas_error(pred["y_true"], pred["pred"], y_train)
        por_paso[nombre] = errores_por_paso(pred)
    return pd.DataFrame(tabla).T, pd.DataFrame(por_paso), predicciones


# 7. Resultados
def guardar_resultados(nombre, tabla, folds, pasos=None):
    """Guarda la tabla, el error de cada fold y, si se pasa, el error por paso en resultados/ para juntar luego todos los modelos."""
    cte.ruta_resultados.mkdir(exist_ok=True)
    tabla.to_csv(cte.ruta_resultados / f"{nombre}.csv")
    folds.to_csv(cte.ruta_resultados / f"{nombre}_folds.csv")
    if pasos is not None:   # una columna por modelo (la salida de evaluar_horizonte) para dibujar todas las curvas juntas
        pasos.to_csv(cte.ruta_resultados / f"{nombre}_pasos.csv")


def cargar_resultados():
    """Junta las tablas de todos los modelos guardados en resultados/ y las ordena por MAE."""
    archivos = [a for a in sorted(cte.ruta_resultados.glob("*.csv")) if not a.stem.endswith(("_folds", "_pasos"))]
    return pd.concat([pd.read_csv(a, index_col=0) for a in archivos]).sort_values("MAE")


def cargar_pasos():
    """Junta el error por paso de todos los modelos guardados (una columna por modelo) para dibujarlos en un solo gráfico."""
    archivos = sorted(cte.ruta_resultados.glob("*_pasos.csv"))
    return pd.concat([pd.read_csv(a, index_col=0) for a in archivos], axis=1)


# 8. Sobreajuste: error en el propio train frente al de validación
def _objetivo(datos):
    """La serie objetivo, tanto si datos es la Series como si es el DataFrame con todas las series."""
    return datos[cte.objetivo] if isinstance(datos, pd.DataFrame) else datos


def error_train_por_paso(forecaster, datos_train, exog=None):
    """MAE en MW de cada paso dentro del propio train; un recursivo solo tiene el paso 1."""
    if isinstance(forecaster, ForecasterEquivalentDate):
        raise ValueError("Los modelos de referencia no aprenden nada: no tienen error de entrenamiento")
    f = deepcopy(forecaster)   # no se toca el forecaster original
    y = _objetivo(datos_train)
    if isinstance(f, ForecasterDirectMultiVariate):
        f.fit(series=datos_train, exog=exog)
        X, y_modelo = f.create_train_X_y(series=datos_train, exog=exog)
        transformador = f.transformer_series_[f.level]   # el multivariante estandariza las series por defecto
    else:
        f.fit(y=y, exog=exog)
        X, y_modelo = f.create_train_X_y(y=y, exog=exog)
        transformador = f.transformer_y
    if isinstance(f, ForecasterRecursive):
        pasos = {1: (X, y_modelo, f.estimator)}   # un único estimador que predice t+1 con los valores reales anteriores
    else:
        pasos = {}
        for paso, estimador in f.estimators_.items():   # un estimador por paso, cada uno con sus filas
            X_paso, y_paso = f.filter_train_X_y_for_step(paso, X, y_modelo, remove_suffix=True)
            pasos[paso] = (X_paso, y_paso, estimador)
    # X e y salen transformados y diferenciados: se deshace todo para medir el error en MW, como en validación
    y_trans = y.to_numpy().reshape(-1, 1)
    if transformador is not None:
        y_trans = transformador.transform(y_trans)
    y_trans = pd.Series(y_trans.ravel(), index=y.index)
    if f.differentiation and not isinstance(f, ForecasterRecursive):
        return _error_train_directo_diferenciado(pasos, y, y_trans, transformador)
    errores = {}
    for paso, (X_paso, y_paso, estimador) in pasos.items():
        pred = estimador.predict(X_paso)
        if f.differentiation:   # predice el cambio respecto al día anterior (solo recursivos): se suma el valor real de ese día
            pred = y_trans.shift(1).loc[y_paso.index].to_numpy() + pred
        if transformador is not None:
            pred = transformador.inverse_transform(pred.reshape(-1, 1)).ravel()
        errores[int(paso)] = mean_absolute_error(y.loc[y_paso.index], pred)
    return pd.Series(errores, name="MAE train").rename_axis("Paso del horizonte")


def _error_train_directo_diferenciado(pasos, y, y_trans, transformador):
    """MAE de train de un directo con differentiation: cada paso predice un cambio y se acumulan, como hace skforecast al predecir."""
    # una fila por origen (último día conocido) y una columna por paso; el índice de y_paso es la fecha predicha
    cambios = pd.DataFrame({int(paso): pd.Series(estimador.predict(X_paso), index=y_paso.index - paso * un_dia)
                            for paso, (X_paso, y_paso, estimador) in pasos.items()})
    cambios = cambios.dropna()   # solo los orígenes con todos los pasos dentro del train
    # nivel en t+h = nivel en t + cambio de t+1 + … + cambio de t+h (en la escala transformada)
    niveles = cambios.cumsum(axis=1).add(y_trans.loc[cambios.index], axis=0)
    errores = {}
    for paso in niveles.columns:
        pred = niveles[paso].to_numpy()
        if transformador is not None:
            pred = transformador.inverse_transform(pred.reshape(-1, 1)).ravel()
        errores[paso] = mean_absolute_error(y.loc[niveles.index + paso * un_dia], pred)
    return pd.Series(errores, name="MAE train").rename_axis("Paso del horizonte")


def sobreajuste(forecaster, datos_train, pred_horizonte=None, exog=None):
    """MAE de train y de validación de cada paso; validación mucho peor que train indica sobreajuste."""
    train = error_train_por_paso(forecaster, datos_train, exog=exog)
    if pred_horizonte is None:   # mejor pasar las predicciones de evaluar_horizonte para no repetir el backtesting
        pred_horizonte = backtesting_modelo(forecaster, datos_train, crear_cv_horizonte(), exog=exog)
    # se compara paso a paso: el error de train de un recursivo es a un paso y solo se compara con el paso 1
    validacion = errores_por_paso(pred_horizonte).loc[train.index].rename("MAE validación")
    tabla = pd.concat([train, validacion], axis=1)
    tabla["validación / train"] = tabla["MAE validación"] / tabla["MAE train"]
    return tabla


def curva_validacion(forecaster, datos_train, parametro, valores, exog=None):
    """MAE de train y de validación al mover un hiperparámetro del estimador (media de los pasos comparables)."""
    filas = {}
    for valor in valores:
        f = deepcopy(forecaster)
        f.set_params({parametro: valor})   # cambia el hiperparámetro del estimador, el resto se queda igual
        tabla = sobreajuste(f, datos_train, exog=exog)
        filas[valor] = tabla[["MAE train", "MAE validación"]].mean()
    return pd.DataFrame(filas).T.rename_axis(parametro)


# 9. Tests estadísticos entre modelos
def wilcoxon_pares(folds, metrica="MAE"):
    """Test de Wilcoxon emparejado por fold entre cada par de modelos, con los p-valores corregidos por Holm."""
    filas = []
    for a, b in combinations(folds, 2):
        error_a, error_b = folds[a][metrica], folds[b][metrica]
        if not error_a.index.equals(error_b.index):   # solo se pueden emparejar si los dos usan los mismos folds
            raise ValueError(f"{a} y {b} no tienen los mismos folds")
        resultado = stats.wilcoxon(error_a, error_b)
        filas.append({"Modelo A": a, "Modelo B": b, f"Mediana de {metrica} A - B": (error_a - error_b).median(),
                      "Estadístico": resultado.statistic, "p": resultado.pvalue})
    tabla = pd.DataFrame(filas)
    tabla["p (Holm)"] = multipletests(tabla["p"], method="holm")[1]   # corrige por hacer muchas comparaciones a la vez
    return tabla


def diebold_mariano(pred_a, pred_b, paso):
    """Test de Diebold-Mariano con la corrección de Harvey-Leybourne-Newbold para un paso del horizonte."""
    a, b = pred_a[pred_a["step"] == paso], pred_b[pred_b["step"] == paso]
    comunes = a.index.intersection(b.index)   # mismas fechas predichas a `paso` días vista
    # d < 0 en un día: A se equivoca menos que B ese día
    d = ((a.loc[comunes, "y_true"] - a.loc[comunes, "pred"]).abs()
         - (b.loc[comunes, "y_true"] - b.loc[comunes, "pred"]).abs()).to_numpy()
    n, media = len(d), d.mean()
    centrada = d - media
    # varianza HAC: autocovarianzas hasta el retardo paso-1, porque los errores de orígenes seguidos se solapan
    autocov = [np.sum(centrada[k:] * centrada[:n - k]) / n for k in range(paso)]
    varianza = autocov[0] + 2 * sum(autocov[1:])
    if varianza <= 0:
        return np.nan, np.nan
    dm = media / np.sqrt(varianza / n)
    dm *= np.sqrt((n + 1 - 2 * paso + paso * (paso - 1) / n) / n)   # corrección para muestras pequeñas
    return dm, 2 * stats.t.sf(abs(dm), df=n - 1)   # p-valor bilateral con una t de n-1 grados de libertad


def diebold_mariano_por_paso(pred_a, pred_b):
    """Diebold-Mariano en cada paso del horizonte (predicciones de evaluar_horizonte); estadístico < 0 = A mejor."""
    filas = {paso: dict(zip(["Estadístico", "p"], diebold_mariano(pred_a, pred_b, paso)))
             for paso in sorted(pred_a["step"].unique())}
    return pd.DataFrame(filas).T.rename_axis("Paso del horizonte")


# 10. Error por tipo de día
def festivos(anios):
    """Festivos nacionales de España.

    Limitación: no incluye los autonómicos, los locales ni los nacionales que caen en domingo (holidays los omite).
    """
    return pd.to_datetime(list(holidays.Spain(years=anios).keys()))


def anotar_calendario(predicciones):
    """Añade a las predicciones el día de la semana (0 = lunes), el mes y si el día es festivo nacional."""
    p = predicciones.copy()
    p["dia_semana"] = p.index.dayofweek
    p["mes"] = p.index.month
    p["festivo"] = p.index.isin(festivos(sorted(set(p.index.year))))
    return p


def error_por_grupo(predicciones, grupo):
    """MAE y número de predicciones por tipo de día ("dia_semana", "mes" o "festivo").

    Para el día de la semana, usar las predicciones de un origen por día (evaluar_horizonte): los folds semanales
    de crear_cv() empiezan en sábado, así que cada día de la semana cae siempre en el mismo paso (el sábado en t+1,
    el viernes en t+7) y su error se mezclaría con el del paso del horizonte.
    """
    p = anotar_calendario(predicciones)
    p["error_abs"] = (p["y_true"] - p["pred"]).abs()
    # con un origen por día cada fecha se predice varias veces (una por paso): entonces se separa también por paso
    columnas = [grupo, "step"] if p.index.duplicated().any() else [grupo]
    return p.groupby(columnas)["error_abs"].agg(MAE="mean", n="size")


# 11. Intervalos calibrados con residuos fuera de la muestra
def intervalos_calibrados(forecaster, datos_train, corte, exog=None, interval=(0.025, 0.975),
                          metodo="conformal", n_boot=250):
    """Calibra los intervalos con los residuos de validación anteriores a `corte` y devuelve las predicciones desde `corte`."""
    corte = pd.Timestamp(corte)
    antes = datos_train.loc[:corte - un_dia]
    exog_antes = None if exog is None else exog.loc[:corte - un_dia]
    # 1) residuos fuera de la muestra: backtesting de la parte de la validación anterior al corte
    calibracion = backtesting_modelo(forecaster, antes, crear_cv(), exog=exog_antes)
    # 2) modelo entrenado hasta el corte que guarda esos residuos
    f = deepcopy(forecaster)
    if isinstance(f, ForecasterDirectMultiVariate):
        f.fit(series=antes, exog=exog_antes)
        f.set_out_sample_residuals(y_true={f.level: calibracion["y_true"]}, y_pred={f.level: calibracion["pred"]})
    else:
        f.fit(y=_objetivo(antes), exog=exog_antes)
        f.set_out_sample_residuals(y_true=calibracion["y_true"], y_pred=calibracion["pred"])
    # 3) se mide después del corte, con días que no se han usado para calibrar (si no, la cobertura sale optimista)
    cv = TimeSeriesFold(steps=cte.horizonte, initial_train_size=corte - un_dia, refit=False,
                        fixed_train_size=False, gap=0, allow_incomplete_fold=True, verbose=False)
    return backtesting_modelo(f, datos_train, cv, exog=exog, interval=list(interval), interval_method=metodo,
                              use_in_sample_residuals=False, n_boot=n_boot)
