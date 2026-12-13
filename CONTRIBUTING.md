# Cómo trabajamos en equipo

Somos 4 personas y el proyecto es de todos: **cualquiera puede revisar y cambiar cualquier parte**.
La única regla fija es que ningún cambio entra a `main` sin que **otra persona del equipo lo apruebe**.

Esta guía explica cómo hacerlo paso a paso. Si es tu primera vez trabajando con git en equipo, léela entera una vez.

## En resumen

1. `main` siempre funciona. Nadie escribe directo en `main`.
2. Cada cambio se hace en una **rama** propia.
3. La rama se sube a GitHub y se abre un **Pull Request (PR)**.
4. Otra persona del equipo lo revisa y lo aprueba.
5. El autor fusiona el PR a `main`.

```
main ──●──────────────●──────────●──
        \            / (squash)  /
         ●──●──●────●  PR #4    /
        tu rama                /
         \──●──●──────────────●  PR #5 (otra persona)
```

## Preparación (una sola vez)

### 1. Identidad en git

```bash
git config --global user.name "Tu Nombre"
git config --global user.email "tu-correo-de-github@ejemplo.com"
```

Usa el mismo correo de tu cuenta de GitHub para que tus commits aparezcan con tu nombre.

### 2. Clonar el repositorio

```bash
git clone https://github.com/LuisGonzalezMG/shrimpiq-hybrid.git
cd shrimpiq-hybrid
```

### 3. Entorno de Python

