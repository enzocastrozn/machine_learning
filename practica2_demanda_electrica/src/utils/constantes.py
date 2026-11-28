"""Decisiones comunes de la práctica 2. Todos los notebooks las leen de aquí para que los resultados sean comparables."""
from pathlib import Path

semilla = 42                     # única semilla del proyecto (modelos con azar)
horizonte = 7                    # se predicen los días t+1 … t+7 (enunciado, apartado 3)
frecuencia = "D"                 # la serie objetivo es diaria
zona_horaria = "Europe/Madrid"   # hora peninsular, la de los datos de REE

# Por decidir en grupo, y justificar en docs/evolucion_planteamiento.md (fechas "AAAA-MM-DD"):
inicio_test = None               # primer día del conjunto de test
inicio_validacion = None         # primer día que se predice en el backtesting

raiz = Path(__file__).resolve().parents[2]          # carpeta practica2_demanda_electrica
ruta_horario = raiz / "data" / "ree_horario.csv"
ruta_diario = raiz / "data" / "ree_generacion_diaria.csv"
ruta_resultados = raiz / "resultados"
