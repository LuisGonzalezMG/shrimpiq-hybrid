# ShrimpIQ Hybrid

**Inspección y documentación de calidad poscosecha para procesadoras y exportadoras de camarón.**

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
![Estado](https://img.shields.io/badge/estado-fase_0_·_prueba_de_concepto-orange)
![AWS Amplify](https://img.shields.io/badge/AWS-Amplify-FF9900?logo=awsamplify&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)

[Problema](#el-problema) · [Qué construimos](#qué-construimos) · [Estado](#estado-actual) · [Empezar](#empezar) · [Colaborar](#colaborar) · [Estructura](#estructura-del-repositorio)

> [!NOTE]
> Proyecto para el hackathon **AWS Amplify your Ideas** (categoría `#workplace-efficiency`).
> El repositorio está en construcción: hoy contiene la investigación y la documentación; la aplicación web aún no existe.

## El problema

En la recepción de camarón, el supervisor de calidad toma una muestra de cada lote, la evalúa y la
**pesa y clasifica ejemplar por ejemplar** mientras los vehículos esperan. Luego las fotografías de
peso, conteo, uniformidad y defectos se envían a otra persona que las **transcribe a mano en Word y
Excel**.

Lo sabemos por la entrevista con un supervisor de calidad de una exportadora ecuatoriana. Es
evidencia cualitativa de una necesidad, no una medición de toda la industria.

## Qué construimos

Una aplicación web instalable (PWA) que funciona **sin conexión** en planta y genera los reportes por sí sola.

| Prioridad | Módulo | Alcance |
|---|---|---|
| P0 | Recepción | Lotes, proveedor, piscina, vehículos, peso y controles sensoriales confirmados por el usuario |
| P0 | Evidencias | Captura de fotos etiquetadas por control y lote |
| P0 | Reportes | Word y Excel generados desde una única fuente validada |
| P0 | Offline | Cola local (IndexedDB) con reintentos idempotentes y sincronización segura |
| P1 | OCR y conteo | Lectura asistida de balanzas; confirmación manual de lecturas dudosas |
| P2 | IA híbrida | Estimación de gramajes + peso agregado + pesaje selectivo según incertidumbre |

> [!IMPORTANT]
> La IA híbrida (P2) solo se integrará si la prueba de concepto muestra resultados aceptables.
> La app no sustituye los controles sensoriales, las pruebas de inocuidad ni las decisiones del supervisor.

### La idea de investigación

En lugar de pesar cada camarón de la muestra, estimar el peso individual a partir de sus medidas,
**ajustar las estimaciones al peso total medido** de la muestra y **pesar a mano solo los ejemplares
cuya talla es dudosa**. El objetivo es reducir pesajes sin aumentar los errores de clasificación.
Ver la metodología y su validación en [`research/`](research/README.md).

## Estado actual

- [x] Análisis del problema y alcance del MVP
- [x] Dataset público de *L. vannamei* (Mendeley Data V2, 170 ejemplares) preparado
- [x] Entorno reproducible de notebooks
- [x] Notebook `01_exploracion` (carga, limpieza, análisis exploratorio) listo
- [x] AWS Agent Toolkit con la skill Amplify instalado ([evidencia](docs/hackathon/evidencia_agent_toolkit.md))
- [ ] Notebooks `02_regresion` y `03_hibrido_selectivo`
- [ ] Aplicación web (`app/`) con AWS Amplify
- [ ] Despliegue público, video y artículo

## Empezar

### Requisitos

- [uv](https://docs.astral.sh/uv/) (instala Python 3.12 por sí solo)
- VS Code con la extensión de Jupyter, o Jupyter Lab
- Los 5 Excel del dataset en `research/data/raw/` (ver [instrucciones de descarga](research/data/README.md))

### Notebooks de investigación

```bash
cd research
uv venv .venv --python 3.12
uv pip install --python .venv/Scripts/python.exe -r requirements.txt   # Linux/macOS: .venv/bin/python
.venv/Scripts/python.exe -m ipykernel install --user --name shrimpiq --display-name "ShrimpIQ (py3.12)"
```

Abrir `research/notebooks/01_exploracion.ipynb`, elegir el kernel **ShrimpIQ (py3.12)** y ejecutar todo.

> [!TIP]
> Para comprobar que un notebook corre desde cero sin abrir el editor:
> `.venv/Scripts/python.exe -m nbconvert --to notebook --execute notebooks/01_exploracion.ipynb --output /tmp/prueba.ipynb`

### Aplicación web

Pendiente. Se creará en `app/` con AWS Amplify y esta sección explicará cómo ejecutarla y desplegarla.

## Colaborar

Somos un equipo de 4 personas y cualquiera puede cambiar cualquier parte del proyecto. Todo cambio
entra a `main` mediante un Pull Request aprobado por otra persona del equipo.

- [CONTRIBUTING.md](CONTRIBUTING.md): cómo preparar el entorno, crear ramas, abrir y revisar PRs, y resolver conflictos.
- [docs/configuracion_github.md](docs/configuracion_github.md): configuración del repositorio en GitHub (solo administración).

> [!IMPORTANT]
> Antes de tu primer commit, activa la limpieza automática de notebooks (`nbstripout`), como indica el
> [paso 4 de CONTRIBUTING.md](CONTRIBUTING.md#4-activar-la-limpieza-automática-de-notebooks-obligatorio).

## Estructura del repositorio

```
shrimpiq-hybrid/
├── research/                  Prueba de concepto F0.5 (Python, notebooks)
│   ├── notebooks/             01_exploracion · 02_regresion · 03_hibrido_selectivo
│   ├── data/                  raw/ (no versionado) · processed/ (generado)
│   ├── results/               métricas, predicciones y figuras
│   └── docs/                  bitácora y conclusiones
├── docs/
│   ├── hackathon/             requisitos del reglamento y evidencia del Agent Toolkit
│   └── configuracion_github.md   reglas del repositorio en GitHub
├── app/                       (por crear) PWA en AWS Amplify
├── .github/                   plantillas de PR e issues, chequeos automáticos
├── CONTRIBUTING.md            guía de trabajo en equipo
└── LICENSE                    Apache-2.0
```

## Datos y atribución

Los notebooks usan *A Litopenaeus vannamei shrimp dataset with images and corresponding weight-size
measurements…*, Mendeley Data V2, [doi:10.17632/h8tcn6ykky.2](https://doi.org/10.17632/h8tcn6ykky.2),
artículo asociado [doi:10.1016/j.dib.2024.110964](https://doi.org/10.1016/j.dib.2024.110964).
Los archivos originales no se redistribuyen en este repositorio.

> [!WARNING]
> El dataset procede de condiciones de cultivo, no de recepción industrial. Ningún resultado de
> `research/` debe leerse como desempeño medido en una planta.
