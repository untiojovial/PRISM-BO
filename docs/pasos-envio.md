# Cómo enviar el artículo a *Robotics and Autonomous Systems*, paso a paso

Revista elegida: *Robotics and Autonomous Systems* (Elsevier), decisión D11. Publicar en ella es gratis si no eliges acceso abierto.

Esta guía es para ti, Eduardo. Ve en orden y no te saltes pasos. Si una pantalla no se parece a lo que pone aquí, haz una captura y pásamela.

## Lo que ya está hecho

Todo va en un ZIP: **`PRISM-BO_RAS_submission.zip`** (te lo he mandado por el chat). Descomprímelo. Dentro hay ficheros numerados:

| Fichero | Para qué sirve |
|---|---|
| `1-manuscript.pdf` | El artículo, en el formato de Elsevier |
| `2-manuscript-source.tex` | El mismo artículo en LaTeX, en un solo fichero. Solo se sube si te lo piden |
| `3-highlights.docx` | Los *highlights*: 5 frases cortas que resumen el artículo (son obligatorios) |
| `4-cover-letter.pdf` | La carta para el editor |
| `5-declaration-of-interest.docx` | La declaración de que no tienes conflictos de interés |
| `6-abstract.txt` | El resumen, para copiar y pegar |
| `7-keywords.txt` | Las 7 palabras clave, para copiar y pegar |
| `8-ai-declaration.txt` | La declaración de uso de IA, para copiar y pegar |
| `9-data-availability.txt` | Dónde están el código y los datos, para copiar y pegar |
| `later-only-if-accepted/vitae.docx` | Tu biografía. **Solo si aceptan el artículo** |

**Qué datos tuyos aparecen:**
- En el artículo: tu nombre, «investigador independiente, España», tu email y que no tienes financiación.
- Tu teléfono y tu dirección no aparecen en ningún fichero. Solo los pones en tu perfil privado de la web de envío (paso 4).

## Paso 1 · Lee el artículo entero (obligatorio)

1. Abre `1-manuscript.pdf` y léelo entero, con calma. Puedes repartirlo en varias tardes.
2. Apunta en un papel lo que no entiendas o no te convenza, con el número de página.
3. Pásame la lista. Te lo explico y, si hace falta, lo corrijo.

**¿Por qué es obligatorio?** La norma de Elsevier sobre IA permite usarla para preparar el artículo con dos condiciones:
- una persona lo supervisa y lo revisa;
- el autor responde de todo el contenido.

La declaración del artículo dice que tú lo revisaste. Tiene que ser verdad antes de enviarlo.

## Paso 2 · Crea tu ORCID (gratis, 5 minutos)

Es un número de investigador que muchas revistas piden.

1. Entra en https://orcid.org/register
2. Pon tu nombre (Eduardo Pérez González), tu email (eduperez2000g@gmail.com) y una contraseña.
3. Abre el email que te envían y pulsa el enlace para verificar la cuenta.
4. Apunta tu número. Tiene esta forma: `0000-0000-0000-0000`.

## Paso 3 · Comprueba que tus dos registros de OSF se ven

1. Abre una ventana privada del navegador (Ctrl + Mayús + N en Chrome).
2. Pega https://osf.io/49v8u y comprueba que se ve sin iniciar sesión.
3. Haz lo mismo con https://osf.io/zu6g3
4. Si alguno pide iniciar sesión o pone «Embargoed»:
   - entra en OSF con tu cuenta;
   - abre ese registro;
   - busca la opción para terminar el embargo (*End embargo* o *Make public*).
5. Si la página de zu6g3 muestra un DOI (algo como `10.17605/OSF.IO/...`), pásamelo.

## Paso 4 · Envía el artículo

Elsevier usa una web de envío llamada *Editorial Manager*. Los nombres de los botones pueden cambiar un poco.

1. Entra en la página de la revista: https://www.sciencedirect.com/journal/robotics-and-autonomous-systems
2. Pulsa **Submit your article**. Te lleva a la web de envío.
3. Si no tienes cuenta, pulsa **Register**. Rellena:
   - tu nombre;
   - tu email;
   - tu dirección postal completa (aquí sí);
   - tu teléfono;
   - tu ORCID.

   Esto lo ve solo la revista. Si ya tienes cuenta de Elsevier, entra con ella.
4. Pulsa **Submit New Manuscript**.
5. Tipo de artículo (*Article Type*): **Full Length Article**. Si no aparece, elige *Research Paper*.
6. Sube los ficheros. En cada uno, elige su tipo en el desplegable:

   | Fichero | Tipo en el desplegable |
   |---|---|
   | `1-manuscript.pdf` | *Manuscript* |
   | `3-highlights.docx` | *Highlights* |
   | `4-cover-letter.pdf` | *Cover Letter* |
   | `5-declaration-of-interest.docx` | *Declaration of Interest Statement*, si aparece esa opción |

   Si la web dice que el PDF no basta y pide los ficheros LaTeX (*LaTeX Source File*), sube también `2-manuscript-source.tex`. No necesita nada más.
7. Rellena el formulario copiando de los ficheros:
   - **Title:** `Exact Early Stopping for Replay-Based Comparison of Visual SLAM Configurations under Unknown Run Coupling`
   - **Abstract:** todo `6-abstract.txt`.
   - **Keywords:** las de `7-keywords.txt`, una por casilla.
   - **Authors:** solo tú. Eres el *corresponding author*.
8. Contesta a las preguntas:
   - ¿Financiación (*Funding*)? **No.**
   - ¿Conflictos de interés? **No.**
   - ¿Uso de IA generativa? **Sí.** Pega el texto de `8-ai-declaration.txt`.
   - ¿Disponibilidad de datos (*Data availability*)? Pega `9-data-availability.txt`.
   - ¿Publicado antes o en revisión en otra revista? **No.**
   - ¿Revisores sugeridos (*Suggested reviewers*)? Si es opcional, sáltatelo. Si es obligatorio, para y avísame: te preparo la lista.
9. La web montará un PDF con todo (*Build PDF for Approval*). Ábrelo (*View Submission*) y comprueba que se ve bien.
10. Pulsa **Approve Submission**. Hasta que no lo apruebes, el envío no cuenta.
11. Te llegará un email con el **número del artículo** (algo como `ROBOT-D-26-01234`). Guárdalo y pásamelo.

## Paso 5 · Después de enviarlo

1. Espera. La primera respuesta suele tardar unos meses. Puedes ver el estado en la misma web de envío.
2. Si te escriben pidiendo algo (un fichero, un formato, un dato), pásame el email.
3. Cuando lleguen las revisiones, pásamelas enteras. Te preparo los cambios y la carta de respuesta.
4. Si lo aceptan, te pedirán:
   - la biografía: `later-only-if-accepted/vitae.docx`;
   - una foto tuya tipo carné.

## Lo que no debes hacer

- No envíes el artículo a dos revistas a la vez.
- No cambies los ficheros por tu cuenta. Si quieres cambiar algo, dímelo, para que el repositorio y el PDF sigan iguales.
- No pongas tu teléfono ni tu dirección en el artículo ni en el repositorio.

## Opcional · arXiv

Elsevier permite colgar una versión previa en arXiv. No es necesario. Si lo quieres:
- sube `2-manuscript-source.tex` en https://arxiv.org, categoría **cs.RO**;
- pásame el número que te den.
