# Bitácora de limpieza (generada automáticamente)

- Notebook: `notebooks/01_exploracion.ipynb`
- Ejecutado: 2026-12-13T09:06:49
- Python 3.12.14 · pandas 3.1.2 · numpy 2.5.5
- Semilla: 42

## Archivos originales (sin modificar)

| db | archivo | sha256 | filas_no_vacias | hojas |
| --- | --- | --- | --- | --- |
| DB1 | DB1_INDUSTRIAL_FARM_1.xlsx | 82263e9e83692c0a90a43bdb66183cb047e8ad60c67bf1791800fffdbf14e326 | 22 | Hoja1 |
| DB2 | DB2_INDUSTRIAL_FARM_2_C1.xlsx | f7ec43063675ac04b8070584341a3ac0fa7fcbe7edf6674686bb45dbb14c3d86 | 58 | Hoja1 |
| DB3 | DB3_INDUSTRIAL_FARM_2_C2.xlsx | 13090ad5db1dcf5f223713fc2135229b4bba884c1523573e7e62a87c89ac769f | 50 | Hoja1 |
| DB4 | DB4_ACADEMIC_POND_S1.xlsx | 5ad7224e25bf2cd0b6c2beb6c96f8726f1e3e61bcdb38e0ace1804c428cf3a31 | 20 | Hoja1 |
| DB5 | DB5_ACADEMIC_POND_S2.xlsx | 474166aa5b1d43a36f6f663016d02000d9864ed84fc9a114dd239128a8299da7 | 20 | Hoja1 |

## Discrepancias con la descripción oficial

Ninguna.

## Comprobaciones

