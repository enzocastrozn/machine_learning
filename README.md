# Machine Learning · Prácticas

Máster en Inteligencia Artificial · Universidad de Murcia · Curso 2026/2027

| Autores | GitHub |
|---|---|
| Enzo Castro | [enzocastrozn](https://github.com/enzocastrozn) |
| Rodrigo Martínez Jiménez | [Rodri17013](https://github.com/Rodri17013) |
| Pablo Sánchez Mérida | [pablo-sanchez](https://github.com/pablo-sanchez) |

Este repositorio reúne las prácticas de la asignatura. Cada práctica es un proyecto autocontenido en su propia carpeta, con su README, sus datos, su documentación, su registro de uso de IA y **su propio entorno de Python**.

| Práctica | Carpeta | Problema | Estado |
|---|---|---|---|
| 1 | [`practica1_riesgo_cardiovascular/`](practica1_riesgo_cardiovascular/README.md) | Clasificación multiclase del riesgo cardiovascular | Entregada el 15 de noviembre de 2026 |
| 2 | [`practica2_demanda_electrica/`](practica2_demanda_electrica/README.md) | Predicción de la demanda eléctrica diaria a 7 días (series temporales) | En curso, entrega el 13 de diciembre de 2026 |

El estado entregado de la práctica 1, antes de pasarla a su carpeta, está en la etiqueta [`entrega-practica1`](https://github.com/enzocastrozn/machine_learning/tree/entrega-practica1).

## Índice

- [Estructura del repositorio](#estructura-del-repositorio)
- [Por qué un entorno por práctica](#por-qué-un-entorno-por-práctica)
- [Guía para el equipo](#guía-para-el-equipo)
  - [Instalar uv](#instalar-uv)
  - [Preparar una práctica](#preparar-una-práctica)
  - [Windows y Linux / WSL: qué cambia](#windows-y-linux--wsl-qué-cambia)
  - [Ramas y sincronización](#ramas-y-sincronización)
  - [Añadir o quitar librerías](#añadir-o-quitar-librerías)
  - [Archivos del entorno](#archivos-del-entorno)
- [Registro de uso de IA](#registro-de-uso-de-ia)
- [Solución de problemas](#solución-de-problemas)

## Estructura del repositorio

```text
machine_learning/
├── practica1_riesgo_cardiovascular/     # Práctica 1: proyecto completo, con su README y su entorno
├── practica2_demanda_electrica/         # Práctica 2: proyecto completo, con su README y su entorno
├── .claude/settings.json                # Hook del registro de IA si se abre la raíz (escribe en la práctica en curso)
├── .gitattributes                       # Saltos de línea comunes en todos los sistemas
├── .gitignore                           # Exclusiones comunes de Python
├── AGENTS.md                            # Reglas comunes para agentes de IA
└── README.md                            # Este archivo
```

La raíz solo tiene lo común. Todo lo que depende de una práctica (datos, código, entorno, documentación y registro de IA) está dentro de su carpeta.

## Por qué un entorno por práctica

Las prácticas necesitan versiones de librerías incompatibles entre sí: la práctica 1 usa pandas 3.1, y skforecast, que usa la práctica 2, exige pandas < 3. Por eso cada carpeta tiene sus propios `pyproject.toml`, `uv.lock`, `requirements.txt` y `.python-version`, y crea su propio `.venv`. No hay ningún entorno en la raíz.

## Guía para el equipo

Usamos [uv](https://docs.astral.sh/uv/), el gestor de proyectos y paquetes de Python de Astral. Instala la versión de Python indicada, crea el entorno y deja a todo el grupo con las mismas versiones exactas de cada librería, en cualquier sistema.

**Todo el grupo trabaja con Python 3.12.** Las reglas básicas son:

- **Los comandos de uv se ejecutan siempre dentro de la carpeta de la práctica,** nunca en la raíz.
- Usa `uv add` para las librerías, nunca `pip install`.
- Ejecuta `uv sync` después de cada `git pull`.

### Instalar uv

**Windows (PowerShell):**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

**Linux o WSL:**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
source ~/.bashrc
```

Después comprueba la instalación y actualízala. Si instalaste uv con otro método, como `winget`, actualízalo con ese mismo método.

```bash
uv --version
uv self update
```

En WSL hay que instalarlo aparte: el uv de Windows no sirve dentro de Linux.

### Preparar una práctica

```bash
git clone https://github.com/enzocastrozn/machine_learning.git
cd machine_learning/practica2_demanda_electrica    # o practica1_riesgo_cardiovascular
uv sync
```

`uv sync` descarga Python 3.12 si hace falta, crea el `.venv` de esa carpeta e instala las versiones de su `uv.lock`. No ejecutes `uv init`: los proyectos ya están creados.

**Abre en VS Code y en Claude Code la carpeta de la práctica en la que trabajas,** no la raíz del repositorio. Así:

- el kernel de los notebooks es el `.venv` de esa práctica (**Select Kernel → Python Environments → `.venv`**);
- el registro de IA se guarda en esa práctica (ver [Registro de uso de IA](#registro-de-uso-de-ia));
- se aplican las instrucciones para agentes de esa práctica.

Si VS Code pregunta por el repositorio git de la carpeta superior, acepta.

### Windows y Linux / WSL: qué cambia

Los comandos de uv son iguales en todos los sistemas. Solo cambia lo siguiente:

| | Windows (PowerShell) | Linux / WSL (Bash) |
|---|---|---|
| Activar el entorno | `.venv\Scripts\Activate.ps1` | `source .venv/bin/activate` |
| Desactivar el entorno | `deactivate` | `deactivate` |
| Borrar el entorno | `Remove-Item -Recurse -Force .venv` | `rm -rf .venv` |

No hace falta activar el entorno si antepones `uv run`, por ejemplo `uv run python script.py`.

**Si trabajas en WSL:**

1. Clona el repositorio dentro de Linux (por ejemplo, en `~/proyectos/`), no en `/mnt/c/...`: es mucho más rápido.
2. No compartas los `.venv` entre Windows y WSL, porque cada `uv sync` rompería el entorno del otro sistema. Si usas los dos, ten un clon en cada uno.
3. Configura git también en WSL, con el correo de tu cuenta de GitHub. Si no, tus commits no aparecerán como tuyos, y el profesorado audita el historial de cada miembro:

   ```bash
   git config --global user.name "Tu nombre"
   git config --global user.email "correo-de-tu-cuenta-de-github"
   ```

4. Abre la carpeta de la práctica en VS Code con `code .` desde la terminal de WSL, con la extensión WSL instalada.

### Ramas y sincronización

Cada tarea va en su rama, con el prefijo de la práctica (`p1/` o `p2/`), y llega a `main` con un *pull request*:

```bash
# Antes de empezar
git switch main
git pull
cd practica2_demanda_electrica
uv sync

# Una rama por tarea
git switch -c p2/nombre/tema

# Durante el trabajo: commits pequeños y descriptivos, desde tu cuenta
git add <archivos>
git commit -m "Añade el análisis de valores nulos"
git push -u origin p2/nombre/tema
```

Para traer a tu rama lo que hayan subido los demás:

```bash
git switch main
git pull
git switch p2/nombre/tema
git merge main
uv sync          # dentro de la carpeta de la práctica
```

**Haz `uv sync` después de cada `pull` o `merge`,** y reinicia el kernel del notebook si han cambiado las librerías. El historial de una sola práctica se ve con `git log -- practica2_demanda_electrica/`.

#### Conflicto en `uv.lock`

Ocurre si dos personas añaden librerías a la vez en la misma práctica. No lo arregles a mano. Dentro de la carpeta de la práctica, resuelve primero el conflicto de `pyproject.toml`, conservando las librerías de ambos, y después regenera el resto:

```bash
git checkout --theirs uv.lock
uv lock
uv export --format requirements-txt --no-hashes --no-dev -o requirements.txt
git add pyproject.toml uv.lock requirements.txt
git commit
```

### Añadir o quitar librerías

Dentro de la carpeta de la práctica:

```bash
uv add lightgbm      # O bien: uv remove lightgbm
uv export --format requirements-txt --no-hashes --no-dev -o requirements.txt
git add pyproject.toml uv.lock requirements.txt
git commit -m "Añade lightgbm para los modelos de boosting"
```

Sube siempre esos tres archivos juntos. `requirements.txt` es obligatorio en la entrega, y es lo que usa quien no tiene uv.

No uses `pip install` ni `uv pip install`: la librería no quedaría registrada, tus compañeros no la tendrían y el siguiente `uv sync` la desinstalaría.

### Archivos del entorno

Cada práctica tiene los suyos:

| Archivo | Qué es | ¿Se sube a git? |
|---|---|---|
| `pyproject.toml` | Versión de Python admitida y librerías que pide el proyecto | **Sí** |
| `uv.lock` | Versiones exactas de todos los paquetes, para todos los sistemas. No se edita a mano | **Sí** |
| `.python-version` | Versión de Python con la que uv crea `.venv` | **Sí** |
| `requirements.txt` | Las mismas versiones, para instalar con pip. Se genera con `uv export` | **Sí** |
| `.venv/` | El entorno instalado. Se puede borrar y recrear con `uv sync` | **No** |

## Registro de uso de IA

Las prácticas exigen declarar los prompts, las herramientas y un análisis crítico de las respuestas. Cada práctica tiene su propio registro por persona, en `docs/ia/registro_ia_<persona>.md` dentro de su carpeta:

| Si se abre en Claude Code… | Los prompts se guardan en |
|---|---|
| `practica1_riesgo_cardiovascular/` | `practica1_riesgo_cardiovascular/docs/ia/` |
| `practica2_demanda_electrica/` | `practica2_demanda_electrica/docs/ia/` |
| La raíz del repositorio | La práctica en curso (ahora, `practica2_demanda_electrica/docs/ia/`) |

- **Con Claude Code,** se rellena solo mediante un hook (`.claude/settings.json` de la carpeta abierta). La primera vez hay que aceptar la confianza en el proyecto.
- **Con GitHub Copilot en modo agente,** lo rellena el agente siguiendo el `AGENTS.md` de la práctica.
- **En chats web o en modo pregunta,** se copia a mano.

Los detalles y la plantilla están en la guía del registro de cada práctica (`docs/ia/GUIA_REGISTRO_IA.md`). Cuando empiece una práctica nueva, hay que cambiar en `.claude/settings.json` de la raíz la carpeta a la que apunta el hook.

## Solución de problemas

| Problema | Causa probable | Solución |
|---|---|---|
| `uv` no se reconoce | La terminal se abrió antes de instalarlo | Abre otra terminal y reinicia VS Code |
| `No pyproject.toml found` | Se ha ejecutado uv en la raíz | Entra en la carpeta de la práctica |
| `ModuleNotFoundError` tras un `git pull` | Alguien ha añadido una librería | Ejecuta `uv sync` en la carpeta de la práctica y reinicia el kernel |
| Un compañero no tiene una librería que tú sí | Se instaló con `pip` o `uv pip install` | Añádela con `uv add` y sube los tres archivos |
| `uv sync --locked` falla | `uv.lock` no coincide con `pyproject.toml` | Ejecuta `uv lock` y sube el resultado |
| Aviso de uv sobre `VIRTUAL_ENV` | Hay otro entorno activo, por ejemplo de conda | Es inofensivo. Para quitarlo, desactiva ese entorno |
| `Activate.ps1 cannot be loaded` | Política de ejecución de PowerShell | Usa `uv run` o ejecuta `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| El notebook usa otro Python | Kernel equivocado o carpeta raíz equivocada | Abre la carpeta de la práctica y elige **Select Kernel → `.venv`** |
| Los prompts acaban en el registro de otra práctica | Claude Code se abrió en otra carpeta | Abre la carpeta de la práctica en la que trabajas |
| En WSL, el `.venv` se rompe al usar Windows | Los dos sistemas comparten carpeta | Ten un clon en cada sistema |
| Tus commits de WSL no salen en tu perfil | git en WSL no tiene tu correo de GitHub | Configura `user.email` dentro de WSL |
| Algo sigue fallando en el entorno | `.venv` en mal estado | Borra el `.venv` de la práctica y ejecuta `uv sync` |
