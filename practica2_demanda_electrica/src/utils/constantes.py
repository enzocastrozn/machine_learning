"""Decisiones comunes de la práctica 2. Todos los notebooks las leen de aquí para que los resultados sean comparables."""
from pathlib import Path

semilla = 42                     # única semilla del proyecto (modelos con azar)
horizonte = 7                    # se predicen los días t+1 … t+7 (enunciado, apartado 3)
frecuencia = "D"                 # la serie objetivo es diaria
zona_horaria = "Europe/Madrid"   # hora peninsular, la de los datos de REE
objetivo = "demanda_real"        # columna que se predice

# Decididas en grupo (justificación en docs/evolucion_planteamiento.md, sección 3)
inicio_test = "2023-01-01"       # primer día del conjunto de test: todo 2023
inicio_validacion = "2022-01-01" # primer día que se predice en el backtesting: el primer entrenamiento es 2021

# Esquema de evaluación común (lo usan las funciones de src/utils/evaluacion.py)
periodo_estacional = 7           # m del naïve estacional y del MASE: ciclo semanal (confirmado con la ACF en eda.ipynb)
refit = True                     # el backtesting reentrena el modelo en cada fold, solo con datos anteriores al fold
ventana_fija = False             # False: ventana expansiva (cada fold entrena con toda la historia anterior)
refit_por_paso = 7               # error por paso (un origen por día): se reentrena cada 7 orígenes para abaratarlo

raiz = Path(__file__).resolve().parents[2]          # carpeta practica2_demanda_electrica
ruta_horario = raiz / "data" / "ree_horario.csv"
ruta_diario = raiz / "data" / "ree_generacion_diaria.csv"
ruta_resultados = raiz / "resultados"
