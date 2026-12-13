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

### 2026-12-13 — 02_regresion ejecutado
- Ejecutado: `02_regresion.ipynb` completo (13:02, 186 s, Python 3.12.14, seed 42). Los resultados son
  idénticos byte a byte a las dos ejecuciones de prueba: partición y métricas reproducibles.
- Partición: 127 dev / 43 test (E02: 110 / 38). El test no contiene los 3 ejemplares pequeños de DB2
  (4,0 / 6,4 / 7,5 cm), que quedaron en dev.
- Fuga: 25 pliegues × 3 experimentos (+ 75 de sensibilidad) comprobados sin cruce de `specimen_id`;
  dev y test disjuntos.

**1. Ganador en CV.** E01: M1 = `lineal` (MAE 2,69 g), M2 = `random_forest` (2,13 ± 0,03 g).
E01_148 y E02: M1 = `alometrico`, M2 = `svr`. Los tres modelos flexibles (SVR, RF, LightGBM) empatan en
la práctica (diferencias ≤ 0,05 g, del orden del ruido entre repeticiones), pero todos superan a lineal y
alométrico en ~0,5 g (≈ 20 %), muy por encima del ruido. En E01 el alométrico es el peor modelo con
predictores (2,82 g) por un solo motivo: sobrestima DB1 un +21,6 %. Sin DB1 (E01_148) queda cerca del mejor (1,94 g).

**2. Cefalotórax.** No aporta. Comparación pareada E02 − E01_148: todos los IC 95 % incluyen el 0
(SVR −0,08 g [−0,22; +0,05]; RF −0,005 g). Basta con la longitud, que es la medida más fácil de obtener por visión.

**3. Sesgo por DB.** Con el modelo lineal el sesgo por lote es grande: DB1 +10,8 %, DB2 −6,6 %,
DB3 −4,2 %, DB4 +23,8 %, DB5 +29,0 %. Los modelos flexibles lo eliminan en DB2–DB5 (±2 %), pero **no en DB1**:
RF +7,7 %, SVR +8,0 %, LightGBM +7,1 %, alométrico +21,6 %. DB1 es la granja con otra relación longitud–peso
(01, pregunta 4). Hipótesis refinada para 03: la conciliación con peso agregado aporta poco cuando el lote
se parece al entrenamiento, y mucho cuando el lote viene de un origen con otra relación longitud–peso, que
es el caso normal en planta (cada lote, un proveedor). Implicación de diseño para 03: formar los grupos
sintéticos **dentro de una misma DB** (un lote real es homogéneo); mezclar DB en un grupo promedia los
sesgos y escondería justo el efecto que se quiere medir.

**4. Test vs CV.** El test sale algo mejor que la CV en todos los modelos (RF 1,92 g [1,48; 2,40] vs
2,13 g; lineal 2,31 vs 2,69 g), dentro de los IC. Explicación probable: los ejemplares extremos están en dev,
no en test. No hay señal de sobreajuste en la selección. SVR es el mejor en test (1,65 g), pero la
selección ya estaba fijada con la CV y no se cambia. Todos los modelos sobrestiman algo el test (sesgo +0,15 a +1,15 g).

**5. Transferencia.** Misma granja, otro ciclo (DB2 ↔ DB3): 6–8 % de MAE relativo, igual que dentro de
la CV (~8 %): transfiere bien. DB4 ↔ DB5: 5–6 %. **Entre granjas el modelo apenas mejora a la media**:
granja 1 → granja 2, media 12,3 % frente a 11,7–15,6 % de los modelos; granja 2 → granja 1, media 12,7 %
frente a 11–12 % (alométrico 23,5 %). La longitud sola no basta para predecir el peso de otra granja,
porque su relación longitud–peso está desplazada. Es el argumento más fuerte para calibrar con el peso
agregado del lote. Extrapolación (sin solapamiento de tallas): ningún modelo es aceptable. Granjas →
académico: SVR 17 %, alométrico 35 %, RF 45 %, lineal 83 %, LightGBM 113 %. Académico → granjas: alométrico
32 %, lineal 41 %, SVR/árboles 62–69 % (se quedan planos en el máximo visto). El alométrico es el más
robusto en ambas direcciones. Para la app: si la talla estimada cae fuera del rango de entrenamiento,
enviar a pesaje manual (es la regla de M5 de la guía).