| chequeo | db | n_afectados | detalle | accion |
| --- | --- | --- | --- | --- |
| filas totalmente vacías | DB1 | 0 | artefactos de Excel | ninguna |
| filas totalmente vacías | DB2 | 0 | artefactos de Excel | ninguna |
| filas totalmente vacías | DB3 | 0 | artefactos de Excel | ninguna |
| filas totalmente vacías | DB4 | 0 | artefactos de Excel | ninguna |
| filas totalmente vacías | DB5 | 0 | artefactos de Excel | ninguna |
| sample_id duplicado | DB1 | 0 |  | ninguna |
| sample_id no consecutivo 1..n | DB1 | 0 |  | ninguna |
| nulos en sample_id | DB1 | 0 |  | ninguna |
| nulos en length_cm | DB1 | 0 |  | ninguna |
| nulos en cephalothorax_cm | DB1 | 22 | esperado: DB1 no mide cefalotórax | ninguna |
| nulos en weight_g | DB1 | 0 |  | ninguna |
| nulos en complete_image | DB1 | 0 |  | ninguna |
| valores <= 0 en length_cm | DB1 | 0 |  | ninguna |
| valores <= 0 en cephalothorax_cm | DB1 | 0 |  | ninguna |
| valores <= 0 en weight_g | DB1 | 0 |  | ninguna |
| complete_image fuera de {0,1} | DB1 | 0 |  | ninguna |
| medidas idénticas entre ejemplares | DB1 | 0 |  | solo informativo |
| sample_id duplicado | DB2 | 0 |  | ninguna |
| sample_id no consecutivo 1..n | DB2 | 0 |  | ninguna |
| nulos en sample_id | DB2 | 0 |  | ninguna |
| nulos en length_cm | DB2 | 0 |  | ninguna |
| nulos en cephalothorax_cm | DB2 | 0 |  | ninguna |
| nulos en weight_g | DB2 | 0 |  | ninguna |
| nulos en complete_image | DB2 | 0 |  | ninguna |
| valores <= 0 en length_cm | DB2 | 0 |  | ninguna |
| valores <= 0 en cephalothorax_cm | DB2 | 0 |  | ninguna |
| valores <= 0 en weight_g | DB2 | 0 |  | ninguna |
| complete_image fuera de {0,1} | DB2 | 0 |  | ninguna |
| medidas idénticas entre ejemplares | DB2 | 4 | ['DB2_S5', 'DB2_S34', 'DB2_S47', 'DB2_S58'] | solo informativo |
| sample_id duplicado | DB3 | 0 |  | ninguna |
| sample_id no consecutivo 1..n | DB3 | 0 |  | ninguna |
| nulos en sample_id | DB3 | 0 |  | ninguna |
| nulos en length_cm | DB3 | 0 |  | ninguna |
| nulos en cephalothorax_cm | DB3 | 0 |  | ninguna |
| nulos en weight_g | DB3 | 0 |  | ninguna |
| nulos en complete_image | DB3 | 0 |  | ninguna |
| valores <= 0 en length_cm | DB3 | 0 |  | ninguna |
| valores <= 0 en cephalothorax_cm | DB3 | 0 |  | ninguna |
| valores <= 0 en weight_g | DB3 | 0 |  | ninguna |
| complete_image fuera de {0,1} | DB3 | 0 |  | ninguna |
| medidas idénticas entre ejemplares | DB3 | 0 |  | solo informativo |
| sample_id duplicado | DB4 | 0 |  | ninguna |
| sample_id no consecutivo 1..n | DB4 | 0 |  | ninguna |
| nulos en sample_id | DB4 | 0 |  | ninguna |
| nulos en length_cm | DB4 | 0 |  | ninguna |
| nulos en cephalothorax_cm | DB4 | 0 |  | ninguna |
| nulos en weight_g | DB4 | 0 |  | ninguna |
| nulos en complete_image | DB4 | 0 |  | ninguna |
| valores <= 0 en length_cm | DB4 | 0 |  | ninguna |
| valores <= 0 en cephalothorax_cm | DB4 | 0 |  | ninguna |
| valores <= 0 en weight_g | DB4 | 0 |  | ninguna |
| complete_image fuera de {0,1} | DB4 | 0 |  | ninguna |
| medidas idénticas entre ejemplares | DB4 | 2 | ['DB4_S4', 'DB4_S6'] | solo informativo |
| sample_id duplicado | DB5 | 0 |  | ninguna |
| sample_id no consecutivo 1..n | DB5 | 0 |  | ninguna |
| nulos en sample_id | DB5 | 0 |  | ninguna |
| nulos en length_cm | DB5 | 0 |  | ninguna |
| nulos en cephalothorax_cm | DB5 | 0 |  | ninguna |
| nulos en weight_g | DB5 | 0 |  | ninguna |
| nulos en complete_image | DB5 | 0 |  | ninguna |
| valores <= 0 en length_cm | DB5 | 0 |  | ninguna |
| valores <= 0 en cephalothorax_cm | DB5 | 0 |  | ninguna |
| valores <= 0 en weight_g | DB5 | 0 |  | ninguna |
| complete_image fuera de {0,1} | DB5 | 0 |  | ninguna |
| medidas idénticas entre ejemplares | DB5 | 0 |  | solo informativo |
| cefalotórax >= longitud | todas | 0 |  | ninguna |
| length_cm fuera de [2, 25] | todas | 0 |  | marcado flag_rango |
| cephalothorax_cm fuera de [0.5, 8] | todas | 0 |  | marcado flag_rango |
| weight_g fuera de [0.1, 80] | todas | 0 |  | marcado flag_rango |
| atípico alométrico /z/>3.5 (por procedencia) | todas | 4 | ['DB1_S2', 'DB1_S5', 'DB3_S32', 'DB5_S5'] | marcado, no eliminado |
| tamaño E01 | todas | 170 | esperado 170 | ninguna |
| tamaño E02 | todas | 148 | esperado 148 | ninguna |

## Decisiones

- No se eliminó ningún ejemplar salvo filas totalmente vacías.
- `flag_rango` y `flag_atipico_alometrico` son banderas descriptivas; no filtran datos.
- E01 = 170 ejemplares; E02 = 148 ejemplares.
