# Manuscrito

`main.tex` es el manuscrito, en inglés, con la plantilla `IEEEtran` (modo `journal`) de IEEE Transactions on Robotics. El resto del proyecto sigue en español. Última revisión: 15 de diciembre de 2026.

**Revista de destino: Robotics and Autonomous Systems (Elsevier), decisión D11.** La versión que se envía es la de [ras/](ras/). `ras/make.py` la genera desde `main.tex`, que sigue siendo la única fuente del texto, con la clase `elsarticle` (48 páginas en formato *preprint*). `ras/package.sh DIRECTORIO` construye el paquete de envío:

- el manuscrito en PDF y en un solo `.tex` autocontenido;
- los *highlights*, la carta y la declaración de intereses;
- la declaración de IA y la de disponibilidad de datos, para el formulario.

Los pasos del autor están en [docs/pasos-envio.md](../docs/pasos-envio.md). La versión IEEE (T-RO) y su carpeta `submission/` quedan como referencia.

**Estado.**
- **Compila** con `latexmk -pdf main.tex`: 18 páginas, sin errores ni cajas desbordadas. La primera versión que se envía a T-RO admite hasta 18 páginas (conviene comprobarlo en la página oficial de la revista antes de enviar).
- **Título:** «Exact Early Stopping for Replay-Based Comparison of Visual SLAM Configurations under Unknown Run Coupling». El método se presenta como auditoría de dos configuraciones (candidata e incumbente) con emparejamiento desconocido; la transferencia es el caso de uso. El certificado se refiere al proxy de estabilidad en la ventana auditada; el daño geométrico se mide aparte, y el artículo informa de que el proxy no lo predijo.
- **Dos estudios prerregistrados.** El estudio 1 (protocolo v2: secciones VI a IX) y el estudio 2 (protocolo v3: sección X). El estudio 2 confirma el ahorro (P3) y la ventaja sobre el orden aleatorio (P2), pero no la seguridad (P1): 4,9 % de autorizaciones dañinas, cota superior 11,8 %. El resumen, las contribuciones, la discusión, las limitaciones y la conclusión lo dicen así.
- **Figuras:**
  - `fig-pipeline.tex`: ventanas de la secuencia y panel de 8×3 réplicas por brazo;
  - `fig-makarov.tex`: lectura ordenada de la cota de Makarov discreta;
  - `fig-saving.tex`: ahorro de cada unidad de test;
  - `fig-proxy.tex`: diferencia del proxy frente a ΔATE/η en las ventanas de auditoría y de evaluación.

  Todas usan TikZ o pgfplots y leen sus datos de `generated/`.
- **Cifras:** salen de `generated/`, escrito por los comandos de abajo a partir de `results/`. El texto no copia cifras a mano; solo se regeneran esos ficheros:

  ```
  python -m experiments.phase3_report results/fase3 --prefix dev --tag Orb
  python -m experiments.phase3_report results/fase3/open3d --prefix dev --tag Dense
  python -m experiments.phase3_report --rule-choice results/fase3/rule-choice.json \
      --conjecture results/fase1/competitive.json results/fase1/competitive-large.json
  python -m experiments.phase3_report results/fase4 --prefix test --tag Orb
  python -m experiments.phase3_report results/fase4/open3d --prefix test --tag Dense
  python -m experiments.phase4_exploratory
  python -m experiments.phase4_baselines
  python -m experiments.phase4_diagnostics --refs REFS   # escribe también generated/diagnostics-scatter.tex
  python -m experiments.phase4_geometric --refs REFS     # reanálisis D8: geometric-macros.tex y geometric-table.tex
  python -m experiments.phase4_followup --refs REFS      # seguimiento de la revisión externa: followup-macros.tex
  python -m experiments.phase5_report                    # estudio 2 (protocolo v3): vt-macros.tex y vt-units.tex
  ```

  `REFS` es la carpeta de referencias descargadas por `phase3_study references` (KITTI y TUM no se suben al repositorio). Sin `--refs`, `phase4_diagnostics` omite la geometría de la ventana de auditoría, y la Fig. 4 y sus macros quedan incompletas. `phase4_geometric` y `phase4_followup` exigen `--refs`.