**6. Atípicos.** Quitarlos del entrenamiento cambia el MAE entre −0,04 y +0,006 g: despreciable. Se mantienen.

**7. Pesos imposibles.** Solo el modelo lineal predice pesos ≤ 0 (1–2 por repetición en la CV: el
ejemplar de 4 cm, hasta −19 g). Ni RF ni SVR producen ninguno. Propuesta para 03: M1 = lineal se usa
solo como referencia de error individual; la conciliación (M3/M4) se aplica sobre M2. Si se concilia M1,
recortar a un mínimo positivo y documentarlo. **Decisión pendiente del equipo.**

**8. Suelo de error.** En DB4/DB5 el MAE de RF es 0,65 / 0,81 g, unas 2,5–3 veces el error de redondeo
esperado (≈ 0,25 g de MAE). El redondeo al gramo pesa, pero no domina el error.

**9. Decisión para 03 (propuesta).** Experimento E01 (solo longitud). M2 = `random_forest`, elegido por
la regla. Nunca predice pesos negativos, pero no extrapola: combinarlo con la regla de fuera de rango.
M1 = `lineal`, como referencia. Grupos sintéticos dentro de cada DB, con el test fijo de `particiones.csv`.
Además de los grupos de test, probar la conciliación en un escenario de transferencia entre granjas,
donde el sesgo por lote es real.

### 2026-12-13 — 03_hibrido_selectivo preparado
- Creado `notebooks/03_hibrido_selectivo.ipynb` (F0.5.5–F0.5.8), sin salidas. Se probó en una copia fuera del
  proyecto: corre de principio a fin en unos 2 minutos, sin errores, y dos ejecuciones dan resultados idénticos
  byte a byte. Conserva intactas las filas del 02 en `metricas.csv` y `predicciones.csv`.
- Diseño (guía, pág. 7–8, y decisiones del 02):
  - E01, M1 = `lineal`, M2 = `random_forest` (leídos de `seleccion_modelos_02.json`), partición de `particiones.csv`.
  - Métodos M0–M5 de la guía, más **M3_M1** (lineal + conciliación proporcional), para comprobar si con
    conciliación basta el modelo sencillo. Para conciliar M1 se recorta a 0,5 g (decisión pendiente del 02,
    pregunta 7); M1 sin conciliar queda como referencia.
  - Lotes sintéticos de ≈ 5 ejemplares **dentro de cada DB**, disjuntos en cada repetición.
  - Calibración solo en `dev`: CV agrupada (`StratifiedGroupKFold`, 5 × 5) que retira lotes enteros, de modo que
    el modelo nunca vio a ningún integrante del lote. De ahí salen β de M4, los intervalos conformales
    (relativos, al 90 %) de M2, M3 y M4 calibrando el procedimiento completo, y la elección del mejor híbrido
    (M3 salvo que M4 mejore más de 1 EE). Todo se guarda en `seleccion_03.json` antes del test.
  - Clases ilustrativas: conteos de piezas por kg de camarón entero (20/30 … >150), fijadas antes de evaluar.
  - Test: 30 agrupaciones con semilla fija. Robustez: tamaño de lote (3/5/10), ruido en la longitud
    (σ 0–0,5 cm) y error de la balanza del total (σ 0–5 %). Transferencia entre granjas con lotes de hasta 25.
