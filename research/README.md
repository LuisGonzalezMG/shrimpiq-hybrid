# research — Prueba de concepto F0.5

Paquete de entrega definido en la guía de continuidad (p. 8). Valida con datos tabulares reales la
estimación de pesos, la conciliación con peso agregado y el pesaje selectivo, antes de usar imágenes.

## Orden de ejecución

1. Colocar los 5 Excel originales en `data/raw/` (ver `data/README.md`). **No editarlos.**
2. `notebooks/01_exploracion.ipynb` — F0.5.1 carga, F0.5.2 limpieza, F0.5.3 EDA → `data/processed/`
3. `notebooks/02_regresion.ipynb` — F0.5.4 modelos base (E01, E02) → `results/`
4. `notebooks/03_hibrido_selectivo.ipynb` — F0.5.5–F0.5.8 conciliación, incertidumbre, pesaje selectivo
5. `notebooks/04_eda_imagenes.ipynb` — inicio de F0.5.9: calidad de las 5.507 fotos y selección de aptas.
   Requiere las imágenes descomprimidas en `data/raw/DATASET/DB1 … DB5` (fuera de git)

### Local (recomendado)

```bash
uv venv .venv --python 3.12
uv pip install --python .venv/Scripts/python.exe -r requirements.txt
.venv/Scripts/python.exe -m ipykernel install --user --name shrimpiq --display-name "ShrimpIQ (py3.12)"
```

Abrir los notebooks en VS Code, elegir el kernel **ShrimpIQ (py3.12)** y ejecutar "Restart & Run All".
Para verificar que corren desde cero:
`.venv/Scripts/python.exe -m nbconvert --to notebook --execute --inplace notebooks/01_exploracion.ipynb`

### Colab (alternativa)

Subir `research/` a Drive, instalar `requirements.txt` y definir la variable de entorno `SHRIMPIQ_BASE` con la ruta de la carpeta antes de ejecutar.

## Estado

| Paso | Estado |
|---|---|
| Descarga dataset V2 | hecho: 5 Excel en `data/raw/` (13/12/2026) |
| 01_exploracion | **hecho** (13/12/2026) · conclusiones en `docs/bitacora_y_conclusiones.md` |
| 02_regresion | **hecho** (13/12/2026) · M1/M2 y conclusiones en `docs/bitacora_y_conclusiones.md` |
| 03_hibrido_selectivo | **hecho** (13/12/2026) · resultados y recomendación en `docs/bitacora_y_conclusiones.md` |
| 04_eda_imagenes | preparado, pendiente de ejecutar (13/12/2026) |
| Resumen 1–2 páginas | pendiente |

## Reglas

- Semilla fija (`SEED = 42`) y versiones registradas en `requirements.txt`.
- Particiones por `specimen_id`; nunca usar el test para calibrar ni escoger umbrales.
- Ningún dato ficticio se presenta como medición real. Si falta un archivo, se documenta el bloqueo.
