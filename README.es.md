# superforge-skill

[English](./README.md) · [日本語](./README.ja.md) · [简体中文](./README.zh-CN.md) · **Español** · [한국어](./README.ko.md)

**Sitio web:** [superforge-skill-docs.vercel.app](https://superforge-skill-docs.vercel.app)

**Una sola puerta de entrada para crear un producto. Describe el resultado y la IA elige la ruta mínima entre estrategia, diseño, implementación, pruebas y publicación.**

<!-- superforge-contract: phase-once auto-route follow-up -->

<p align="center">
  <img src="./assets/superforge-map.es.svg" alt="Superforge inicia una fase, enruta el trabajo y acepta ajustes posteriores en lenguaje normal" width="100%">
</p>

## Uso habitual

Al comenzar una fase importante, escribe `superforge` una sola vez y explica el resultado:

```text
superforge — Rediseña el onboarding para que una persona nueva pueda publicar en tres minutos.
```

No necesitas conocer los nombres de las skills especializadas. El router lee la petición y el proyecto, clasifica el tamaño del trabajo y elige la especialidad principal. Solo añade otra cuando existe una dependencia real.

Tampoco necesitas saber qué biblioteca hace posible una experiencia. Describe el resultado: en una fase importante de UI con la técnica aún abierta, Superforge revisa la base existente, consulta una vez las opciones actuales en fuentes oficiales, explica la elección y la implementa. Si la plataforma nativa es la mejor respuesta, no añade dependencias.

Después, continúa con instrucciones normales:

```text
Mantén las condiciones anteriores. Aclara el estado vacío y luego enséñame una vista previa.
```

No repitas `superforge` mientras el objetivo y la fase sigan siendo los mismos. Vuelve a usarlo al empezar otra función, una revisión de lanzamiento u otra fase sustancial.

## Tres modos opcionales

`superforge` sin más suele bastar. Estos modos indican la fase; no son nombres de especialistas:

| Modo | Para qué sirve | Comportamiento normal |
|---|---|---|
| `superforge quick` | una corrección acotada | se resuelve en línea, sin orquestación ni registro por defecto |
| `superforge build` | una función o cambio en varios archivos | planificar, elegir una especialidad principal, implementar y verificar |
| `superforge ship` | preparación para publicar | verificar las pruebas y después aplicar una puerta de lanzamiento independiente |

## Small, Medium y Large

| Tamaño | Alcance típico | Ruta |
|---|---|---|
| **Small** | un problema, normalmente 1–3 archivos | resolver en línea; no cargar otra skill si no hace falta |
| **Medium** | un flujo de UI, una investigación o un cambio coordinado | cargar una especialidad principal |
| **Large** | una función nueva, un rediseño amplio, seguridad o lanzamiento | secuenciar solo las especialidades necesarias y verificar antes de terminar |

Es un **Thin Router**: no carga toda la suite en cada petición.

<p align="center">
  <img src="./assets/superforge-models.es.svg" alt="Superforge carga solo el contexto necesario para el tamaño y la fase actuales" width="100%">
</p>

## Quince rutas especializadas

`superforge` es la recepción. Puede dirigir el trabajo a:

| Fase | Especialidad | Responsabilidad |
|---|---|---|
| Pensar | [`superforge-brain`](./skills/superforge-brain/README.md) | explorar y evaluar ideas de producto |
| Pensar | [`superforge-biz`](./skills/superforge-biz/README.md) | mercado, precios, modelo de negocio y valor |
| Pensar | [`superforge-brand`](./skills/superforge-brand/README.md) | dirección de marca, voz y sistema visual |
| Pensar | [`superforge-story`](./skills/superforge-story/README.md) | guiones de vídeo, artículos y textos de landing que detienen, retienen y se comparten |
| Pensar | [`superforge-roast`](./skills/superforge-roast/README.md) | descubrir debilidades antes que los usuarios |
| Construir | [`superforge-dev`](./skills/superforge-dev/README.md) | planificar e implementar funciones con varios componentes |
| Construir | [`superforge-ui`](./skills/superforge-ui/README.md) | diseñar y construir interfaces Web, iOS y Android |
| Construir | [`superforge-scroll`](./skills/superforge-scroll/README.md) | experiencias cinematográficas controladas por scroll |
| Probar | [`superforge-a11y`](./skills/superforge-a11y/README.md) | accesibilidad WCAG, tecnologías de apoyo y plataformas |
| Probar | [`superforge-test`](./skills/superforge-test/README.md) | elegir e implementar pruebas útiles |
| Probar | [`superforge-debug`](./skills/superforge-debug/README.md) | depuración desde la causa raíz y memoria de fallos |
| Probar | [`superforge-secure`](./skills/superforge-secure/README.md) | revisión práctica de seguridad para equipos pequeños |
| Probar | [`superforge-verify`](./skills/superforge-verify/README.md) | exigir pruebas antes de afirmar que algo está terminado |
| Publicar | [`superforge-ship`](./skills/superforge-ship/README.md) | decidir si el producto puede publicarse |
| Continuar | [`superforge-handoff`](./skills/superforge-handoff/README.md) | pasar el trabajo a otra herramienta o agente, con push incluido |

Las personas expertas pueden invocar una especialidad directamente, pero no es obligatorio.

## Por qué reduce contexto

El ahorro procede de la estructura, no de una promesa sobre el precio de un proveedor:

- normalmente solo están visibles los metadatos breves de cada skill;
- el router de 100 líneas se carga al comenzar una fase;
- el trabajo Small se resuelve en línea;
- el trabajo Medium carga una sola especialidad principal;
- el trabajo Large carga especialidades en secuencia, no todas a la vez;
- los ajustes de la misma fase reutilizan el contexto activo;
- la guía específica de modelos se consulta solo al delegar de verdad;
- el estado duradero y los registros se escriben únicamente cuando tendrán valor posterior.

La facturación real depende de la herramienta, el modelo, la caché y la tarea. Las pruebas medibles del diseño están en el [caso de estudio](./PORTFOLIO_CASE_STUDY.md) (resumen en inglés; [versión completa en japonés](./PORTFOLIO_CASE_STUDY.ja.md)).

## Pruebas, publicación y memoria

Superforge separa el trabajo, la prueba y la autorización para publicar. `superforge-verify` comprueba evidencias actuales antes de decir «terminado». `superforge-ship` aplica después una puerta independiente de lanzamiento.

Solo guarda estado cuando una decisión debe sobrevivir a la conversación. El registro se reserva para correcciones, fallos y publicaciones; una modificación pequeña no genera documentación ceremonial.

## Instalación

Elige la fila que corresponde a donde trabajas. Todas las rutas instalan los mismos archivos.

| Usas | Ruta más rápida |
|---|---|
| Claude Code | Plugin: la suite completa o una sola skill |
| Codex, Cursor, Gemini CLI, OpenCode y otros agentes | `npx skills add` |
| Claude.ai (navegador, escritorio, móvil) | Descarga un ZIP de Releases y súbelo |
| Un equipo u organización | Ajustes del proyecto (Claude Code) o skills de organización (Claude.ai) |
| Sin gestor de paquetes o sin conexión | `git clone` + `install.sh` |

### Plugin de Claude Code (recomendado)

```text
/plugin marketplace add takaoumehara/superforge-skill
/plugin install superforge-skills@superforge
```

Instala el router, las quince especialidades y los workflows dinámicos opcionales. Para instalar **una sola especialidad** —por ejemplo, solo la skill de historias— instálala por su nombre:

```text
/plugin install superforge-story@superforge
```

Cada especialidad aparece en el mismo marketplace con su propio nombre (`superforge-brain`, `superforge-ui`, …). Instala la suite o skills sueltas, no ambas, o la misma skill aparecerá dos veces.

Desde una terminal o un script, sin abrir una sesión:

```bash
claude plugin marketplace add takaoumehara/superforge-skill
claude plugin install superforge-skills@superforge --scope user
claude plugin update superforge-skills@superforge
```

**Para un equipo**, añade esto al `.claude/settings.json` del proyecto. Cada miembro verá el marketplace al confiar en la carpeta y ejecutará una vez `claude plugin install superforge-skills@superforge --scope project`.

```json
{
  "extraKnownMarketplaces": {
    "superforge": { "source": { "source": "github", "repo": "takaoumehara/superforge-skill" } }
  },
  "enabledPlugins": { "superforge-skills@superforge": true }
}
```

### Cualquier agente — `npx skills`

La CLI abierta [`skills`](https://github.com/vercel-labs/skills) instala Agent Skills en Claude Code, Codex, Cursor, Gemini CLI, OpenCode y decenas más. Requiere Node.js 22.20 o posterior.

```bash
npx skills add takaoumehara/superforge-skill
npx skills add takaoumehara/superforge-skill --skill superforge-story -g
npx skills update
```

### Claude.ai — descargar y subir

1. Descarga un ZIP de la [última versión](https://github.com/takaoumehara/superforge-skill/releases/latest):
   - [`superforge-claude-web.zip`](https://github.com/takaoumehara/superforge-skill/releases/latest/download/superforge-claude-web.zip): el router y las quince guías como una sola skill;
   - o una skill suelta, por ejemplo [`superforge-story.zip`](https://github.com/takaoumehara/superforge-skill/releases/latest/download/superforge-story.zip).
2. Si Skills no aparece, activa **Code execution and file creation** en **Settings → Capabilities**.
3. Abre **Customize → Skills**, elige **+ → Create skill → Upload a skill** y selecciona el ZIP.

**Para una organización**, un propietario puede subir el mismo ZIP en los ajustes de skills de la organización para que todos los miembros lo reciban. Claude.ai no ejecuta los workflows dinámicos de Claude Code; el paquete usa los procedimientos escritos de respaldo.

Para generar los ZIP tú mismo: `python3 scripts/package_skills.py --claude-web` (un paquete) o `python3 scripts/package_skills.py` (un ZIP por skill).

### API de Claude

Sube una carpeta de skill a tu workspace con la [Skills API](https://platform.claude.com/docs/en/build-with-claude/skills-guide) (`POST /v1/skills`) y adjúntala a las solicitudes. Cada carpeta `skills/<name>/` ya es una carga válida.

### Instalación manual para herramientas locales (git clone)

```bash
git clone https://github.com/takaoumehara/superforge-skill.git
cd superforge-skill
./install.sh            # Windows PowerShell: .\install.ps1
```

El instalador enlaza cada skill en los directorios de herramientas compatibles que ya existan, incluidos `~/.agents/skills` y `~/.codex/skills`. Usa `./install.sh --dry-run` para previsualizar o `./install.sh --update` para actualizar. También enlaza en `~/.claude/skills` si existe, así que con el plugin de Claude Code instalado las skills aparecerían dos veces; usa una sola ruta para Claude Code.

## Compatibilidad y límites

| Entorno | Compatibilidad |
|---|---|
| Claude Code | skills y workflows dinámicos opcionales |
| Codex CLI / app | `~/.agents/skills` o `~/.codex/skills` |
| Gemini CLI / Antigravity IDE | sus directorios de skills detectados |
| Claude.ai | ZIP autónomo, sin runtime de workflows |
| Chat sin herramientas de skills o archivos | instrucciones pegadas, sin delegación automática |

Superforge no abarata el modelo de la conversación activa, no garantiza exactitud, no sustituye asesoramiento legal y no declara seguro un sistema. Hace explícitos el enrutamiento y los requisitos de evidencia. El resultado sigue dependiendo de herramientas, permisos, fuentes y decisiones humanas.

## Mapa del repositorio

```text
skills/superforge/            Thin Router
skills/superforge-*/          quince especialidades
workflows/                    workflows opcionales de Claude Code
scripts/                      empaquetado y comprobaciones deterministas
assets/                       diagramas públicos localizados
.claude-plugin/               manifiestos de plugin y marketplace de Claude Code
PORTFOLIO_CASE_STUDY.md       caso de estudio (resumen en inglés)
PORTFOLIO_CASE_STUDY.ja.md    caso de estudio detallado (japonés)
SOURCES.md                    fuentes externas con fecha
```

Consulta [`skills/superforge/SKILL.md`](./skills/superforge/SKILL.md), la [ayuda](./skills/superforge/references/help.md), [`SOURCES.md`](./SOURCES.md) o el [caso de estudio](./PORTFOLIO_CASE_STUDY.md).

## Comprobaciones para colaboradores

Funcionan en un clon recién hecho con Python 3 y la CLI de Claude Code; son las que ejecuta la CI:

```bash
claude plugin validate --strict .
python3 scripts/check_superforge_router.py
python3 scripts/check_library_discovery.py
python3 scripts/check_public_release.py --skip-zip
python3 scripts/validate_llms_txt.py skills/superforge-ship/assets/templates/llms.txt
```

Dos comprobaciones fallan en un clon nuevo sin archivos generados: `scripts/check_public_release.py` sin `--skip-zip` necesita antes `python3 scripts/package_skills.py --claude-web` (crea `dist/superforge-claude-web.zip`, que no está en el repositorio), y `scripts/validate_llms_txt.py` busca `./llms.txt` por defecto, que este repositorio no tiene; pásale la plantilla anterior o el `llms.txt` generado para tu proyecto.

## Créditos y licencia

La suite se apoya en el trabajo propio del autor sobre BreakBias y traspaso entre modelos, además de patrones públicos de [obra/superpowers](https://github.com/obra/superpowers), [BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD) y [Vercel Labs Skills](https://github.com/vercel-labs/skills). No incorpora texto ni código de esos proyectos. Una excepción: `superforge-scroll` deriva de [oso95/scroll-world](https://github.com/oso95/scroll-world) (MIT) y redistribuye tres de sus archivos sin modificar; la licencia original se reproduce en [`skills/superforge-scroll/NOTICE.md`](./skills/superforge-scroll/NOTICE.md). Consulta la procedencia de cada skill y [`SOURCES.md`](./SOURCES.md).

MIT — consulta [LICENSE](./LICENSE).