- **Cambio de método durante la preparación (documentado por transparencia):** en la primera prueba, la regla M5
  pesaba el 100 % de los ejemplares. Hay dos causas estructurales, que también se ven en `dev`: (1) un intervalo
  al 90 % (±16 %) es casi tan ancho como una clase (30/40 va de 25 a 33,3 g); (2) la semiamplitud no se reducía
  al ir pesando, aunque con el peso total exacto el último pendiente queda determinado. Corrección: `q` se
  calibra en `dev` según el número de pendientes (con 1 pendiente, q = 0), y la regla se informa al 90 %
  (la de la guía, principal) y, como sensibilidad, al 80 % y al 50 %. Esa prueba se hizo en una copia temporal
  que incluía el test. No se cambió nada más: ni la regla de selección, ni las clases, ni los tamaños de lote.
- Pendiente: ejecución oficial y respuestas a la sección 10 del notebook.

### 2026-12-13 — 03_hibrido_selectivo ejecutado
- Ejecutado: `03_hibrido_selectivo.ipynb` completo (15:05, 103 s, Python 3.12.14, seed 42). Resultados idénticos
  byte a byte a las ejecuciones de prueba (9 CSV + `seleccion_03.json`).
- Fuga: 25 pliegues de la CV agrupada en dev sin cruce de ejemplares ni de lotes; ningún lote validado pertenece
  a una DB ausente del entrenamiento. Calibración y elección del híbrido guardadas antes del test.
- Lotes: 24 por repetición en dev y 8 en test (tamaño medio 5,3–5,4).

**1. Conciliación vs. modelo individual.** En test, M3 (híbrido elegido) baja el MAE de M2 de 1,92 a 1,70 g
(−0,22 g, IC 95 % [−0,46; −0,002]; mejora el 60 % de los ejemplares). Es una mejora pequeña y el IC roza el 0;
además, el bootstrap por ejemplares es algo optimista porque los ejemplares de un lote no son independientes.
En dev es igual: 2,07 → 1,80 g. Frente a M0 (que también usa el peso total) la mejora es clara: 2,64 → 1,70 g
(IC [−1,54; −0,40]). El error de clase baja de 25,6 % (M2) a 22,6 % (M3) y el F1 macro sube de 0,67 a 0,77.

**2. Sesgo por lote.** Con lotes de una sola DB, el sesgo medio por DB de M0/M3/M4 es 0 **por construcción**
(el lote suma su peso real), así que no prueba nada por sí solo. La evidencia está en el error: en DB1, la granja
desplazada, el MAE relativo pasa de 11,3 % a 7,8 % en dev y de 7,7 % a 4,1 % en test. En las demás DB la mejora
es pequeña (DB2 7,4 → 6,7 %, DB4 8,9 → 7,1 % en test), y en DB5 empeora algo en test (7,6 → 8,2 %; solo 5
ejemplares). Confirma la hipótesis del 02: la conciliación rinde donde hay sesgo de lote.

**3. M3 vs. M4.** Se eligió M3: en dev, M4 no lo mejora (1,806 frente a 1,795 g; 1 EE = 0,034 g). β = 0,77.
En test, M4 tampoco gana (1,72 g; diferencia con M2 sin IC claro). La ponderación por incertidumbre no aporta
con estos datos.

**4. ¿Basta el modelo sencillo?** Sí, y es el hallazgo más llamativo. **M3_M1** (lineal recortado a 0,5 g +
conciliación) es el mejor método en todas las evaluaciones: dev 1,65 g, test 1,58 g (−0,34 g frente a M2,
IC [−0,65; −0,03]), y en transferencia 6,7 % y 6,2 %, frente a 8,5 % y 10,7 % de M3. Explicación probable:
el Random Forest aplana las diferencias de talla dentro de un lote, y la conciliación solo corrige el nivel.
El lineal conserva la pendiente y la conciliación le quita el sesgo. **No se adopta todavía:** no era candidato
en la regla fijada antes de evaluar (M3 vs. M4). Propuesta: tomarlo como hipótesis principal para la siguiente
fase y confirmarlo con datos nuevos (mini-dataset propio).

