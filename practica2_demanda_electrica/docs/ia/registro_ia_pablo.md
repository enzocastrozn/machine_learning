# Registro de uso de IA · Pablo (práctica 2)

Cómo funciona este registro: [GUIA_REGISTRO_IA.md](GUIA_REGISTRO_IA.md).

## Herramientas empleadas

| Herramienta | Modelo | Entorno |
|---|---|---|
| Claude Code | claude-opus-5-5 | Extensión de VS Code en Windows 11 |

## Prompts

## 2026-11-27 18:33:56 +0100 · Claude Code

- **Captura:** automática (hook)
- **Sesión:** 842eb649

**Prompt literal**

````text
Quiero que me ayudes a reorganizar este repo de forma que tenga en una carpeta todos los archivos de la práctica 1 y por otro lado en otra carpeta todo lo de la práctica 2. De forma que el registro de IA capture de forma automática los prompts literales cuando esté en la carpeta correspondiente. Los de la práctica 1 en su carpeta correspondiente y los de la 2 idem. Y de forma que podamos tener distintos entornos según el caso, el registro de IA que te haga ahora debe ir al archivo de la nueva práctica 
````


**Modelo:** claude-opus-5-5 (versión de la herramienta: 2.1.332)

**Respuesta final**

````markdown
La reorganización está hecha, sin commits. Cada práctica tiene su carpeta, su entorno y su registro de IA. Los prompts de esta conversación ya están en el registro de la práctica 2.

## Estructura

```text
machine_learning/
├── README.md · AGENTS.md          # genéricos: tabla de prácticas, guía de uv y git, reglas comunes
├── .claude/settings.json          # hook: si se abre la raíz, registra en la práctica en curso (la 2)
├── .gitignore · .gitattributes
├── practica1_riesgo_cardiovascular/   # la P1 tal cual, con su README, AGENTS, hook, pyproject, uv.lock…
└── practica2_demanda_electrica/       # la P2, con su README, AGENTS, hook y su propio entorno
```

- **Práctica 1:** la he movido con `git mv`: 89 archivos renombrados y ninguna línea cambiada. Después he corregido aparte solo lo que la mudanza hacía incorrecto: el `cd` y la carpeta que hay que abrir en su README, una nota sobre la etiqueta `entrega-practica1`, una línea de su `AGENTS.md` y otra de su guía del registro. Sus rutas internas siguen funcionando, porque `parents[2]` y `../data` se han movido con el resto.
- **Entornos:** cada práctica tiene el suyo y no hay entorno en la raíz. `uv lock --check` pasa en las dos carpetas: pandas 3.1.0 en la P1 y 2.3.3 en la P2.
- **Registro de IA:** he probado los tres casos con una persona ficticia y después he borrado esos archivos de prueba:

  | Carpeta abierta | Dónde se guarda |
  |---|---|
  | `practica1_riesgo_cardiovascular/` | `practica1_riesgo_cardiovascular/docs/ia/` |
  | `practica2_demanda_electrica/` | `practica2_demanda_electrica/docs/ia/` |
  | La raíz | `practica2_demanda_electrica/docs/ia/` (la práctica en curso) |

- **Tus tres prompts de hoy:** el hook los había escrito en el registro de la P1. Los he pasado al de la P2, y el de la P1 vuelve a ser idéntico byte a byte al de HEAD, igual que los de Enzo y Rodrigo.
- **Otros cambios:** he actualizado los textos de la P2 que decían que la P1 estaba en la raíz. En `docs/evolucion_planteamiento.md` he añadido la decisión y tres opciones descartadas. También he ajustado tus `CLAUDE.md` personales: uno genérico en la raíz y uno en cada práctica. Siguen ignorados por git.

## Cuatro cosas que tienes que hacer tú

1. **Comprueba que esta respuesta aparece al final de `practica2_demanda_electrica/docs/ia/registro_ia_pablo.md`.** El hook de cierre de este turno puede seguir buscando el script en la raíz, si Claude Code cargó los hooks al arrancar. Si no aparece, avísame.
2. **El `.venv` de la raíz se ha quedado huérfano.** Bórralo y ejecuta `uv sync` dentro de `practica1_riesgo_cardiovascular/` si vas a usar la P1.
3. **La etiqueta `entrega-practica1` existe en local, pero no está en GitHub.** Según tu plan, súbela antes del *merge* con `git push origin entrega-practica1`. Los README la enlazan.
4. **Enzo y Rodrigo deberían aprobar el PR,** porque se mueve su trabajo. Después, cada uno tiene que abrir VS Code y Claude Code en la carpeta de su práctica.
````

**Análisis crítico:** _pendiente (qué se aceptó, qué se rechazó y cómo se corrigió)_

Compruebo que los cambios están correctamente estructurados y los subo.

---