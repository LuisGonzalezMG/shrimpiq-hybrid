# Configuración del repositorio en GitHub

Pasos que hace **una sola vez** el administrador del repositorio para aplicar el flujo descrito en
[CONTRIBUTING.md](../CONTRIBUTING.md): `main` protegida y todo cambio entra por Pull Request aprobado por otra persona.

Registro: preparado el 2026-12-13. Marca cada paso al completarlo.

> [!IMPORTANT]
> En una cuenta gratuita de GitHub, las reglas de protección de ramas **solo se aplican si el repositorio es público**.
> En un repositorio privado se pueden crear, pero GitHub no las hace cumplir.

## 1. Subir esta configuración a `main`

Estos archivos (`CONTRIBUTING.md`, `.gitattributes`, `.github/`, este documento) deben llegar a `main` **antes** de activar la regla del paso 5,
porque mientras no haya compañeros en el repo nadie podría aprobar el PR.

Al hacer este commit, el notebook `01_exploracion.ipynb` pierde sus outputs en el repo (las figuras siguen en `research/results/figuras/`).
Hace falta `--renormalize` para que git aplique el filtro `nbstripout` a un archivo que ya estaba versionado:

```bash
git add --renormalize research/notebooks/01_exploracion.ipynb
git add .gitattributes .github CONTRIBUTING.md docs/configuracion_github.md README.md research/requirements.txt
git commit -m "chore: agregar flujo de trabajo en equipo y limpieza de notebooks"
git push
```

- [ ] Configuración subida a `main`
- [ ] En la pestaña **Actions**, el flujo **Revision** terminó en verde

## 2. Visibilidad

**Settings → General → Danger Zone → Change repository visibility → Public.**

- [ ] Repositorio público (obligatorio para el hackathon y para que las reglas se apliquen)

## 3. Invitar al equipo

**Settings → Collaborators → Add people**, uno por uno con su usuario de GitHub.
Cada persona recibe un correo y debe aceptar la invitación.

- [ ] Compañero 1 invitado y aceptado
- [ ] Compañero 2 invitado y aceptado
- [ ] Compañero 3 invitado y aceptado

## 4. Opciones de Pull Requests

**Settings → General → Pull Requests**:

| Opción | Valor |
|---|---|
| Allow merge commits | ☐ desactivado |
| Allow squash merging | ☑ activado, mensaje por defecto: *Pull request title and description* |
| Allow rebase merging | ☐ desactivado |
| Always suggest updating pull request branches | ☑ activado |
| Automatically delete head branches | ☑ activado |

- [ ] Opciones guardadas

## 5. Proteger `main`

**Settings → Rules → Rulesets → New ruleset → New branch ruleset**:

| Campo | Valor |
|---|---|
| Ruleset name | `Proteger main` |
| Enforcement status | **Active** |
| Bypass list | **Vacía**: nadie, ni el administrador, puede saltarse la regla |
| Target branches | *Add target → Include default branch* |

Reglas a marcar:

- ☑ **Restrict deletions**
- ☑ **Require a pull request before merging**
  - Required approvals: **1**
  - ☑ Dismiss stale pull request approvals when new commits are pushed
  - ☑ Require conversation resolution before merging
  - Allowed merge methods: solo **Squash**
- ☑ **Require status checks to pass**
  - *Add checks* → `Notebooks sin outputs` (solo aparece después de que el flujo corrió una vez; ver paso 1)
- ☑ **Block force pushes**

Guardar con **Create**.

- [ ] Regla `Proteger main` activa
- [ ] Prueba: un `git push` directo a `main` es rechazado

## 6. Etiquetas

Las plantillas de issues usan dos etiquetas. **Issues → Labels → New label**:

- [ ] `tarea`
- [ ] `error` (ya existe una parecida, `bug`; se puede renombrar)

## 7. Tablero del proyecto

**Pestaña Projects → New project → plantilla Board**, con el nombre `ShrimpIQ`.

1. Columnas: *Por hacer*, *En progreso*, *En revisión*, *Hecho*.
2. En el menú **⋯ → Workflows**, activar *Auto-add to project* (filtro: `repo:LuisGonzalezMG/shrimpiq-hybrid is:issue`) e *Item closed → Hecho*.
3. Vincular el tablero al repositorio: pestaña **Projects** del repo → *Link a project*.

- [ ] Tablero creado y vinculado

## 8. Congelamiento y entrega

- [ ] 13 de enero de 2027: avisar al equipo que solo entran correcciones
- [ ] Tras el último merge, marcar la versión entregada:
  ```bash
  git switch main && git pull
  git tag -a v1.0-entrega -m "Versión enviada al hackathon AWS Amplify your Ideas"
  git push origin v1.0-entrega
  ```
