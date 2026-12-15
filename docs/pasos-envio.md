# Cómo enviar el artículo, paso a paso

Esta guía es para ti, Eduardo. Ve paso a paso y no te saltes ninguno. Si algo no se parece a lo que pone aquí, haz una captura y pásamela.

## Lo que ya está hecho

| Qué | Dónde |
|---|---|
| El artículo terminado (18 páginas) | `paper/main.pdf` (te lo he mandado también por el chat) |
| La carta para el editor | `paper/submission/cover-letter.pdf` |
| El resumen, en texto para copiar y pegar | `paper/submission/abstract.txt` |
| Las palabras clave | `paper/submission/keywords.txt` |
| El paquete para arXiv (opcional) | `PRISM-BO-arxiv.tar.gz` (por el chat) |
| Tu biografía, solo para el final | `paper/submission/biography.md` |

En el artículo solo aparecen tu nombre, «investigador independiente en España», tu email y que no tienes financiación. Tu teléfono y tu dirección **no** van en el artículo, porque el repositorio es público. Solo se ponen en tu perfil privado de la web de envío (paso 5).

## Paso 0 · Decide a qué revista lo mandas (hay dinero de por medio)

Enviarlo es gratis en las dos. La diferencia está en qué pasa si lo aceptan:

| | IEEE T-RO (la elegida en D6) | Autonomous Robots (la alternativa de D6) |
|---|---|---|
| Prestigio | Más alto | Alto |
| Si lo aceptan | Pagas **175 dólares por cada página que pase de 12**. Con 18 páginas son unos **1050 $**, y si en la versión final crece a 20, unos 1400 $ | **Gratis**, si no eliges acceso abierto (el acceso abierto sí se paga) |
| Trabajo extra | Ninguno: está listo | Hay que pasarlo a la plantilla de Springer. Eso lo hago yo |

**Qué hacer:**
- Si pagar unos 1000 $ cuando lo acepten **no** es un problema, sigue con T-RO (pasos 1 a 6).
- Si **sí** es un problema, dímelo antes de enviar nada. Lo preparo para Autonomous Robots y te doy los pasos de su web.
- No lo mandes a las dos a la vez: está prohibido.

## Paso 1 · Lee el artículo entero (obligatorio)

1. Abre `main.pdf` y léelo de principio a fin, con calma. Puede llevarte varias tardes.
2. Apunta en un papel todo lo que no entiendas o no te convenza, con el número de página.
3. Pásame esa lista. Te explico cada cosa y, si hace falta, la corrijo.

**¿Por qué es obligatorio?** El artículo lo firmas tú. Además, la declaración de IA dice que tú revisaste el artículo y las demostraciones y que respondes de su contenido. Esa frase tiene que ser verdad antes de enviarlo.

**Sobre la declaración de IA.** Me dijiste que habías puesto «usé Claude Code como asistente de código». No basta, porque en este proyecto Claude hizo mucho más que el código: el diseño de los experimentos, los análisis, los borradores de las demostraciones y todo el texto. La norma de IEEE pide decir qué sistema se usó, en qué partes y cuánto. La he escrito así en los agradecimientos del artículo. Usa esa misma versión en todas partes (en OSF, en la web de envío…). Una declaración que se queda corta puede dar problemas serios si la revista lo descubre después.

## Paso 2 · Crea tu ORCID (gratis, 5 minutos)

IEEE exige un ORCID a todos los autores. Es como un DNI para investigadores.

1. Entra en https://orcid.org/register
2. Pon tu nombre (Eduardo Pérez González) y tu email (eduperez2000g@gmail.com).
3. Elige una contraseña y acepta.
4. Abre el email que te mandan y pulsa el enlace de verificación.
5. Apunta tu número ORCID. Tiene esta forma: `0000-0000-0000-0000`.

## Paso 3 · Comprueba que tus dos registros de OSF se ven

Los revisores tienen que poder verlos sin cuenta.

