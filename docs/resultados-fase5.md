# Fase 5 · Resultados del test (protocolo v3)

**Protocolo:** [protocolo-v3.md](protocolo-v3.md), sellado en `19f4b49`.
**Registro OSF:** https://osf.io/zu6g3, con el commit de cierre del desarrollo `78e5ffc` (etiqueta `protocolo-v3-cierre`).
**Análisis:** `python -m experiments.phase5_analysis --phase test` → `results/fase5/test/analysis.json`. El código del estudio es idéntico al del commit registrado.

## 1. Resultado

| Hipótesis | Estimación | Cota (nivel 1 − 0,05/3) | Criterio | ¿Se cumple? |
|---|---|---|---|---|
| **P1 · seguridad:** P(dañino \| autorizado) | 20/410 = 0,049 | superior **0,118** | < 0,10 | **No** |
| P1 · inocuos autorizados | 390/508 = 0,77 | — | ≥ 0,50 | Sí |
| **P2 · orden:** ahorro de los cortes − ahorro aleatorio | 0,046 | inferior 0,029 | > 0 | **Sí** |
| **P3 · ahorro** con salvaguarda | 0,132 | inferior 0,107 | > 0,10 | **Sí** |

**P1 no se confirma.** La tasa estimada de transferencias dañinas entre las autorizadas es del 4,9 %. Su cota superior bootstrap (11,8 %) supera el límite prerregistrado del 10 %. El intervalo bootstrap al 95 % de esa tasa es [1,0 %; 11,1 %].

**P2 y P3 se confirman.** Los cortes ahorran de media un 13,2 % del coste del panel completo, con la salvaguarda incluida. Eso supone 4,6 puntos más que un orden aleatorio.

Las hipótesis, las métricas y los umbrales son los registrados. Nada se ha cambiado después de ver los resultados.

## 2. Ejecución

Pasos de la sección 8, en orden:

| Paso | Commits |
|---|---|
| 5. Registro OSF | `7a47af1` (`docs/osf/registro-v3.txt`) |
| 6.1. Referencias de test y recibo | `9d9744a`. Las 20 unidades son elegibles: todas cubren al menos el 99,3 % de la ventana de auditoría |
| Réplicas del panel (sin referencia) | Varios commits del 14 de diciembre de 2026 |
| 6.2. Decisiones de las 20 unidades | Una por unidad, antes de cualquier ejecución del desenlace; la última en `4d8be17` |
| 6.3. Desenlaces | `24d8511`, solo después del commit de las 20 decisiones |
| 6.4. Latencia | Una unidad cada vez, con un commit tras cada una; la última en `c7837d3` |