- **Búsquedas de la sección V** (razones competitivas): `results/fase1/competitive*.json`. La afirmación sobre la regla de saldos al refutar sale de

  ```
  python -m experiments.competitive --refute --rules balance --out results/fase1/competitive-refute-balance.json
  ```

  (1 min 25 s): con precios unitarios, la peor razón es exactamente $2n-h$ en todas las celdas con $n\le5$, y con precios de 1 a 5 nunca la supera.
- **Apéndice:** `proofs.tex` contiene las demostraciones completas, trasladadas de [docs/teoria.md](../docs/teoria.md). La tabla de decisiones de desarrollo del estudio 1, que antes formaba el apéndice B, está ahora junto a su texto (sección VII-C), para no pasar de 18 páginas.
- **Autor y declaración de IA:** completados el 15 de diciembre de 2026. La nota al pie da la afiliación (investigador independiente, España), el email y la ausencia de financiación; los agradecimientos declaran el uso de IA según la política de IEEE. El teléfono y la dirección no van en el manuscrito.
- **Envío:** la carta, el resumen en texto y las palabras clave están en [submission/](submission/). `./arxiv.sh DIRECTORIO` construye y compila el paquete para arXiv. Los pasos para el autor están en [docs/pasos-envio.md](../docs/pasos-envio.md).

**Bibliografía.** El 6 de diciembre de 2026 se cotejaron los metadatos de las 36 primeras entradas de `refs.bib`, y el 7 de diciembre las cuatro sobre pruebas secuenciales:

- **Dónde.** Crossref para los DOI, la página de Dagstuhl para LIPIcs y la página de arXiv para los preprints. Cuando hay versión publicada en revista, sustituye al preprint (Learn then Test, BO con números aleatorios comunes, Cicalese et al. 2011, Bampis et al.).
- **Texto leído** (entero o en las secciones citadas): Sui y Tang, Diwan et al., Merino y Soto, Erlebach et al. 2022, Blanc, Lange y Tan, Kallus, Fontan et al., Cicalese et al. (arXiv), Zhang y Richardson, Gupta et al. y los artículos de los datos y del software.
- **Solo metadatos o fuentes secundarias:**
  - Charikar et al., Kahan y Feder et al.: se cotejaron a través de Blanc, Lange y Tan §1.4 y de Erlebach et al. 2022 §1.1.
  - Makarov, Rüschendorf y Frank, Nelsen y Schweizer: se cotejaron a través de Kallus.
  - Cicalese y Milanič, Bar-Yehuda y Even, el survey de Erlebach y Hoffmann, Kim y Nelson, Nelson y Matejcik, e irace. De la revisión de R&S de Hong, Fan y Luo se leyó el §3; de LeapsAndBounds y de Kleinberg et al., los resúmenes.

  - Wald (1945), Howard et al. (2021), Ramdas et al. (2023) y Kaufmann et al. (2016): metadatos en Project Euclid y en JMLR, y sus resúmenes. Se citan solo por la pregunta que responden (pruebas secuenciales, secuencias de confianza válidas con parada opcional, identificación del mejor brazo), no por teoremas concretos.

  - Burri et al. (2016), los datos EuRoC MAV, añadido el 15 de diciembre: metadatos cotejados en Crossref (DOI 10.1177/0278364915620033).
  - Bruce et al. (2005), añadido el 7 de diciembre: metadatos cotejados en Crossref (DOI 10.1007/s00224-004-1180-4). Se cita solo como origen de los conjuntos testigo (witness sets).
  - Blanc, Lange y Tan y Erlebach et al. 2022 siguen en `refs.bib` como fuentes del cotejo, pero el artículo ya no los cita.

  El artículo solo les atribuye modelos y resultados que confirman esas fuentes. El argumento del OR del Teorema 9 se presenta como propio.