Necesitas [uv](https://docs.astral.sh/uv/). Desde la carpeta del repo:

```bash
cd research
uv venv .venv --python 3.12
uv pip install --python .venv/Scripts/python.exe -r requirements.txt   # Linux/macOS: .venv/bin/python
.venv/Scripts/python.exe -m ipykernel install --user --name shrimpiq --display-name "ShrimpIQ (py3.12)"
cd ..
```

### 4. Activar la limpieza automática de notebooks (obligatorio)

Desde la **raíz** del repo:

```bash
research/.venv/Scripts/python.exe -m nbstripout --install --attributes .gitattributes   # Linux/macOS: research/.venv/bin/python
```

Comprueba que quedó activo:

```bash
research/.venv/Scripts/python.exe -m nbstripout --status
```

Debe decir `nbstripout is installed in repository`. Más abajo se explica [por qué](#notebooks).

### 5. GitHub CLI (recomendado)

Permite crear issues y PRs desde la terminal y usar el atajo [`scripts/tarea.py`](#atajo-scriptstareapy).

```bash
winget install --id GitHub.cli      # macOS: brew install gh
```

Cierra y abre la terminal, y luego `gh auth login` (*GitHub.com → HTTPS → Login with a web browser*).

## El día a día

### 1. Elegir o crear una tarea

Mira el tablero del proyecto en GitHub (pestaña **Projects** o **Issues**).

- Si vas a trabajar en algo, **asígnate el issue** (botón *Assignees* → tu nombre). Así el resto sabe que lo tomaste y nadie hace lo mismo dos veces.
- Si lo que quieres hacer no tiene issue, créalo con la plantilla **Tarea** y asígnatelo.

Nadie reparte el trabajo: cada uno toma lo que ve necesario y lo avisa con el issue.

### 2. Crear tu rama desde `main` actualizado

```bash
git switch main
git pull
git switch -c feat/12-formulario-lote
```

Nombre de la rama: `tipo/numero-de-issue-descripcion-corta`.

| Tipo | Para qué |
|---|---|
| `feat/` | Algo nuevo (función, notebook, pantalla) |
| `fix/` | Corregir un error |
| `docs/` | Solo documentación |
| `research/` | Análisis o experimentos en `research/` |
| `chore/` | Configuración, dependencias, orden |

### 3. Trabajar y hacer commits

Haz commits pequeños, cada uno con un mensaje que diga **qué** cambió:

```bash
git status                      # ver qué archivos cambiaste
git add research/notebooks/02_regresion.ipynb
git commit -m "feat(research): agregar regresión log-log de peso vs longitud"
```

Formato del mensaje ([Conventional Commits](https://www.conventionalcommits.org/es/v1.0.0/)):
`tipo(área): descripción en minúscula y en presente`.

| Bien | Mal |
|---|---|
| `fix(app): corregir el redondeo del peso promedio` | `cambios` |
| `docs: explicar cómo descargar el dataset` | `update readme` |
| `feat(research): agregar intervalos de predicción con MAPIE` | `enhance functionality and optimize performance` |

Evita `git add .`: revisa con `git status` qué vas a incluir para no subir archivos por accidente.

### 4. Mantener tu rama al día

Si otros fusionaron cambios en `main` mientras trabajabas, tráelos a tu rama:

```bash
git fetch origin
git merge origin/main
```

Hazlo al menos una vez al día y siempre antes de abrir el PR. Si aparecen conflictos, ve a [Resolver conflictos](#resolver-conflictos).

### 5. Subir la rama y abrir el Pull Request

```bash
git push -u origin feat/12-formulario-lote
```

GitHub muestra un enlace para abrir el PR (también aparece un botón amarillo en la web del repo).

- Completa la plantilla: qué cambia, por qué y cómo probarlo.
- Escribe `Closes #12` para que el issue se cierre solo al fusionar.
- En **Reviewers**, agrega a los otros 3 compañeros. Revisa quien pueda primero.
- Si todavía no está listo, ábrelo como **Draft** para mostrar avances sin pedir revisión.

### 6. Revisión

Cuando alguien comenta o pide cambios, haz los ajustes en la **misma rama** y vuelve a subirlos con `git push`.
El PR se actualiza solo. Responde cada comentario y márcalo como resuelto.

Si subes cambios después de una aprobación, la aprobación se pierde y hay que pedirla de nuevo.

### 7. Fusionar y limpiar

Con la aprobación y los chequeos en verde, el **autor** pulsa **Squash and merge**.
Todos los commits de la rama quedan como uno solo en `main`, y la rama se borra en GitHub.

En tu computadora:

```bash
git switch main
git pull
git branch -d feat/12-formulario-lote
```

## Atajo: `scripts/tarea.py`

Los pasos 1–7 de arriba en tres comandos. Requiere GitHub CLI ([preparación, paso 5](#5-github-cli-recomendado)).
Se ejecuta desde la raíz del repo con cualquier Python 3.9+, por ejemplo `research/.venv/Scripts/python.exe`.

```bash
# 1. Crea el issue (asignado a ti, etiqueta "tarea") y la rama research/<n>-preparar-notebook-03 desde main actualizado
python scripts/tarea.py nueva "Preparar notebook 03" --tipo research --hecho "corre de inicio a fin" --hecho "conclusiones en la bitácora"

# 2. ...trabajas... y luego: commit con "Refs #n", push y PR con "Closes #n" (si el PR ya existe, solo lo actualiza)
python scripts/tarea.py subir "feat(research): agregar notebook 03" research/notebooks/03_hibrido_selectivo.ipynb research/docs/bitacora_y_conclusiones.md

# 3. Con el PR aprobado: squash and merge, borra la rama (en GitHub y local), vuelve a main y lo actualiza
python scripts/tarea.py terminar
```

| Comando | Opciones útiles |
|---|---|
| `nueva "título"` | `--tipo feat\|fix\|docs\|research\|chore`, `--descripcion`, `--hecho` (repetible), `--etiqueta error`, `--sin-issue` para cambios menores |
| `subir "mensaje" [archivos]` | `--cuerpo`, `--porque`, `--probar` (rellenan el PR), `--borrador` |
| `terminar` | Falla con un aviso si falta la aprobación o un chequeo está en rojo |
| `estado` | Muestra rama, issue, cambios pendientes y PRs |

- Valida que el mensaje siga Conventional Commits antes de hacer el commit.
- Nunca hace `git add .`: incluye solo los archivos que indicas (o los que ya preparaste con `git add`).
- `--simular` delante de cualquier comando muestra lo que haría sin ejecutar nada:
  `python scripts/tarea.py --simular nueva "Prueba"`.
- Después de `subir`, el PR se puede editar en la web o con `gh pr edit`.

## Cómo revisar el PR de un compañero

Todos revisamos el trabajo de todos. Busca responder:

- **¿Se entiende?** Qué hace el cambio y por qué.
- **¿Funciona?** Si aplica, pruébalo:
  ```bash
  git fetch origin
  git switch feat/12-formulario-lote   # la rama del PR
  ```
- **¿Está completo?** Documentación actualizada, sin secretos ni datos originales del dataset.

Al comentar:

- Habla del código, no de la persona: "¿Y si esta función recibe el lote completo?" en lugar de "lo hiciste mal".
- Separa lo importante de los detalles. Marca lo opcional con `Opcional:` o `nit:`.
- Si tienes una mejora concreta, usa **Add a suggestion** para que el autor la acepte con un clic.

Al terminar, elige:

- **Approve**: está bien para entrar a `main`, aunque dejes sugerencias menores.
- **Request changes**: hay algo incorrecto o falta algo necesario.
- **Comment**: solo preguntas o ideas.

Intentemos revisar en menos de 24 horas para no frenar a nadie.

## Notebooks

Un notebook (`.ipynb`) es un archivo JSON enorme que guarda el código **y** los resultados (tablas, figuras, números de ejecución).
Si dos personas lo ejecutan y lo suben, git ve miles de líneas distintas y los conflictos son casi imposibles de resolver.

Por eso:

1. **`nbstripout` borra los outputs al hacer commit.** En tu computadora el notebook conserva sus resultados; en el repo solo queda el código.
   Las figuras y tablas que importan se guardan como archivos en `research/results/`.
2. **Un notebook, un editor a la vez.** Antes de editar un notebook, avísalo en el grupo o en el issue ("estoy en `02_regresion`").
   Si necesitas trabajar en paralelo, crea otro notebook.
3. **Un PR revisado debe poder ejecutarse de inicio a fin.** Quien revisa lo comprueba con *Restart kernel and run all*.

GitHub ejecuta un chequeo automático en cada PR. Si un notebook llega con outputs, el PR muestra una ✗ roja.
Se arregla activando `nbstripout` ([paso 4 de la preparación](#4-activar-la-limpieza-automática-de-notebooks-obligatorio)) y volviendo a hacer commit del notebook.

## Resolver conflictos

Un conflicto aparece cuando tú y otra persona cambiaron las mismas líneas. No es un error grave: git solo te pide que elijas.

Después de `git merge origin/main`, git marca los archivos en conflicto:

```
<<<<<<< HEAD
peso_minimo = 10        ← tu versión
=======
peso_minimo = 12        ← la versión de main
>>>>>>> origin/main
```

1. Abre el archivo (VS Code muestra botones *Accept Current / Incoming / Both*).
2. Deja el contenido correcto y borra las marcas `<<<<<<<`, `=======`, `>>>>>>>`.
3. Termina el merge:
   ```bash
   git add <archivo>
   git commit
   ```

Si no sabes cuál versión es la correcta, **pregunta** a quien hizo el otro cambio. Para abandonar el merge y volver a como estabas: `git merge --abort`.

## Secretos, datos y AWS

- **Nunca** subas `.env`, llaves de AWS, contraseñas ni tokens. El `.gitignore` bloquea los casos comunes, pero revisa siempre con `git status`.
  Si necesitas documentar una variable, agrégala a un `.env.example` sin el valor real.
- Si un secreto llega a subirse, **avisa de inmediato**: hay que revocarlo en AWS. Borrarlo del repo no basta, porque queda en el historial.
- Los Excel originales del dataset (`research/data/raw/`) **no se suben**; ver [research/data/README.md](research/data/README.md).
- Cada persona usa **su propio usuario de AWS**, nunca uno compartido ni la cuenta root.
- Cuando exista `app/`, cada persona probará el backend en **su propio sandbox** de Amplify para no pisar el de otros. Esta guía se ampliará con esos pasos.

## Calendario del hackathon

| Fecha | Qué pasa |
|---|---|
| Hasta el 12 de enero de 2027 | Desarrollo normal |
| **13 de enero de 2027** | **Congelamiento**: en `main` solo entran correcciones de errores y documentación |
| 15 de enero de 2027, 23:59 PT | Entrega. La versión enviada se marca con la etiqueta `v1.0-entrega` |

## Si algo sale mal

| Situación | Qué hacer |
|---|---|
| Hice commits en `main` por error (sin subir) | `git switch -c feat/mi-rama` (la rama nueva se lleva los commits), luego `git switch main` y `git reset --hard origin/main` |
| `git push` a `main` es rechazado | Es lo esperado: `main` está protegida. Crea una rama y abre un PR |
| Quiero deshacer cambios no guardados en un archivo | `git restore <archivo>` |
| Quiero quitar un archivo del próximo commit | `git restore --staged <archivo>` |
| El chequeo "Notebooks sin outputs" falla | Activa `nbstripout` (preparación, paso 4) y vuelve a hacer commit del notebook |
| No entiendo qué pasó | Pregunta en el grupo antes de probar comandos con `--force` o `reset` |
