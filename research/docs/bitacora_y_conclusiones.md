# Bitácora y conclusiones — F0.5

Una entrada por sesión de trabajo. Registrar lo que se ejecutó, decisiones, discrepancias y bloqueos.

## Plantilla de entrada

```
### AAAA-MM-DD — <quién>
- Ejecutado:
- Decisiones (y por qué):
- Discrepancias con la descripción del dataset:
- Resultados (con ruta al archivo):
- Bloqueos / pendientes:
```

---

### 2026-12-13 — preparación
- Creada la estructura del paquete de entrega y la carpeta `../bibliografia/`.
- Verificado en la ficha V2: LENGTH se mide del rostro al inicio de la cola (no longitud total).
- Bloqueo: la descarga automática del ZIP desde Mendeley devuelve 403; descarga manual pendiente.
- Resuelto: los 5 Excel se copiaron a mano a `data/raw/`.
- Entorno local: `.venv` con Python 3.12.14 y kernel Jupyter "ShrimpIQ (py3.12)"; versiones en `requirements.txt`.
- Creado `notebooks/01_exploracion.ipynb` (F0.5.1–F0.5.3). Se probó en una copia temporal fuera del
  proyecto: corre de principio a fin. La ejecución oficial la hace el integrante responsable.
- Instalada la skill `aws-amplify` del AWS Agent Toolkit (ver `docs/hackathon/evidencia_agent_toolkit.md` en la raíz del repositorio).
- Reorganización: el proyecto pasa a un repositorio git aislado `shrimpiq-hybrid/` (licencia Apache-2.0).
  Esta carpeta se movió a `shrimpiq-hybrid/research/` y su `.venv` se recreó ahí (mismas versiones).
- Plugin `aws-core` del Agent Toolkit instalado en Claude Code.

### 2026-12-13 — 01_exploracion ejecutado
- Ejecutado: `01_exploracion.ipynb` completo (09:06–09:09, Python 3.12.14, seed 42). Salidas en
  `data/processed/` y `results/` (ver `results/entorno_01_exploracion.json`).
- Nota: el notebook no se guardó con salidas; los resultados están en los CSV, la bitácora de
  limpieza y las figuras.

**1. Inventario.** Sin discrepancias: una hoja por archivo (`Hoja1`), columnas y n por DB idénticos
a la ficha oficial (22/58/50/20/20). SHA-256 registrados en `data/processed/inventario_raw.csv`.

**2. Calidad.** Sin nulos (salvo el cefalotórax de DB1, esperado), sin valores ≤ 0, sin valores fuera
de rango, cefalotórax < longitud en todos los casos.
- Medidas idénticas: DB2_S5/S34/S47/S58 tienen la misma longitud (11,5) y cefalotórax (3,4), pero
  pesan 32, 32, 35 y 35 g. Probable coincidencia por la resolución gruesa (0,1 cm). Muestra que a
  igual medida el peso varía unos 3 g (≈ 10 %). DB4_S4 y DB4_S6 son idénticos en todo
  (9,0 / 3,3 / 12): puede ser coincidencia o una fila duplicada → **revisar sus imágenes**.
- 4 atípicos alométricos, **todos más ligeros de lo esperado**: DB5_S5 (8,34 cm, 6 g, z = −8,6),
  DB1_S5 (11,0 cm, 19 g, z = −5,1), DB3_S32 (12,5 cm, 30 g, z = −4,2), DB1_S2 (14,4 cm, 33 g, z = −4,0).
  Pueden ser errores de registro o ejemplares reales (muda, apéndices perdidos). Decisión: se mantienen;
  en 02 se reporta un análisis de sensibilidad con y sin ellos, sin usar el test para decidirlo.

**3. Resolución.** El peso se registró en **gramos enteros** (100 % en DB1, DB2, DB4 y DB5; en DB3
un único valor con decimal, 36,5 g). En los estanques académicos (media 9 g, solo 7 valores
distintos: 6–12 g) el redondeo implica un error de hasta ±0,5 g (5,6 %), con desviación típica
≈ 0,29 g (≈ 3,2 %). Es un **suelo de error** en la variable objetivo: ningún modelo puede ser más
preciso que eso en DB4/DB5. La longitud se midió con 0,1 cm en DB2/DB3 y con 0,01 cm en DB1/DB4/DB5:
distinto instrumento o protocolo según la DB.

**4. Relación longitud–peso.** No es una sola nube homogénea: hay **dos grupos separados**,
granjas (10–14,4 cm; 19–41 g) y estanques académicos (7,25–9 cm; 6–12 g). Solo 3 ejemplares de
granja caen fuera de su grupo (DB2_S43: 4,0 cm/1 g; DB2_S44: 6,4 cm/6 g; DB3_S45: 7,5 cm/9 g).
DB1 está **desplazada**: a igual peso medio (≈ 31 g) mide ≈ 0,9 cm más que DB2/DB3. La correlación
global (Pearson 0,948; log 0,973) está **inflada por la separación entre grupos**; dentro de cada DB
baja a 0,79–0,92.

