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

## Decisiones pendientes

- Qué es la demanda diaria y cómo se agrega cada variable de horas a días.
- En qué momento se predice (el día t) y qué variables existen en ese momento para t+1 … t+7.
- Corte del test y esquema de *backtesting* comunes para todos los modelos.
- Métricas y reparto de modelos.

## Opciones consideradas y descartadas

| Opción | ¿Aplicada? | Por qué | Dónde se ve |
|---|---|---|---|
| Dejar la práctica 1 en la raíz y la 2 en una subcarpeta | No | Mezcla en la raíz lo común con lo de una práctica, y el profesor prefiere una carpeta por práctica | Sección 2 |
| Un único entorno para las dos prácticas (*workspace* de uv con un solo `uv.lock`) | No | skforecast exige pandas < 3, y la práctica 1 usa pandas 3.1: no caben en el mismo lock | Sección 1 |
| Un único registro de IA para todo el repositorio | No | Cada práctica entrega su propio informe de uso de IA | Sección 2 |