1. Abre una ventana privada del navegador (Ctrl + Mayús + N en Chrome).
2. Pega https://osf.io/49v8u y mira si se ve el registro.
3. Haz lo mismo con https://osf.io/zu6g3
4. Si alguno pide iniciar sesión o pone «Embargoed», entra en OSF con tu cuenta, abre ese registro y busca la opción para terminar el embargo (*End embargo* o *Make public*).
5. Si en la página de zu6g3 ya aparece un DOI (algo como `10.17605/OSF.IO/...`), apúntalo y pásamelo.

## Paso 4 · arXiv (opcional; puedes saltártelo)

Subirlo a arXiv hace que cualquiera pueda leerlo ya, antes de que lo acepte la revista. T-RO lo permite. Si no quieres, ve directamente al paso 5.

1. Crea una cuenta en https://arxiv.org/user/register
2. Pulsa *Start new submission*.
3. Licencia: elige *arXiv.org perpetual, non-exclusive license*.
4. Categoría principal: **cs.RO** (Robotics).
5. Sube el fichero `PRISM-BO-arxiv.tar.gz` tal cual, sin descomprimirlo.
6. Título: cópialo de la primera línea de `cover-letter.pdf`. Resumen: copia `abstract.txt`.
7. Mira la vista previa del PDF y envía.
8. Si arXiv te pide un aval (*endorsement*) por ser tu primer envío en cs.RO, pásame el mensaje y te digo qué hacer.
9. Cuando te den el número (por ejemplo, `arXiv:2612.12345`), pásamelo. Lo añado a la carta y al repositorio.

**Importante:** el PDF de arXiv y el que mandas a la revista tienen que ser el mismo.

## Paso 5 · Envía el artículo a T-RO

La web de envío se llama PaperCept. Los nombres de los botones pueden cambiar un poco; si te pierdes, haz una captura.

1. Entra en https://ras.papercept.net/
2. Si no tienes cuenta, crea una (*Create a new account*). Te darán un **PIN**, tu número de usuario. Apunta el PIN y la contraseña.
3. Rellena tu perfil:
   - nombre;
   - email;
   - tu dirección postal completa, con ciudad y código postal (aquí sí);
   - tu teléfono;
   - y vincula tu ORCID del paso 2.

   Esto es privado: solo lo ve la revista.
4. Busca **IEEE Transactions on Robotics** y pulsa el enlace para enviar un artículo (*Submit a contribution*).
5. Tipo de artículo: **Regular Paper**.
6. Rellena el formulario:
   - **Title:** `Exact Early Stopping for Replay-Based Comparison of Visual SLAM Configurations under Unknown Run Coupling`
   - **Abstract:** copia y pega todo `abstract.txt`.
   - **Keywords:** elige de la lista las que se parezcan a las de `keywords.txt`.
   - **Authors:** solo tú, con tu PIN. Eres el autor de contacto.
7. Sube los ficheros:
   - el artículo: `main.pdf`;
   - la carta: `cover-letter.pdf`. Si no hay sitio para subirla, copia su texto en la casilla de comentarios al editor (*Cover note* o *Comments*).
8. Responde a las preguntas que salgan:
   - ¿Publicado antes o en revisión en otro sitio? **No.**
   - ¿Conflictos de interés? **Ninguno.**
   - ¿Financiación? **Ninguna.**
   - ¿Vídeo? **No.**
   - ¿Uso de IA? **Sí.** Copia el párrafo *Use of AI-generated content* de los agradecimientos del PDF.
9. Revisa todo y pulsa **Submit**.
10. Te llegará un email con el **número del artículo**. Guárdalo y pásamelo.

## Paso 6 · Después de enviarlo

1. Espera. La primera respuesta suele tardar unos meses.
2. Si en ese tiempo te escriben pidiendo algo (un formato, un dato), pásame el email.
3. Cuando lleguen las revisiones, pásamelas enteras. Preparo contigo los cambios y la carta de respuesta.
4. Si lo aceptan, te pedirán tu biografía y una foto: usa `biography.md`.

## Lo que no debes hacer

- No envíes el artículo a dos revistas a la vez.
- No cambies el PDF por tu cuenta. Si quieres cambiar algo, dímelo, para que el repositorio y el PDF sigan iguales.
- No pongas tu teléfono ni tu dirección en el artículo ni en el repositorio.
