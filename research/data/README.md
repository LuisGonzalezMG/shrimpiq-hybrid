# Datos

## Fuente

Mendeley Data — *A Litopenaeus vannamei shrimp dataset with images and corresponding weight-size
measurements for the development of artificial intelligence-based biomass estimation and organism
detection algorithms*, versión 2 (publicada 2024-07-01).

- DOI: https://doi.org/10.17632/h8tcn6ykky.2
- Artículo: https://doi.org/10.1016/j.dib.2024.110964
- Licencia: CC BY 4.0 según la guía — **confirmar en la ficha** y citar a los autores.

## Cómo obtenerlo

La ficha ofrece un único `DATASET.zip` (~1,47 GB, SHA-256
`89aebcb122d7054ec451af70f625057234ea551cd19bcabdffd794e21317d87f`). La descarga automática está
bloqueada; descargar desde el navegador en https://data.mendeley.com/datasets/h8tcn6ykky/2

Para F0.5 solo se necesitan los 5 Excel. Copiarlos **sin modificar** a `raw/`:

```
raw/DB1_INDUSTRIAL_FARM_1.xlsx
raw/DB2_INDUSTRIAL_FARM_2_C1.xlsx
raw/DB3_INDUSTRIAL_FARM_2_C2.xlsx
raw/DB4_ACADEMIC_POND_S1.xlsx
raw/DB5_ACADEMIC_POND_S2.xlsx
```

Las imágenes (`DB1/`…`DB5/`, archivos `s[m]_[n].png`) se usarán en F0.5.9; guardarlas fuera del
repositorio (Drive) por tamaño.

## Esquema esperado (según la ficha V2)

| Columna original | Columna limpia | Notas |
|---|---|---|
| SAMPLE | sample_id → specimen_id (`DB2_S15`) | ID local por DB |
| LENGTH (cm) | length_cm | Del rostro (cerca de los ojos) al **inicio de la cola** — no es longitud total |
| CEPHALOTHORAX (cm) | cephalothorax_cm | Longitud (no ancho, corregido en V2). Ausente en DB1 |
| WEIGHT (g) | weight_g | Balanza; variable objetivo |
| COMPLETE SHRIMP IMAGES | complete_image | 1 si hay al menos una foto de cuerpo completo |
| — | db, origin | DB1–DB5; origin = farm1 / farm2 (DB2+DB3) / academic (DB4+DB5) |

| DB | Imágenes | Ejemplares |
|---|---|---|
| DB1 | 490 | 22 |
| DB2 | 2.002 | 58 |
| DB3 | 1.719 | 50 |
| DB4 | 635 | 20 |
| DB5 | 661 | 20 |
| **Total** | **5.507** | **170** |

E01 (longitud): hasta 170 ejemplares. E02 (longitud + cefalotórax): hasta 148 (sin DB1).

## Procesados

`processed/` contendrá `dataset_limpio.csv` y `bitacora_limpieza.md`, generados por
`01_exploracion.ipynb`. No editar a mano.