**5. Incertidumbre.** Intervalos relativos al 90 %: ±17,5 % (M2), ±16,3 % (M3), ±16,4 % (M4). Cobertura:
- Test: 95,4 / 94,9 / 95,0 %, algo conservadora frente al 90 % nominal (n = 43).
- Transferencia, sin calibrar en la granja de destino: M2 baja a 67–68 %; M3/M4 la recuperan en parte
  (80–87 %), porque la conciliación elimina el desplazamiento de nivel.

**6. Pesaje selectivo (test, lotes de ≈ 5).**
- Regla al 90 % (la de la guía): pesa el 82 % y deja 0 errores. En la práctica pesa todos menos uno, porque un
  intervalo de ±16 % es casi tan ancho como una clase. Ahorro real: un pesaje por lote.
- Al 80 %: pesa el 78 %, sin errores de clase.
- Al 50 %: pesa el 62 % con 1,1 % de error de clase, frente al 6,8 % de la revisión aleatoria con el mismo número
  de pesajes (en dev: 56 % pesado, 4,1 % frente a 9,2 %).
- **La prioridad gana claramente al azar** a igual presupuesto (curva: con ~37 % pesado, 9,3 % frente a 15,5 % de
  error de clase; MAE 0,87 frente a 1,02 g).
- La actualización del peso residual aporta sobre todo en gramos: con cualquier presupuesto, el MAE es menor que
  pesar sin conciliar (con ~19 % pesado, 1,38 frente a 1,64 g). En error de clase, pesar sin conciliar gana con
  1 pesaje por lote (14,5 % frente a 18,4 %), pero el híbrido gana desde ~35 % pesado.
- Pesar todo nunca hace falta: con el peso total exacto, el último ejemplar queda determinado.

**7. Robustez.**
- Tamaño de lote: con lotes más pequeños el híbrido se equivoca menos (MAE de M3 1,53 / 1,70 / 1,78 g con ≈ 3 /
  5 / 10), porque el peso total informa más por ejemplar.
- Ruido en la longitud: la ventaja de M3 sobre M2 se mantiene en MAE (1,73 frente a 1,96 g con σ = 0,1 cm;
  1,93 frente a 2,19 g con 0,3 cm), pero con σ = 0,5 cm el MAE de M3 (2,42) se acerca al de M0 (2,64) y la
  cobertura cae al 81 %. En error de clase, la ventaja desaparece ya con σ = 0,1 cm (27,3 % frente a 26,3 %).
  **Requisito para la visión: error típico de longitud ≤ 0,2–0,3 cm** (≈ 2–3 % de un camarón de granja).
- Balanza del total: hasta σ = 2 % apenas afecta (MAE de M3 1,74 g); con 5 % (2,00 g) M3 ya es peor que M2
  (1,92 g). **La balanza del lote debe tener un error menor de ~2–4 %.**

**8. Transferencia entre granjas.** El híbrido mejora mucho a M2, que aquí es peor que la media:
- granja 2 → granja 1: MAE relativo 12,4 % (M2) → 8,5 % (M3); M0 11,8 %. 23 % de los ejemplares de destino
  quedan fuera del rango de longitudes de origen.
- granja 1 → granja 2: 15,6 % → 10,7 % (M3), 10,1 % (M4); M0 12,1 %. 8 % fuera de rango.
- El tamaño de lote apenas cambia el resultado (≈ 5 a 25: 8,5 → 8,9 %).
- En error de clase, M3 (38–45 %) no mejora a M0 (32–37 %): sin un buen modelo individual, la conciliación
  corrige el total pero no ordena bien los ejemplares. M3_M1 sí lo hace (22–27 %).
- Con lotes grandes, la regla al 90 % pesa el 90–96 %, porque `q` solo está calibrado hasta 6 pendientes y se
  extrapola. La regla al 50 % deja 0–3 % de error de clase, frente al 5–12 % de la revisión aleatoria.

