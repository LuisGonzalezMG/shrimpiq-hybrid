# Evidencia: AWS Agent Toolkit y skill AWS Amplify

Requisito del reglamento: *"Install the AWS Agent Toolkit with the AWS Amplify skill and use it to
build the application"*, y el envío debe incluir **prueba** de ello.

## 1. Instalación de la skill (hecha)

| Campo | Valor |
|---|---|
| Fecha | 2026-12-13 08:27 (hora local), 13:27:46 UTC |
| Máquina | Windows 11 Pro, equipo del integrante que coordina |
| Agente | Claude Code (extensión de VS Code) |
| Comando | `npx skills add aws/agent-toolkit-for-aws@aws-amplify -g -y` |
| Origen | https://github.com/aws/agent-toolkit-for-aws (repositorio oficial de AWS, Apache-2.0) |
| Ruta en el repo | `skills/core-skills/aws-amplify/SKILL.md` |
| Commit instalado | `3d2612997c6e4d2741f9d9c01f26d24590cbd8aa` |
| Hash de la carpeta | `9983d2a68de5143a074d9555d51ea935c6c99b73` |
| Ubicación local | `~/.agents/skills/aws-amplify` (enlazada en `~/.claude/skills/aws-amplify`) |
| Versión de la skill | metadata `version: "3"` — cubre Amplify Gen 3 (`aws amplifygen3`) y Gen 2 |
| Registro | `~/.agents/.skill-lock.json` |

**Evaluación de seguridad mostrada por el instalador:** Gen "Safe", Socket "0 alerts",
Snyk "High Risk, 3 issues" (informe: https://skills.sh/aws/agent-toolkit-for-aws/aws-amplify/security/snyk).
Revisión propia: la skill son 99 archivos `.md` sin scripts ejecutables. Sus instrucciones llevan al
agente a ejecutar la AWS CLI con nuestras credenciales, y exigen confirmación del usuario antes de
desplegar a producción, borrar recursos o crear recursos facturables. Conclusión: aceptable, siempre
que **nunca** se autoricen despliegues a producción ni borrados sin leer qué afectan.

Comprobar que sigue instalada: `npx skills list -g`

## 2. Plugin oficial del Agent Toolkit para Claude Code (hecho)

El README del Agent Toolkit indica que en Claude Code el toolkit se instala como **plugin**
`aws-core`, que trae la misma skill `aws-amplify` más el AWS MCP Server.

| Campo | Valor |
|---|---|
| Fecha | 2026-12-13 |
| Agente | Claude Code v2.1.346 (terminal de VS Code) |
| Comandos | `/plugin marketplace update claude-plugins-official` → `/plugin install aws-core@claude-plugins-official` → `/reload-plugins` |
| Resultado | `✓ Installed aws-core. Plugin is now active.` · `Reloaded: 1 plugin · 29 skills · 7 agents · 2 hooks · 1 plugin MCP server` |
| Captura | `evidencias/01_plugin_aws_core.png` (**guardar aquí la captura de la terminal**) |

Ahora hay dos copias de la skill: la independiente (`aws-amplify`) y la del plugin
(`aws-core:aws-amplify`). Si generan confusión, quitar la independiente con `npx skills remove aws-amplify -g`.

## 3. Requisitos previos para usarla (pendiente)

- [ ] Instalar **AWS CLI v2** (no está instalada en esta máquina): https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html
- [ ] Cuenta AWS en nivel gratuito; configurar credenciales (`aws configure sso` o `aws configure`). **Nunca** subir credenciales al repo.
- [ ] Opcional: `aws configure agent-toolkit` (integración del toolkit con la CLI)
- [ ] Docker Desktop si se usa el backend local de Gen 3 (`aws amplifygen3 local ...`)
- [ ] Verificar: `aws amplifygen3 app list`

Versiones presentes hoy: Node v24.18.0, git 2.52.0, uv 0.12.7.

## 4. Cómo demostrar que se **usó** para construir la app

Guardar las pruebas en `evidencias/` mientras se trabaja, no al final:

| # | Evidencia | Archivo |
|---|---|---|
| 1 | Captura de la skill/plugin instalado | `01_plugin_aws_core.png`, `01_skills_list.png` |
| 2 | Sesión del agente activando la skill `aws-amplify` al crear el proyecto (`aws amplifygen3 create`) | `02_create_app.png` |
| 3 | Sesión del agente configurando el backend (auth, base de datos, migraciones) | `03_backend.png` |
| 4 | Primer despliegue a `preview` y luego a `production`, con la URL que da la CLI | `04_deploy.png` |
| 5 | Consola de Amplify mostrando la app y el plan gratuito/Basic | `05_console.png` |
| 6 | Resumen de costes (Billing) al final | `06_costes.png` |

Además:
- Commits hechos con ayuda del agente con un trailer `Built-with: AWS Agent Toolkit (aws-amplify skill)`.
- Una sección "Built with AWS Agent Toolkit" en el README del repo, con esta tabla.
- Un fragmento de 10–15 s en el video mostrando al agente usando la skill.

## Registro de uso

| Fecha | Quién | Qué se hizo con la skill | Evidencia |
|---|---|---|---|
| 2026-12-13 | coordinación | Instalación de la skill `aws-amplify` | sección 1 |
| 2026-12-13 | coordinación | Instalación del plugin `aws-core` (Agent Toolkit) en Claude Code | sección 2 |