**Correspondencia con la teoría.** Cada enunciado del artículo remite a su demostración en [docs/teoria.md](../docs/teoria.md). La numeración del artículo es la de la compilación actual.

| Artículo | docs/teoria.md |
|---|---|
| Lema 2 (Makarov discreto, forma ordenada) | Lema 1 y Lema 2 |
| Teorema 3 (certificado mínimo) | Teorema 2 y Proposición 4 (barrido) |
| Proposición 4 (refutación mínima) | Proposición 13 |
| Sección IV-D ($\Pi_\gamma$) | Lema 6, Proposición 7 y Teorema 8 |
| Teorema 5 (cotas inferiores, deterministas y aleatorizadas) | Teorema 9, Proposición 14 y la cota aleatorizada al refutar |
| Teorema 6 (rondas) | Teorema 10c |
| Proposición 7 (rondas al refutar) | Proposición 10e |
| Teorema 8 (regla de saldos) | Proposición 10f |
| Proposición 9 (cortes al refutar) | Proposición 14b |
| Conjetura 10 (saldos al refutar) | Conjetura 14c |
| Conjetura 11 (cortes al autorizar) | Conjetura 10 |
| Proposición 13 (orden fijo) | Proposición 11 |
| Proposición 14 (variantes de saldos) | Proposición 10f, «Los dos usos del precio» |
| Proposición 15 (regla secuencial de cortes) | Proposiciones 10b, 10d y 14 |
| Apéndice A-J (calibración del margen) | Sección 10 |

Los teoremas 5 (lado de autorizar), 6 y 8 y la Proposición 7 están formalizados en [formal/](../formal), sin `sorry` ni axiomas nuevos.

## Compilar

```sh
cd paper
latexmk -pdf main.tex
```

Requiere una distribución TeX con `IEEEtran`, `amsmath`, `amsthm`, `booktabs`, `array`, `natbib`, `tikz`, `pgfplots` (compatibilidad 1.18), `url`, `hyperref` y `xcolor`. La bibliografía usa el estilo `IEEEtranN`.

## Qué falta antes de enviarlo

1. **Resultados de las fases 3, 4 y 5:** incorporados (los de la fase 5, el 15 de diciembre de 2026).
2. **Prioridad:** las atribuciones a Sui y Tang (2026) están cotejadas con su versión 1 de arXiv. Faltan las fuentes primarias de información con precio que solo conocemos por relatos secundarios, entre ellas Cicalese y Milanič (2011) ([memorando](../docs/fase0-prioridad.md)).
3. **Revisión humana completa** de cada demostración por el autor, y declaración del uso de IA según la política de la revista.
4. **Revista:** *Robotics and Autonomous Systems* (decisión D11, que sustituye a la regla D6 por el coste de páginas de T-RO). Antes era IEEE Transactions on Robotics, por la regla D6 fijada antes del test. Formato adaptado a `IEEEtran` (18 páginas). Según su página de autores, T-RO cobra 175 $ por cada página que pase de 12 (unos 1050 $ con 18 páginas); la alternativa de D6, Autonomous Robots, es gratuita sin acceso abierto. Decide el autor (paso 0 de [docs/pasos-envio.md](../docs/pasos-envio.md)). Falta que el autor confirme en la página de la revista el límite de páginas y la política sobre IA, y decida si publica antes el preprint en arXiv.
5. **Afiliación y declaración del uso de IA:** completadas (15 de diciembre de 2026). Falta que el autor lea y confirme la declaración.
6. **Registros de OSF públicos:** comprobar que https://osf.io/49v8u (estudio 1) y https://osf.io/zu6g3 (estudio 2) se ven sin iniciar sesión. Si alguno sigue en embargo, levantarlo o dar a los revisores un enlace de solo lectura. Anotar el DOI del estudio 2 en `docs/osf/registro-v3.txt`.