**9. Limitaciones.**
- Lotes pequeños (≈ 5–25) frente a ~100 ejemplares en una muestra de planta.
- Peso total simulado (suma de pesos reales, sin error salvo en la prueba de robustez).
- Longitudes manuales, no medidas por visión.
- Clases ilustrativas, no validadas con una planta.
- Test pequeño (43 ejemplares; 5 en DB1, DB4 y DB5) y bootstrap optimista por la dependencia dentro del lote.
- Camarón de cultivo vivo o recién muerto, no poscosecha.
- La regla M5 se revisó durante la preparación (ver entrada anterior).

**10. Recomendación: continuar, reformulando.** La conciliación con el peso del lote funciona y es más útil
justo donde el modelo individual falla (otra granja u otro proveedor). El pesaje selectivo por prioridad gana al
azar. Pero el ahorro de pesajes es modesto mientras el error individual sea de ±15 %. Reformulación propuesta:
1. Base = lineal (o alométrico) + conciliación: hipótesis a confirmar.
2. Medir el error real de longitud por visión frente al requisito de ≤ 0,2–0,3 cm.
3. Obtener un peso agregado real con un mini-dataset propio de bandejas con regla y peso total.
4. Usar la regla de pesaje con un nivel de intervalo acordado con el usuario (el 50 % equilibra pesajes y errores).

### 2026-12-13 — 04_eda_imagenes preparado
- Imágenes del dataset descomprimidas en `data/raw/DATASET/` (fuera de git). Inventario comprobado al listar:
  490 / 2.002 / 1.719 / 635 / 661 = 5.507 fotos, igual que el artículo; los 170 ejemplares tienen fotos.
  Un nombre no estándar: `DB1/S20_20.png` (S mayúscula).
- Datos del artículo del dataset (Data in Brief 2024) que condicionan el análisis:
  - 640 × 480 px; webcam Logitech C920 en DB3 y cámara Raspberry Pi HQ en las demás.
  - Un camarón por foto, en un recipiente con 10 cm de agua (de estanque en DB1, turbia).
  - Más de 20 fotos automáticas por ejemplar, cada 1–2 s.
  - **Sin referencia de escala ni altura de cámara declarada. Sin anotaciones.**
  - DB5 se fotografió de noche; los camarones de DB4/DB5 estaban total o parcialmente muertos.
- Creado `notebooks/04_eda_imagenes.ipynb` a partir de lo que propuso el equipo (desenfoque, iluminación,
  resolución mínima, duplicados y si el camarón sirve):
  - inventario;
  - medidas de calidad;
  - segmentación clásica sin entrenamiento (fondo local + umbral robusto), revisada con hojas de contacto;
  - duplicados exactos y casi iguales, incluido el caso DB4_S4 / DB4_S6;
  - marcas por imagen;
  - comparación con `COMPLETE SHRIMP IMAGES`;
  - comprobación de escala px ↔ cm por DB (solo `dev`);
  - ejemplares que conservan fotos aptas;
  - muestra de 200 fotos para etiquetado manual a ciegas, con medida de acuerdo.
- Decisiones:
  - Sin dependencias nuevas (Pillow y SciPy ya estaban instaladas).
  - Umbrales provisionales: no se calibran hasta tener el etiquetado manual.
  - Los camarones casi transparentes se tratan como un problema de **visibilidad**, no de edad. Excluir
    DB4/DB5 queda como decisión de alcance del equipo.
  - CLIP (clasificación por texto) se deja para un notebook 05, solo para las marcas que fallen, usando el
    etiquetado manual como verdad.
- **No se ejecutó** (a pedido del equipo): solo se comprobó estáticamente (sintaxis, nombres definidos,
  estructura). La ejecución oficial la hace el equipo; puede tardar varios minutos (5.507 fotos).

---

## Conclusiones (completar al final)

- Qué se ejecutó:
- Métodos que funcionaron mejor:
- Qué no funcionó:
- Limitaciones:
- Evidencia de ausencia de fuga de datos:
- Recomendación: continuar / reformular / detener la IA híbrida