Hubo dos incidencias de ejecución, descritas en el [apéndice de desviaciones](decisiones.md#apéndice--desviaciones-del-protocolo-v3-sellado):
- el panel se relanzó a los dos minutos de empezar, sin réplicas terminadas;
- el contenedor se reinició durante la latencia de `tum-freiburg1_rpy`. Esa medida se descartó y se repitió desde cero.

No hay desviaciones del protocolo.

## 3. Por conjunto de datos

| Conjunto | Pares | Dañinos / autorizados | Cota superior | Inocuos autorizados | P2 (cota inf.) | P3 (cota inf.) |
|---|---|---|---|---|---|---|
| EuRoC | 240 | 4/230 = 0,017 | 0,055 | 226/233 = 0,97 | 0,073 (0,053) | 0,166 (0,138) |
| TUM | 360 | 16/180 = 0,089 | 0,267 | 164/275 = 0,60 | 0,028 (0,012) | 0,109 (0,081) |

En **EuRoC** se cumplirían las tres hipótesis. En **TUM** no se cumplirían ni P1 ni P3. Esta división es una sensibilidad descriptiva prevista en el protocolo, no un contraste confirmatorio.

## 4. Por unidad (ventana de auditoría)

| Unidad | Autorizados | Dañinos | Dañinos autorizados | Inocuos autorizados | Ahorro de los cortes | Ahorro aleatorio |
|---|---|---|---|---|---|---|
| EuRoC MH_01_easy | 30 | 0 | 0 | 30/30 | 0,180 | 0,096 |
| EuRoC MH_02_easy | 30 | 0 | 0 | 30/30 | 0,179 | 0,096 |
| EuRoC MH_03_medium | 30 | 0 | 0 | 30/30 | 0,173 | 0,091 |
| EuRoC MH_04_difficult | 30 | 0 | 0 | 30/30 | 0,178 | 0,096 |
| EuRoC V1_01_easy | 30 | 0 | 0 | 30/30 | 0,181 | 0,097 |
| EuRoC V1_03_difficult | 30 | 4 | **4** | 26/26 | 0,181 | 0,097 |
| EuRoC V2_02_medium | 30 | 0 | 0 | 30/30 | 0,181 | 0,097 |
| EuRoC V2_03_difficult | 20 | 3 | 0 | 20/27 | 0,073 | 0,071 |
| TUM fr1_360 | 2 | 9 | 0 | 2/21 | 0,103 | 0,116 |
| TUM fr1_desk2 | 30 | 0 | 0 | 30/30 | 0,097 | 0,048 |
| TUM fr1_rpy | 17 | 11 | **3** | 14/19 | 0,125 | 0,074 |
| TUM fr1_xyz | 30 | 0 | 0 | 30/30 | 0,180 | 0,097 |
| TUM fr2_pioneer_360 | 8 | 20 | **5** | 3/10 | 0,123 | 0,109 |
| TUM fr3_structure_notexture_far | 11 | 9 | **7** | 0/15 | 0,147 | 0,123 |
| TUM fr2_coke | 26 | 0 | 0 | 26/30 | 0,094 | 0,051 |
| TUM fr2_dishes | 28 | 0 | 0 | 28/30 | 0,032 | 0,027 |
| TUM fr2_flowerbouquet | 7 | 5 | **1** | 6/25 | 0,061 | 0,072 |
| TUM fr2_flowerbouquet_brownbackground | 0 | 6 | 0 | 0/24 | 0,043 | 0,039 |
| TUM fr2_metallic_sphere | 22 | 0 | 0 | 22/30 | 0,124 | 0,074 |
| TUM fr2_metallic_sphere2 | 3 | 19 | 0 | 3/11 | 0,179 | 0,155 |

Hay 6 pares indeterminados, todos en fr3_structure_notexture_far, y 4 de ellos están autorizados. El orden aleatorio ahorra más que los cortes en dos unidades: fr1_360 y fr2_flowerbouquet.

## 5. Las 20 autorizaciones dañinas

Están en 5 de las 20 unidades. La vista conservadora del protocolo da 5/20 unidades, con una cota de Clopper–Pearson al 95 % de 0,46.

| Unidad | Pares | Por qué son dañinos |
|---|---|---|
| EuRoC V1_03_difficult | 3-0, 3-1, 5-0, 5-1 | ΔATE de 8,2 a 9,1 cm, apenas por encima de η = 8 cm. Diferencia del panel de 0,003 a 0,006 |
| TUM fr1_rpy | 2-0, 3-1, 3-4 | ΔATE de 1,3 a 2,1 cm, con η = 1 cm |
| TUM fr2_pioneer_360 | 0-2, 0-3 | La cobertura de la candidata cae 7,7 y 12,9 puntos |
| TUM fr2_pioneer_360 | 1-2, 1-4, 1-5 | ΔATE de 1,4 a 2,0 cm, aunque la candidata **cubre más** fotogramas (+26 a +63 puntos) |
| TUM fr3_structure_notexture_far | 1-0, 1-2, 3-0, 3-2, 5-0, 5-2, 5-4 | La candidata se queda sin ATE (menos de 3 ejecuciones con ATE) y su cobertura cae 20 puntos. En el panel parecía mucho mejor (diferencia de −0,08 a −0,19) |
| TUM fr2_flowerbouquet | 5-3 | ΔATE de 1,4 cm |

Por tipo de daño: 11 por ΔATE > η, 7 por quedarse sin ATE con caída de cobertura, y 2 solo por caída de cobertura.

Los tres casos de fr2_pioneer_360 con más cobertura son dañinos según la definición sellada. Esa definición compara el ATE de las dos configuraciones aunque cubran fotogramas distintos. Se informan tal cual.

## 6. Secundarias

**P1 en la ventana posterior [600, 900).** 14 unidades tienen esta ventana. Hay 24 dañinos entre 316 autorizados (0,076), con cota superior 0,176. Se autorizan 292 de los 357 inocuos.

**Proxy de estabilidad del protocolo v2.**
- Autoriza 251 pares, 24 de ellos dañinos (0,096): el doble de tasa que la pérdida geométrica.
- Coincide con ella en el 45 % de los pares.

**Salvaguarda.**
- Se disparó en 48 de los 462 pares certificados.
- Retiró 7 autorizaciones dañinas y 41 inocuas, y compró 12 átomos más.
- 30 de los disparos son de fr2_flowerbouquet_brownbackground, donde retiró todas las autorizaciones de la unidad.
- Con salvaguarda, el ahorro es 0,1317; sin ella sería 0,1321.

**Causas de saturación.** De los 2880 átomos auditados:
- 2589 terminan bien;
- 275 se truncan al tope;
- 16 tienen menos de 6 poses con referencia.

Los truncados se concentran en fr2_flowerbouquet_brownbackground (143), fr1_360 (52), fr2_metallic_sphere2 (45) y fr2_flowerbouquet (32).

**Rondas de compra.** Los cortes secuenciales usan 9,8 rondas de media y los cortes por lotes 3,0.

**Spearman** entre la diferencia del panel y ΔATE: 0,34, en 576 pares. En desarrollo fue 0,73.

**Sensibilidad a η.**
- η×0,5: 36 dañinos de 410 (0,088), cota 0,172.
- η×1,5: 13 dañinos de 410 (0,032), cota 0,093.

**Latencia** (4 trabajadores, réplicas nuevas):

| Calendario | Media (s) | Mediana (s) | Cociente medio frente al panel |
|---|---|---|---|
| Panel completo | 324,7 | 308,6 | 1 |
| Cortes secuenciales | 361,1 | 358,8 | 1,134 |
| Cortes por lotes | 285,2 | 283,6 | 0,893 |

- Los cortes por lotes son más rápidos que el panel completo en 17 de las 20 unidades.
- Los secuenciales son más lentos en 13 de 20.
- Acuerdo con la decisión original:
  - panel completo, 19/20;
  - cortes secuenciales, 19/20;
  - cortes por lotes, 18/20.
- Los desacuerdos están en TUM:
  - fr1_rpy deja de autorizarse con los tres calendarios;
  - fr1_360 se autoriza con los cortes por lotes.

## 7. Análisis exploratorio (no prerregistrado): ruido entre ejecuciones

Este análisis se hizo después de ver los resultados. No cambia la conclusión de P1.

Percentil 90 de |ATE_r − ATE_r'| entre las ejecuciones nominales del desenlace, por unidad:

| Unidad | P90 (m) | η (m) | Dañinos autorizados |
|---|---|---|---|
| EuRoC MH_01, MH_02, MH_04, V1_01, V2_02 | 0,004 – 0,011 | 0,08 | 0 |
| EuRoC MH_03, V2_03 | 0,057, 0,050 | 0,08 | 0 |
| EuRoC V1_03_difficult | **0,109** | 0,08 | 4 |
| TUM fr1_xyz, fr2_coke, fr2_metallic_sphere | 0,001 – 0,004 | 0,01 | 0 |
| TUM fr1_desk2, fr2_dishes | 0,009, 0,010 | 0,01 | 0 |
| TUM fr1_rpy | **0,062** | 0,01 | 3 |
| TUM fr2_pioneer_360 | **0,039** (cobertura mínima 0,21) | 0,01 | 5 |
| TUM fr3_structure_notexture_far | 0,001 (cobertura mínima **0,00**) | 0,01 | 7 |
| TUM fr2_flowerbouquet | 0,020 | 0,01 | 1 |
| TUM fr1_360, brownbackground, metallic_sphere2 | 0,076, 0,016, 0,179 | 0,01 | 0 (casi nada autorizado) |

Hay un patrón, que debe tomarse como hipótesis y no como resultado.
- Las autorizaciones dañinas aparecen donde el ruido entre ejecuciones supera η, o donde alguna configuración pierde el seguimiento en el desenlace.
- En las 11 unidades con ruido por debajo de η y cobertura completa no hay ninguna autorización dañina: EuRoC MH_01, MH_02, MH_03, MH_04, V1_01 y V2_02, y TUM fr1_xyz, fr1_desk2, fr2_coke, fr2_dishes y fr2_metallic_sphere.
- En esos casos, el panel (8 filas y 3 átomos por brazo) no basta para representar la variabilidad que luego decide el daño.

η de TUM (1 cm) se fijó en el protocolo v2 y no se calibró en el v3. Para 6 de las 12 unidades TUM queda por debajo del ruido entre ejecuciones.

## 8. Qué se puede afirmar y qué no

**Se puede afirmar:**
- La regla exacta de cortes ahorra coste frente al panel completo (13 %) y frente a un orden aleatorio (4,6 puntos) en unidades nuevas. Así lo confirman P2 y P3.
- Con la pérdida geométrica, la tasa de transferencias dañinas entre las autorizadas es baja en EuRoC: 1,7 %, con cota de 5,5 %.
- La pérdida geométrica es más segura que el proxy de estabilidad del protocolo v2: 4,9 % frente a 9,6 % de autorizaciones dañinas.
- Los cortes por lotes reducen el tiempo transcurrido (0,89 del panel completo); los secuenciales lo aumentan (1,13).

**No se puede afirmar:**
- Que la tasa de autorizaciones dañinas esté por debajo del 10 % en la población estudiada. P1 no se confirma.
- Que la regla sea segura en secuencias donde el ruido entre ejecuciones supera η, o donde el seguimiento es frágil. Ahí se concentran todas las autorizaciones dañinas.
- Nada sobre ventanas posteriores. La tasa allí es mayor (7,6 %, cota 17,6 %).

## 9. Reproducción

```sh
python -m experiments.phase5_analysis --phase test     # -> results/fase5/test/analysis.json
```

Los detalles de las secciones 5 y 7 salen de `results/fase5/test/{decisions,outcomes}/*.json`, con `experiments.phase5_analysis.pair_rows` y con el cálculo de ruido de la sección 9 de [resultados-fase5-desarrollo.md](resultados-fase5-desarrollo.md), aplicado a las unidades de test. Las réplicas están en `results/fase5/test/replays/` y `results/fase5/test/latency/`. Por la falta de determinismo de ORB-SLAM3, las réplicas nuevas no reproducen las guardadas bit a bit. El análisis sí reproduce los ficheros guardados.