**5. Cefalotórax.** Correlación con la longitud 0,86 (global) y 0,82–0,91 dentro de cada DB.
Con el peso correlaciona menos que la longitud (0,78 frente a 0,96). Se espera poco valor añadido en
E02. Matiz: en DB2/DB3 el cefalotórax tiene mejor resolución (0,01 cm) que la longitud (0,1 cm),
así que podría aportar algo ahí. Se comprobará en 02 comparando E01 y E02 sobre los mismos 148 ejemplares.

**6. Cambio de distribución.** Académico (7,25–9,0 cm) y granja 1 (10,4–14,4 cm) **no se
solapan**. Con granja 2 solo hay solapamiento gracias a 3 ejemplares (el 90 % central de granja 2
va de 10,1 a 12,1 cm). Consecuencias para `02_regresion`:
- Evaluación principal: validación cruzada repetida por `specimen_id`, estratificada por DB.
- Prueba de transferencia más limpia: **DB2 ↔ DB3** (misma granja, distinto ciclo).
- Granja 2 → granja 1: transferencia entre granjas, con extrapolación parcial (granja 1 llega a 14,4 cm).
- Granjas ↔ académico: es **extrapolación**, no generalización; se reporta solo como tal.

**7. Pendiente b.** **No es estable**: 1,77 (DB1), 3,14 (DB2), 2,73 (DB3), 2,64 (DB4), 2,52 (DB5).
La b de DB2 depende de sus dos ejemplares pequeños (sin ellos: 2,48). La b global (3,40) mezcla
la diferencia entre grupos con la relación dentro de cada grupo; dentro de los grupos ronda 2,4–2,6.
Dentro de cada DB el error residual en escala log es del 6–11 %, así que el peso individual
predicho tendrá un error típico de ese orden aun con el modelo correcto.
Implicación: un único modelo global con a y b fijos estará sesgado lote a lote. **Este es
justamente el caso que la conciliación con el peso agregado (M3/M4) puede corregir**, porque
reajusta el nivel de cada lote. Hipótesis para 03: el mayor beneficio del método híbrido vendrá de
corregir ese sesgo por lote, no de mejorar el modelo individual.

**Otros datos útiles.** 150 de 170 ejemplares tienen al menos una imagen completa (DB1 18/22,
DB2 49/58, DB3 43/50, DB4 20/20, DB5 20/20): es el n máximo para la etapa visual F0.5.9.

### 2026-12-13 — 02_regresion preparado
- Creado `notebooks/02_regresion.ipynb` (F0.5.4), sin salidas. Se probó dos veces en una copia fuera del
  proyecto: corre de principio a fin en unos 3 minutos, sin errores, y la partición y la selección de
  modelos salen idénticas en las dos ejecuciones.
- Diseño (según la guía, pág. 6 y 8, y las conclusiones del 01):
  - Partición fija: 25 % de los 170 ejemplares como test final, estratificado por DB, semilla 42 →
    `data/processed/particiones.csv` (la reutilizará el notebook 03). Si el archivo ya existe, solo se
    comprueba que coincide; nunca se sobrescribe con una partición distinta.
  - Modelos: media, lineal, alométrico (log-log + corrección de Duan), SVR, Random Forest y LightGBM.
    Los hiperparámetros se eligen con CV interna dentro de cada entrenamiento.
  - Evaluación: CV 5 × 5 en desarrollo, estratificada por DB, con comprobación de que no se cruza ningún
    `specimen_id`. M1 y M2 se eligen por el MAE en gramos con la regla de un error estándar (a igualdad
    práctica, el modelo más sencillo), y la elección se guarda antes de mirar el test.
  - Análisis: sesgo por DB de un modelo global (hipótesis M3/M4), E01_148 vs E02 pareado (valor del
    cefalotórax), sensibilidad a atípicos (excluidos solo del entrenamiento, con el criterio recalculado
    en cada pliegue) y transferencia entre DB (con el rango central p5–p95 para no esconder la extrapolación).
- Aviso de método detectado en la prueba: el modelo lineal puede predecir pesos negativos para el
  ejemplar de 4 cm. El notebook los cuenta (`pred ≤ 0`); hay que decidirlo antes de la conciliación en 03.
  La regla de selección no se cambió tras ver los resultados de prueba.
- Pendiente: ejecución oficial y respuestas a la sección 10 del notebook.

---

## Conclusiones (completar al final)

- Qué se ejecutó:
- Métodos que funcionaron mejor:
- Qué no funcionó:
- Limitaciones:
- Evidencia de ausencia de fuga de datos:
- Recomendación: continuar / reformular / detener la IA híbrida
