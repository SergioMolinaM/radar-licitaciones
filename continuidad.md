# Continuidad — Radar de Licitaciones (código, repo público)

**Este repo es público.** Aquí va solo el estado técnico del radar: código, workflows, fuentes de datos, cuotas y
errores. **Nada de ofertas, precios, decisiones comerciales, clientes ni nombres de personas.** Todo eso va en
`privado/continuidad.md` (repo privado anidado `radar-licitaciones-privado`, ignorado por este repo), junto con
los triages (`privado/triage/`), el diseño del agente (`privado/docs/`) y los reclamos (`privado/soporte/`).

La historia completa hasta el 31-oct-2026 está en `privado/continuidad.md`. Entradas de la más nueva a la más vieja.

## 2026-12-04 (sesión del radar) — sin cambios de código

### Hecho
- Triage del correo del 04-12 y ofertas: todo en `privado/continuidad.md`. Este repo no se tocó.
- Medido en el buscador web de Compra Ágil (`buscador.mercadopublico.cl/ficha?code=`): la ficha pública muestra
  proveedor seleccionado, montos de todas las cotizaciones y la justificación; tarda 15-25 s en cargar y, tras
  ~8 fichas seguidas, dejó de devolver contenido (página vacía, sin error visible). Útil para precios de referencia;
  no se insistió.

### Pendiente
- Lo de la entrada siguiente (ChileCompra noticias desde GitHub el 07-12).

### Estado del repo
`main` sin cambios de código; `.netlify/` sin seguimiento (de otra sesión, no tocar).

## 2026-12-04 (sesión raíz) — ChileCompra noticias: dominio nuevo chilecompra.gob.cl

### Hecho
- Corridas en rojo del 03-12 (12:00, 14:35, 15:52 UTC) y del 04-12 (12:00 UTC, exit 3): «ChileCompra noticias»
  da 403 en `https://www.chilecompra.cl/wp-json/wp/v2/posts` (el error cita la URL vieja: el 403 es antes de
  cualquier redirección). El 01 y 02-12 leía bien (1 nota); esos días el rojo era el 429 de Compra Ágil. El 04-12 el
  correo salió igual (535 ítems) y el state se guardó (8508e40).
- Medido desde Chile el 04-12: chilecompra.cl responde 301 (CloudFront) a `https://www.chilecompra.gob.cl/...`, que
  da 200 JSON también con agente python-requests; mismo WordPress (id 57742 del 04-12 sigue la serie).
- `src/sources/chilecompra.py`: `API` → chilecompra.gob.cl; rótulo del correo en `notifier.py`. `python -m unittest
  discover -s tests -t .`: 64 OK. Los fixtures y la prueba de enlaces quedan con chilecompra.cl (datos del 17-10).

### Pendiente
- **No verificado desde GitHub**: la próxima corrida (lunes 07-12, 09:00) dirá si el dominio nuevo responde a los
  runners. Si sigue 403, es un bloqueo a IP de centro de datos y hay que buscar otra vía (RSS, o leerlo desde el sandbox).
- Lo de las entradas anteriores sigue.

### Estado del repo
`main` con el cambio de URL y esta entrada.

## 2026-12-03 — sin cambios de código; arreglo de `leer_bases.py` y su guardia

### Hecho
- Corridas del 03-12 (workflow_dispatch 14:35 y 15:52 UTC): exit por 429 de Compra Ágil; lo publicado desde el 02-12
  14:13 UTC queda para la próxima corrida. Triage en `privado/`.
- `~/.claude/scripts/leer_bases.py` y `~/.claude/hooks/guard-bases-leidas.py` saltan las carpetas `_lectura` al
  recorrer las bases: la salida de una lectura anterior (la del triage) se tomaba como base y su `manifiesto.json`
  bloqueaba toda oferta cuyo código tuviera triage leído. Guardia cambiado con autorización de Sergio; arnés
  `test-guard-bases-leidas.py` con dos casos nuevos (`_lectura` no cuenta; documento nuevo en subcarpeta sigue
  bloqueando): 90 OK, 0 fallas.
- Guardias: `python -c` con letras con tilde vuelve a fallar cerrado (UnicodeEncodeError); se usan .py.
- Formulario de Compra Ágil: la fecha de vigencia se edita por segmentos y no acepta texto tecleado; se cambia el mes
  con la flecha arriba. El envío puede fallar con «problemas para realizar el envio de información» (03-12 ~20:00).

### Pendiente
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos, relanzar tras 429).

### Estado del repo
`main` con esta entrada; sin cambios de código. `.netlify/` sin seguimiento (otra sesión), sin tocar.

## 2026-12-02 — sin cambios de código

### Hecho
- Corrida del 02-12 (correo 07:30): Compra Ágil cortada por 429 tras 131 solicitudes (Retry-After None); 403 ítems
  (Compra Ágil 81, Mercado Público 3, por palabra suelta 319); «investigación social» truncada en 250. Triage en
  `privado/`.
- Formulario de Compra Ágil: la pestaña se recarga sola cada pocos minutos y cambia de tabId; los campos se pierden y
  los adjuntos reaparecen duplicados (se eliminan con JS sobre «Eliminar»). Llenar todo en una sola tanda justo antes
  del envío. La URL `cotizacion-publicada?quote=` abierta directa muestra «Sin información»: el envío se comprueba en
  `resumen-cotizacion/<código>` («Cotización enviada», fecha y monto).
- Guardias: `python -c` con caracteres no ASCII vuelve a fallar cerrado (UnicodeEncodeError); usar un .py.
- El clasificador de permisos bloqueó la extracción con pdf.js de bases de licitación en la página (subagente); no se
  rodeó.

### Pendiente
- Relanzar por el 429 si Sergio lo pide (`gh workflow run scanner.yml`).
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos).

### Estado del repo
`main` con esta entrada; sin cambios de código. `.netlify/` sin seguimiento (otra sesión), sin tocar.

## 2026-11-30 — sin cambios de código

### Hecho
- Corrida del 30-11 con 429 en Compra Ágil (relanzamiento manual pendiente de Sergio con `gh workflow run
  scanner.yml`). Mercado Público respondió 403.18 en todas las fichas entre ~16:00 y ~16:20 (caída del portal, no del
  radar).

### Pendiente
- Lo de la entrada del 27-11 sigue igual.

### Estado del repo
`main` sin cambios de código; solo esta entrada. `.netlify/` sin seguimiento (otra sesión), sin tocar.

## 2026-11-27 — CNA migró a WordPress: la fuente lee wp-json

### Hecho
- Run 45995021153 (27-11 09:00, 16 min 37 s): Compra Ágil sin 429, listado completo desde 2026-11-26T21:17:22Z (7
  páginas, 282 publicadas, 6 con keyword en el título), marca 2026-11-27T12:00:45Z. Correo con 93 ítems (Compra Ágil
  por título 5, Mercado Público 1, por palabra suelta 87). Triage en `privado/`.
- CNA: desde la relanzada del 26-11 23:49 UTC las listas de SharePoint (`/noticias/_api/web/GetList(...)`) dan 404; el
  26-11 12:01 UTC respondían. El sitio pasó a WordPress (`/noticias/Paginas/default.aspx` redirige a `/noticias/`).
  `src/sources/cna.py` lee `/wp-json/wp/v2/posts` y `/wp/v2/media` con `after=` (ventana de 14 días), paginado de a
  100 siguiendo `X-WP-TotalPages` (tope 30 páginas; sin la cabecera o sobre el tope, ok=False). Un archivo se salta
  solo si su entrada avisó en la misma corrida. Fecha del aviso en hora de Chile desde `date_gmt` (el sitio está en
  Europe/Madrid). En archivos, la fecha es la más antigua entre la subida y el fin del mes de su carpeta.
  Se eligió leer la API pública wp-json.
  Se descartó leer el HTML de `/noticias/`: depende del maquetado (Bricks) y no trae los archivos sin noticia.
  Es mejor para el producto porque vigila entradas y archivos con fecha y paginación declaradas por el sitio.
  Costo, no criterio: 2 a 5 solicitudes más por corrida.
  Medido contra el sitio real: 14 días, 3 entradas y 143 archivos, 0 avisos, ok=True; 60 días, 8 y 890, 0 avisos;
  330-400 días, avisa la entrada 739 («CNA-Chile abre Concurso Público para integrar el Registro de Pares
  Evaluadores…», 16/01/2026) y media da ok=False por el tope. 64 tests OK. Verificador: FALLA (sin paginar, comentarios
  falsos), FALLA (archivos con `post` sin vigilar, página vacía y cabecera ausente con ok=True, hora de Madrid), PASA.
- Clasificador de permisos: frenó un `curl -k` a la CNA y un `fetch` por JS dentro de su página; no se rodeó. El
  certificado de la CNA valida ahora sin `-k`.

### Pendiente
- Riesgos aceptados (verificador): un archivo histórico subido de nuevo sin entrada avisaría; si caen las entradas un
  día, el mismo llamado puede avisar dos veces; las páginas del registro (ids 1926, 1438, 1010) no se vigilan.
- Lo de las entradas anteriores sigue (relanzamiento tras 429, sombra, textos viejos, `fecha_cierre`, CSV de costos).

### Estado del repo
`main` con el cambio de `src/sources/cna.py` y esta entrada.

## 2026-11-26 (noche) — relanzada sin 429: 160 páginas, 735 ítems

### Hecho
- Run 45815604852 (26-11 09:00, 1 min 11 s): Compra Ágil 429 tras 2 solicitudes; correo con 12 ítems (Mercado Público
  11, ChileCompra 1).
- Run 45910018872 (relanzada por Sergio con `!`, 23:17 UTC, ~32 min): listado sin 429, 160 páginas desde
  2026-11-24T15:02:19Z, 7.764 publicadas, 136 con keyword en el título, marca 2026-11-26T23:17:22Z. Correo con 735
  ítems (Compra Ágil por título 128, por palabra suelta 597, Mercado Público 10); 295 cerraban antes del 27-11 14:00.
- Sin cambios de código. Triage y ofertas en `privado/`.
- Grep de Claude Code sobre la raíz `tercera-letra\` volvió a dar 0 en un código que sí está (3895-51-COT26 en
  `privado/triage/`): buscar carpeta por carpeta (igual que el 11-11).

### Pendiente
- Relanzamiento automático tras 429 temprano (decisión del 18-11): sigue a mano.
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos).

### Estado del repo
`main` con esta entrada; sin cambios de código.

## 2026-11-26 — `_tiers()` lee español y francés y no corta antes de un Tier 3

### Hecho
- `src/sources/undp_empleos.py` `_tiers()`: conjunciones «y», «e», «o», «u», «et», «ou»; rangos «a», «al», «hasta»;
  fin de cláusula «candidates», «candidatos», «candidatas», «postulantes»; externos «externos/as», «externes». Tras
  una palabra de fin solo se acepta una lista blanca (`_COLA_TIER`: «internal», «internos», «/as»…); cualquier otra
  palabra, otra «tier» o un rango abierto dejan la cláusula como no entendida (pasa al correo). La «tier» tiene que
  estar dentro de `( )` o `[ ]`, y si después de la cláusula aparece otra «tier» o «extern…», pasa.
  Se eligió lista blanca después del corte en vez de solo sumar «y» a los enlaces.
  Se descartó la primera versión (solo sumar palabras): el verificador midió que con «Tier 1 y 2 candidatos y Tier 3»
  o «candidates, then open to all» escondía avisos postulables.
  Es mejor para el producto porque el correo deja de mostrar empleos internos en español sin esconder ninguno abierto.
  Costo, no criterio: nada.
  Medido: 64 tests OK (15 títulos nuevos en `test_remotos`). Portal real del 26-11 (130 avisos, 21 con «tier»): cambian
  solo 38261 (CL, None → {1,2}), 38133 y 38134 (CF y CD, «candidates only», None → {0,1,2}). 73 títulos inventados sin
  falsos negativos. Verificador: FALLA, FALLA, PASA.
- Quedan pasando siendo internos (ruido del lado seguro): «únicamente», «solamente», «uniquement», «candidats», títulos
  sin paréntesis ni corchetes, corchetes anidados.

### Pendiente
- Relanzar a media tarde por el 429 (decisión del 18-11; Sergio con `!`).
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos).

### Estado del repo
`main` con el cambio de `_tiers()`, sus tests y esta entrada.

## 2026-11-25 — Compra Ágil 429 tras 11 solicitudes; filtro de tiers deja pasar «Tier 1 y Tier 2»

### Hecho
- Run 45609619850 (25-11 09:00, 2 min 20 s): listado de Compra Ágil cortado por 429 tras 11 solicitudes (Retry-After
  None); lo publicado desde 2026-11-24T15:02:19Z queda para la próxima corrida. Correo con 20 ítems (Compra Ágil 11,
  Mercado Público 8, empleo PNUD 1). Sin cambios de código. Ofertas y triage en `privado/`.
- El empleo PNUD 38261 «[Abierto a candidatos/as de las categorías Tier 1 y Tier 2]» pasó el filtro de
  `src/sources/undp_empleos.py` `_tiers()`: no lee la conjunción «y» en español.

### Pendiente
- `_tiers()`: aceptar «y» como «&»/«and» (con test del título del 38261); no hecho hoy.
- Relanzar a media tarde por el 429 (decisión del 18-11; Sergio con `!`).
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos).

### Estado del repo
`main` con esta entrada; sin cambios de código. Los archivos sueltos de otra sesión (`node_modules/`, `package.json`
de un npm init, `firestore-debug.log`, dos `.der` de munipunitaqui.cl) van a `.gitignore`; no se borraron.

## 2026-11-24 (tarde) — relanzada sin 429: 148 páginas, 533 ítems

### Hecho
- Run 45443988622 (relanzada por Sergio con `gh workflow run scanner.yml -R SergioMolinaM/radar-licitaciones`,
  17:02 UTC, 34 min): listado de Compra Ágil sin 429, 148 páginas desde 2026-11-23T10:00:57Z, 7.174 publicadas, 159 con
  keyword en el título, marca 2026-11-24T17:02:19Z. Palabras sin respuesta a pausa: «electrónicos», «servicios».
  Correo con 533 ítems (Compra Ágil por título 156, por palabra suelta 373, Mercado Público 2, PNUD 1, ChileCompra 1).
- Relanzar desde Claude Code lo frenó el clasificador de permisos; Sergio lo corre con `!`. El `!` usa bash: la
  sintaxis de PowerShell `(git … )` falla; usar el repo literal.
- Guardias: un comando de PowerShell con caracteres no ASCII (Á, ·) dentro de `python -c` hace fallar
  `guard-antecedentes.py` con UnicodeEncodeError (falla cerrado); escribir el script a un .py en el scratchpad.
- Sin cambios de código. Ofertas y triage en `privado/`.

### Pendiente
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos).
- Relanzamiento automático tras 429 temprano (decisión del 18-11): sigue a mano.

### Estado del repo
`main` con esta entrada; sin cambios de código. `firestore-debug.log`, `node_modules/`, `package.json` y dos `.der`
sin seguimiento, de otra sesión: no tocados.

## 2026-11-24 — Compra Ágil 429 tras 6 solicitudes; sesión de ofertas

### Hecho
- Run 45389350675 (24-11 09:00, 1 min 49 s): listado de Compra Ágil cortado por 429 tras 6 solicitudes (Retry-After
  None); lo publicado de 2026-11-23T10:00:57Z a 2026-11-24T12:00:40Z queda para la próxima corrida. Diarios de q sin
  respuesta (19 términos). Correo con 16 ítems (Compra Ágil 7, Mercado Público 6, PNUD Bolivia 2, PNUD Chile 1).
- Sin cambios de código. Ofertas y decisiones en `privado/continuidad.md`.
- Ficha pública `buscador.mercadopublico.cl/ficha?code=` carga los campos con 20-30 s de demora; los adjuntos se ven y
  el GUID sale por `dispatchEvent` igual que en `resumen-cotizacion`. Sin sesión, `resumen-cotizacion` redirige a Home.
- Formulario de Compra Ágil: si el grupo de pestañas de Claude desaparece, el formulario a medio llenar se pierde; al
  reabrir, los adjuntos del intento anterior reaparecen y se duplican (se eliminan con JS sobre el enlace «Eliminar»).
- `python -I` ignora `PYTHONIOENCODING`: para imprimir UTF-8 en pwsh se usa `python -I -X utf8`.

### Pendiente
- Relanzar a media tarde por el 429 temprano (decisión del 18-11).
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos).

### Estado del repo
`main` con esta entrada; sin cambios de código. `firestore-debug.log`, `node_modules/` y `package.json` sin
seguimiento, de otra sesión: no tocados.

## 2026-11-23 — Corrida sin 429 (29 min, 81 páginas, 215 ítems); sesión de ofertas

### Hecho
- Run 45170208649 (23-11 09:00, 29 min 26 s): listado de Compra Ágil sin 429, 81 páginas desde 2026-11-20T10:00:44Z,
  3.604 publicadas, 83 con keyword en el título, marca 2026-11-23T12:00:57Z. Correo con 215 ítems (Compra Ágil por
  título 78, Mercado Público 13, por palabra suelta 124). Diarios «digital» y «audiovisual» sin respuesta; rotativos
  electrónica, papel y trabajo en pausa. Segunda corrida seguida sin 429.
- Sin cambios de código. Las ofertas del día y sus decisiones van en `privado/continuidad.md`.
- Adjuntos de Compra Ágil sin descarga a Descargas: en la ficha `resumen-cotizacion/<código>` se anula
  `HTMLAnchorElement.prototype.click` y `window.open` por JS y se dispara `dispatchEvent(new MouseEvent('click'))` sobre el
  enlace; el GUID queda en `performance.getEntriesByType('resource')` (`comprador/descargar?id=<GUID>`) y el archivo se
  baja con `curl -L` a `servicios-compra-agil.mercadopublico.cl/v1/adjuntos-compra-agil/descargar/<GUID>`. Subir
  `performance.setResourceTimingBufferSize(2000)` antes: con el búfer lleno no aparece la entrada.
- Chrome: hacer clic real en varios adjuntos seguidos dispara el aviso de «descargar varios archivos» y la pestaña deja
  de responder (timeouts de 30 s); el tabId de la pestaña cambia tras cada recarga: releer `tabs_context_mcp`.
- Docx de anexos con casilla de control de contenido (`w14:checkbox`): se marca poniendo `w14:checked w14:val="1"` y el
  texto `☒`; Word (COM) convierte docx a PDF en este equipo (no hay docx2pdf ni pdftoppm).
- Sesión de la noche (sin cambios de código): en pwsh 7 no existe `[Runtime.InteropServices.Marshal]::GetActiveObject`;
  para ver o cerrar un documento abierto en Word se llama a `powershell.exe` (5.1). El grupo de pestañas de Claude en
  Chrome desapareció entre dos turnos («tab group no longer exists»): `tabs_context_mcp` con `createIfEmpty` y pestaña
  nueva. Los adjuntos de Compra Ágil se suben con `file_upload` sobre el input oculto, uno por llamada.

### Pendiente
- Triage del 23-11: escrito solo lo que cerraba el 24-11 (`privado/triage/2026-11-23-compra-agil.md`); quedan 151
  ítems abiertos del correo.
- Relanzamiento automático a media tarde tras un 429 temprano (decidido el 18-11): sin hacer; hoy no hizo falta.
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos).

### Estado del repo
`main` con esta entrada; sin cambios de código. `firestore-debug.log`, `node_modules/` y `package.json` sin
seguimiento, de otra sesión: no tocados.

## 2026-11-20 — Corrida sin 429 (37 min, 145 páginas); sesión de triage y ofertas

### Hecho
- Run 44732153388 (20-11 09:00, 37 min 39 s): listado de Compra Ágil sin 429, 145 páginas desde
  2026-11-18T14:00:39Z, 6.896 publicadas, 141 con keyword en el título, marca 2026-11-20T12:00:44Z; q 'municipal'
  cortada a 5 páginas; correo con 328 ítems. Primera corrida sin 429 desde el 11-11 (después de la mantención de la
  API anunciada para la noche del 19-11; relación no verificada).
- Sin cambios de código. El triage, las ofertas y sus decisiones van en `privado/continuidad.md`.
- Chrome: subagentes en paralelo comparten el grupo de pestañas de Claude; una sesión puede navegar o cerrar el grupo de
  otra (visto el 20-11). Las pestañas que quedan fuera del grupo no se pueden cerrar con `tabs_close_mcp`.

### Pendiente
- Relanzamiento automático a media tarde tras un 429 temprano (decidido el 18-11): sin hacer; hoy no hizo falta.
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos).

### Estado del repo
`main` con esta entrada; sin cambios de código. `firestore-debug.log`, `node_modules/` y `package.json` sin
seguimiento, de otra sesión: no tocados.

## 2026-11-19 — Compra Ágil 429 (noveno día); relanzada a mano por la tarde; mantención anunciada de la API

### Hecho
- Run 44519833120 (19-11 09:00, 2 min 10 s): listado 9 páginas desde 2026-11-15T12:00:39Z, 293 publicadas, 1 con
  keyword; 429 tras 10 solicitudes (Retry-After None). Hueco definitivo por el tope de 4 días: 2026-11-14T18:00:38Z a
  2026-11-15T12:00:39Z. Correo con 12 ítems. Noveno día seguido.
- Run 44580442971 (relanzada a mano, 17:44 UTC, 15 min 47 s; decisión de Sergio del 18-11): 119 páginas, 5.632
  publicadas, 117 con keyword; 429 tras 120 solicitudes. Marca 2026-11-18T16:00:39Z; sin leer de ahí a
  2026-11-19T17:44:57Z. Correo con 120 ítems. Igual que el 12-11: la corrida de la tarde lee mucho más que la de las 09:00.
- Aviso de ChileCompra en la portada de Mercado Público (19-11): la API de Compra Ágil «podría presentar
  indisponibilidades» desde las 20:00 del 19-11 hasta ~08:00 del 20-11 por mantención programada.
- Respaldo por el buscador web (subagentes, publicadas 18 y 19-11). Los GUID de los adjuntos de Compra Ágil se ven en el
  registro de recursos de la página al hacer clic en cada archivo de la ficha; luego `curl -L -o` al endpoint público.
- Formulario `resumen-cotizacion`: si la página se recarga antes de enviar, se pierden los campos y los adjuntos
  reaparecen tarde y se duplican al resubir (medido en una oferta del 19-11).
- Sin cambios de código.

### Pendiente
- Programar el relanzamiento automático a media tarde cuando la corrida de las 09:00 corte por 429 en las primeras
  solicitudes (decidido por Sergio el 18-11; hoy se hizo a mano). Es el primer trabajo técnico del 20-11.
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos).

### Estado del repo
`main` con esta entrada; sin cambios de código. `firestore-debug.log`, `node_modules/` y `package.json` sin
seguimiento, de otra sesión: no tocados.

## 2026-11-18 — Compra Ágil 429 a la 2.ª solicitud (octavo día); respaldo por el buscador web

### Hecho
- Run 44299778514 (18-11 09:00): Compra Ágil respondió 429 tras 2 solicitudes. Octavo día seguido. El tope
  `LISTADO_DIAS_MAX` (4 días) sigue dejando huecos definitivos mientras dure el 429.
- Respaldo por buscador.mercadopublico.cl para las publicadas del día.
- Adjuntos de Compra Ágil: `GET servicios-compra-agil.mercadopublico.cl/v1/adjuntos-compra-agil/descargar/<GUID>`
  es público (sin sesión) y baja el archivo con `curl -L -o`.
- Sin cambios de código.

### Pendiente
- Relanzar sola a media tarde tras un 429 temprano: sigue sin decisión de Sergio (recomendado el 17-11).
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos).

### Estado del repo
`main` con esta entrada; sin cambios de código. `firestore-debug.log`, `node_modules/` y `package.json` sin
seguimiento, de otra sesión: no tocados.

## 2026-11-17 — Compra Ágil 429 a la 10.ª solicitud (séptimo día); barrido web cortado por el buscador

### Hecho
- Run 44079068418 (17-11 09:00, 2 min 2 s): listado 9/17 páginas del tramo 2026-11-13T12:00:44Z, 450 publicadas, 5
  con keyword; 429 tras 10 solicitudes (Retry-After None). Marca sigue en 2026-11-12T16:00:43Z. Hueco definitivo por
  el tope de 4 días: 2026-11-12T16:00:43Z a 2026-11-13T12:00:44Z. Sin leer: 13-11 12:00Z a 17-11 12:00Z. Correo con 16
  ítems (Compra Ágil 5, Mercado Público 11). Diarios de q sin respuesta (19 términos). Séptimo día seguido.
- Respaldo por el buscador web (subagente, publicadas 16 y 17-11): 41 fichas; desde ~13:30 el buscador falló en casi
  todos los términos («No ha sido posible obtener el listado»); quedaron sin buscar ~20 términos. Sin 403 ni captcha.
- La ficha `compra-agil.mercadopublico.cl/resumen-cotizacion/<código>` sin sesión redirige a `mercadopublico.cl/Home`;
  con sesión carga el formulario. Tras enviar, la URL pasa a `cotizacion-publicada?quote=<código>`.
- Sin cambios de código.

### Pendiente
- Relanzar sola a media tarde tras un 429 temprano: sigue sin decisión de Sergio (recomendado el 17-11).
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos).

### Estado del repo
`main` con esta entrada; sin cambios de código. `firestore-debug.log`, `node_modules/` y `package.json` sin
seguimiento, de otra sesión: no tocados.

## 2026-11-16 — Compra Ágil 429 a la 9.ª solicitud (sexto día); barrido web como respaldo

### Hecho
- Run 43862655108 (16-11 09:00, 1 min 47 s): listado 8/24 páginas del tramo 2026-11-12T14:00:43Z y 429 tras 9
  solicitudes (Retry-After None). Marca sigue en 2026-11-12T16:00:43Z; sin leer hasta 2026-11-16T12:00:35Z. Correo
  con 9 ítems (8 Mercado Público, 1 empleo PNUD). Sexto día seguido sin Compra Ágil por la API.
- Respaldo por el buscador web (subagente, publicadas 12 al 16-11): 350 fichas, sin 403 ni captcha. Sin cambios de
  código del radar.

### Pendiente
- Con el tope de 4 días, la corrida del 17-11 deja sin leer 2026-11-12T14:00Z a ~13-11 12:00Z (casi todo ya cerró).
- La propuesta de relanzar sola a media tarde tras un 429 temprano sigue sin decisión de Sergio.
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos).

### Estado del repo
`main` con esta entrada; sin cambios de código.

## 2026-11-13 — filtro de tiers en empleos PNUD; Compra Ágil 429 a la 4.ª solicitud

### Hecho
- Run 43421530977 (13-11 09:00, 1 min 42 s): Compra Ágil 429 tras 4 solicitudes (3/67 páginas del tramo
  2026-11-12T14:00:43Z, Retry-After None), así que la relanzada de la tarde del 12-11 no evitó el 429 temprano.
  Marca sigue en 2026-11-12T16:00:43Z; sin leer de 14:00:43Z al 13-11 12:00:57Z. Correo con 2 ítems
  (1076403-15-LE26 y el empleo PNUD 38051). Quinto día seguido sin Compra Ágil por la mañana.
- `src/sources/undp_empleos.py`: nueva `_tiers()`. El empleo 38051 «Open to Tier 0 & 1 & 2» pasaba porque el
  filtro buscaba el texto «tier 1». Ahora un aviso queda fuera si el título restringe a tiers sin el 3 (el portal:
  «Tier 3 or no tier indicated: … other external candidates»), también en Chile. Lee rangos, «Tier X & Tier 3»,
  «or», «through», romanos, «Tier(s)» y números de vacantes. Ante una palabra que no conoce, o con «external» o
  «above», deja pasar el aviso.
  Se descartó la regla de lista negra por patrón (primera versión): el verificador midió que con «Tiers 1-3»,
  «Tier 2 and Tier 3» o «1, 2 and external» escondía avisos postulables.
  Es mejor para el producto porque el correo deja de mostrar empleos internos y un aviso abierto no se pierde
  por una redacción nueva.
  Costo, no criterio: nada.
  Medido: 64 tests OK. Portal real: 7 remotos, pasa solo el 36167; los 23 títulos con tier de los 106 vigentes se
  leen bien. Quedan 4 variantes sintéticas que dejan pasar un aviso no postulable («Tier 3 Support Analyst (Open
  to Tier 1 & 2)», «Tier 1 & 2, Ref 3»), aceptadas. Verificador: FALLA, FALLA (redacciones con palabra
  desconocida), corregido; la tercera pasada la corrí con sus scripts (46 variantes, 42 bien).

### Pendiente
- Compra Ágil: la propuesta de relanzar sola a media tarde tras un 429 temprano sigue sin decisión de Sergio.
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos).

### Estado del repo
`main` con el cambio del filtro y esta entrada.

## 2026-11-12 — solo configuración (sesión de la raíz)

- `.gitignore`: se agrega `.claude/worktrees/` (copias de trabajo de subagentes que aparecían sin seguimiento). Sin cambios de código.

## 2026-11-12 — sin cambios de código; sesión de ofertas

### Hecho
- Sin cambios en `src/` ni en los workflows. La sesión armó y envió una Compra Ágil y avanzó una licitación (detalle
  en `privado/continuidad.md` y en las carpetas de `postulaciones/`).
- Ficha pública de Compra Ágil (`buscador.mercadopublico.cl/ficha?code=…`): los campos de descripción, plazo y
  presupuesto cargan vacíos; el adjunto baja por `GET servicios-compra-agil.mercadopublico.cl/v1/adjuntos-compra-agil/
  descargar/<GUID>` sin sesión (medido el 12-11 con Invoke-WebRequest, 190.356 bytes). El formulario
  `resumen-cotizacion` pierde los campos al recargar pero conserva los adjuntos, que aparecen tarde.

- Run 43213982753 (12-11 09:00): Compra Ágil 429 a la **1.ª** solicitud (Retry-After None); exit 3; correo con 10
  ítems (MP 5.106 escaneadas, PNUD 553, ChileCompra 5). Ninguna otra corrida usó la API ese día. Cuarto día seguido
  sin Compra Ágil (09 y 10-11 504; 11 y 12-11 429). El respaldo de las 19:35 UTC saltó bien (1 corrida del día).
- Run 43298566921 (relanzada por Sergio, 20:15 UTC): listado leyó 199 páginas, 9.428 publicadas, 198 con keyword en
  título, desde 2026-11-08T22:00:43Z; 429 tras 200 solicitudes en la pág. 31/41 del último tramo. Marca
  **2026-11-12T16:00:43Z**; sin leer 16:00:43Z a 20:16:10Z (lo retoma la corrida del 13-11). Correo con 203 ítems.
  No se perdió nada por `LISTADO_DIAS_MAX`. El 429 de la mañana y los 200 de la tarde siguen sin umbral a la vista.

### Pendiente
- 13-11: ver si la corrida de las 09:00 vuelve a dar 429 temprano tras la relanzada de la tarde (posible efecto de
  ventana del límite; no verificado).
- Propuesta (no aplicada, decide Sergio): relanzar sola una vez a media tarde cuando la de las 09:00 corte por 429
  en las primeras solicitudes; hoy la relanzada de las 17:15 Chile funcionó.
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos).

- Fuera de este repo (sin cambios de código del radar): `postulaciones/_kit/compra-agil/oferta.py` suma dos
  `CondPageBreak` (títulos que no quedan solos al pie y tabla de cotización entera), por el verificador.

### Estado del repo
`main` con esta entrada; sin cambios de código. `.claude/` sin seguimiento, como antes. Nada a medio camino.

## 2026-11-11 — Compra Ágil con 429 tras 7 solicitudes; exclusión de recaudación con POS o tarjetas

### Hecho
- Run 43016589355 (11-11 09:00, 1 min 42 s, success): el listado de Compra Ágil leyó 6 páginas (58 publicadas, 0 con
  keyword) y cortó por 429 tras 7 solicitudes (Retry-After None). Marca 2026-11-09T00:00:43Z; sin leer de ahí a
  2026-11-11T12:00:43Z. Hueco por el tope de 4 días: 2026-11-05T18:00:38Z a 2026-11-07T12:00:43Z. Los diarios de q no
  respondieron. Correo con 25 ítems (Mercado Público 22, ChileCompra 1, PNUD 1, empleo PNUD 1).
- Respaldo manual por el buscador web (subagente, publicadas 10 y 11-11, 22 términos): sin 403 ni captcha; el buscador
  da «No ha sido posible obtener el listado» intermitente y se resuelve reintentando o buscando por día. 356 fichas.
  Fichas escaneadas leídas con Tesseract.js dentro de la página.
- `src/config.py`: `KEYWORDS_EXCLUDE` suma «máquinas pos», «máquina pos», «terminales pos», «terminal pos», «tarjetas
  bancarias», «tarjeta bancaria» (aprobado por Sergio el 11-11). Motivo: la recaudación con POS exige ser adquirente o
  subadquirente inscrito en la CMF (1561-28-LP26 bases p. 9 §3.6; 5416-51-LP26 p. 41 §2.1).
  Se descartó «pos» suelto: el patrón corta al inicio de palabra y no al final, y excluía «postulación», «posgrado» y
  «posicionamiento». También «equipos pos»: excluía «EQUIPOS POSTA» en el audit del 08-07.
  Es mejor para el producto porque saca del correo procesos que TL no puede ofertar sin perder ninguno que sí.
  Costo, no criterio: nada.
  Medido: 0 títulos excluidos de más en `data/audit-2026-07-08.csv` (4.029); los dos títulos del 11-11 quedan
  excluidos. `python -m unittest discover -s tests`: 64 OK. Commit `ab51d4f`.
- La búsqueda de texto de Claude Code (Grep) dio 0 sobre `tercera-letra\` en un término que está en un archivo
  (control positivo falló): no se usó para afirmar ausencias.

### Pendiente
- 12-11: ver si la API de Compra Ágil vuelve o sigue el 429 temprano (09-11 504, 10-11 504, 11-11 429).
- Lo de las entradas anteriores sigue (sombra, textos viejos, `fecha_cierre`, CSV de costos).

### Estado del repo
`main` con `ab51d4f` y esta entrada, subidos. Nada a medio camino.

## 2026-11-10 (tarde) — Compra Ágil con 504 de nuevo; respaldo por el buscador web

### Hecho
- Run 42812057365 (10-11 09:00): Compra Ágil 504 en el listado y en los 16 diarios (29 solicitudes, 0 devueltas);
  exit 3; correo con 12 ítems (Mercado Público 11, ChileCompra 1). El ticket solo vive en los secretos del repo: la API
  no se probó desde el equipo.
- Respaldo manual por `buscador.mercadopublico.cl/compra-agil` (publicadas 09 y 10-11, 19 términos): funcionó sin
  captcha. Las bases en formato nuevo de licitaciones bajaron por curl con el postback `descargar_pdf_baseFirmada`.
- Propuesta (no aplicada, la decide Sergio): lanzar el barrido web sin esperar pedido cuando el correo diga «Fuente
  caída: Compra Ágil».

### Pendiente
- Ver si la API vuelve en la corrida del 11-11. Lo de las entradas anteriores sigue.

### Estado del repo
`main` con esta entrada, sin cambios de código.

## 2026-11-10 — Términos del socio tecnológico

### Hecho
- `src/config.py`: 66 términos nuevos en `KEYWORDS_INCLUDE` (agentes de IA y WhatsApp, automatización y flujos,
  gestión documental, firma e identidad, pagos y recaudación, nube, analítica y BI, monitoreo de redes, atención
  ciudadana, desarrollo de sistemas, ciberseguridad), 8 siglas en `KEYWORDS_INCLUDE_PALABRA` (bpm, ocr, crm, rpa, api,
  nube, aws, app), 20 en `KEYWORDS_INCLUDE_EN` y 3 diarios de Compra Ágil (chatbot, whatsapp, automatización).
  «hosting» salió de `KEYWORDS_EXCLUDE`. Motivo comercial en `privado/continuidad.md`.
- Ruido medido contra `data/audit-2026-07-08.csv` (4.030 títulos): pocos calces; se evitó «cloud» y «mensajería»
  sueltas (Adobe Creative Cloud, mensajería-estafeta). Queda «automatización portón» como ruido aceptado.
- `python -m unittest discover -s tests`: 64 OK. Prueba del filtro con 12 títulos de muestra.

### Pendiente
- Ver en las próximas corridas si la rotación de Compra Ágil se alarga demasiado o sube el 429 con los términos nuevos.
- Lo del 09-11 sigue.

### Estado del repo
`main` con el cambio de `src/config.py` y esta entrada, sin push hasta revisar si el push dispara algún workflow.

## 2026-11-09 — Compra Ágil responde 504 en todo

### Hecho
- Run 42613417488 (09:00) y run 42628768485 (relanzada 10:48 Chile): el listado de Compra Ágil dio 504 en la
  primera página (dos intentos de ~33 s) y los 16 diarios de q también. 0 ítems de Compra Ágil; exit 3 por fuente
  caída; correos con 8 y 3 ítems (Mercado Público y PNUD). Marca sin mover: 2026-11-05T18:00:38Z.
- El 06-11 (run 42214348990) el listado leyó 145 páginas (7.058 publicadas) y cortó por 429 tras 146 solicitudes.
- Se relanzó porque desde el 09-11 18:00:38Z el tope de 4 días (`LISTADO_DIAS_MAX`) deja sin leer lo publicado
  entre la marca y el tope. No se cambió el código: lo de ese tramo probablemente ya cerró (no verificado).
- Mercado Público: la página de adjuntos (ViewAttachment) carga un reCAPTCHA Enterprise invisible; fuera del
  navegador llega sin la lista de archivos. En Chrome funciona, una pestaña nueva por licitación.

- Respaldo con la API caída: barrido manual del buscador web (`buscador.mercadopublico.cl/compra-agil`, Estado
  «Publicada», desde la fecha de la marca) en Chrome, término por término. Resultados en 10-16 s; `page_number` en la
  URL vuelve a la pág. 1 (se pagina con los botones); sin captcha. 16 términos en ~26 min.

### Pendiente
- 10-11: ver si la API de Compra Ágil vuelve. Hueco esperado 2026-11-05T18:00:38Z a ~2026-11-06T12:00Z.
- Sigue lo del 05-11 y el 04-11 (sombra, textos viejos, `fecha_cierre`, CSV de costos; sombra vence el 15-11).

### Estado del repo
`main` con esta entrada. Sin cambios de código. Cierre de la sesión de la tarde: sin cambios técnicos nuevos; lo
comercial del día quedó en `privado/continuidad.md`. Cierre de la noche: tampoco hay cambios de código. Adjuntos de
Compra Ágil leídos en Chrome sin descargar: se captura el blob con `URL.createObjectURL` al hacer clic en el adjunto de
la ficha y se extrae el texto con pdf.js 4.0.379 de cdnjs dentro de la página; `javascript_tool` corta la salida en
~1.000 caracteres, así que se lee por tramos.

## 2026-11-05 — 429 a la segunda solicitud; el presupuesto de 36 min sigue sin medirse

### Hecho
- Run 42023483040 (09:00): 49 s. Listado cortado por 429 tras 2 solicitudes (1/35 páginas, 50 publicadas, Retry-After
  None). Marca sin mover: 2026-11-03T16:00:38Z; sin leer de 2026-11-03T14:00:38Z a 2026-11-05T12:00:34Z. Correo con 7
  ítems, sin Compra Ágil. Mismo patrón que el 27-oct y el 3-nov. Causa no verificada.
- Run 42029420922 (relanzada por pedido de Sergio, 09:42): 18 min. 121 páginas, 5.900 publicadas, 121 con keyword en
  título; 429 tras 122 solicitudes en la pág 55 de 62 del tramo 04-11 14:00. Marca 2026-11-04T14:00:38Z. Correo con 92
  ítems. El presupuesto de 36 min sigue sin agotarse: la corrida cortó por 429 a los 18 min.
- La lectura de adjuntos por `/v1/auth/publico` ya no basta: `listar` responde 403 con ese token solo.

### Pendiente
- Sin leer de 2026-11-04T14:00:38Z en adelante: lo retoma la próxima corrida. Sin búsqueda q en la relanzada.
- El 429 llegó a las 122 solicitudes; el 04-11 hubo 163 sin 429 y hoy a las 09:00 llegó a las 2. No hay umbral fijo a la vista; causa no verificada.
- El resto sigue del 04-11: merge de la sombra con `timeout-minutes` ~80, textos viejos, `fecha_cierre`, CSV de costos.

### Estado del repo
`main` en sync con origin, sin cambios de código. Rama de la sombra sin merge. `.claude/` sin seguimiento.

## 2026-11-04 — listado de Compra Ágil con presupuesto de 36 min

### Hecho
- Run 41825528757 (09:00): sin 429, 120 páginas en 18 min, 5.743 publicadas, correo con 382 ítems. El listado se
  cortó por presupuesto en la pág 12 del tramo 03-11 16:00; quedó sin leer hasta 04-11 12:00 (marca
  2026-11-03T16:00:38Z). Partió con un día de atraso por el 429 del 03-11.
- Primera corrida con rotativos por palabra medida: 5 rotativos no respondieron como frase; `e-learning`, `datos` y
  `gestión` a pausa; diario `digital` sin respuesta; diarios 15/16, rotativos 11/129.
- **Decisión:** `PRESUPUESTO_LISTADO_S` de 18 a 36 min; `timeout-minutes` de `scanner.yml` y de
  `probe-compra-agil.yml` de 50 a 70.
  Se descartó dejar los 18 min: un día normal son ~134 páginas según el modelo del verificador (~112 más 2 h de
  traslape) y 18 min leen 120, así que el listado se atrasa.
  Es mejor para el producto porque un día perdido por 429 se recupera casi entero en una corrida y lo publicado se
  lee antes de que cierre.
  Costo, no criterio: la corrida dura ~36 min un día normal y hasta ~55 en el peor caso realista; Actions gratis por
  ser repo público.
- Verificador: FALLA por dos líneas (timeout de la sonda; comentario «~20 min» en `scanner.yml`), corregidas.
  Simuló 429 en listado y en q: no se pierde marca, correo ni state. 64 tests OK. La API está modelada con el log: el
  primer dato real es la corrida del 05-11.

### Pendiente
- 05-11: mirar el log. Modelo del verificador: ~208 páginas, corrida de ~47 min, correo ~09:47, ~250-275 solicitudes
  (máximo sin 429 registrado: 214; la del 04-11 hizo 163). Sin plazo global en el scanner: si el job llegara a 70 min moriría antes
  de enviar el correo y guardar state; cota teórica ~107 min, riesgo preexistente, y el respaldo no lo rescata.
- Merge de la sombra: su rama trae `timeout-minutes: 65` en la misma línea; subirlo a ~80.
- Textos viejos sin corregir: `compra_agil.py:26-28` (~800 ítems, ~16 páginas); tras 429 en el listado el correo
  dice «sin respuesta» de diarios que no se pidieron; en `--universo` el corte dice 36 min y su límite es 40.
- Siguen del 03-11: verificador, merge y secrets de la sombra (fecha límite 15-11); CSV de costos de Anthropic;
  `fecha_cierre` de la API contra la ficha.

### Estado del repo
`main` con el cambio del listado subido. Rama de la sombra sin merge.

## 2026-11-03 — 429 en la corrida de las 09:00; prueba del universo; tope de la API

### Hecho
- Run 41632068088 (09:00): el listado de Compra Ágil recibió 429 a la 2.ª solicitud («límite de tasa», sin
  Retry-After). Se cortó Compra Ágil entera (listado y q) como está programado; la marca quedó en
  2026-11-02T12:00:38Z y la próxima corrida retoma desde 10:00:38Z (dentro del tope de 4 días). Correo con 10 ítems,
  sin Compra Ágil. Ninguna otra corrida de este repo usó la API entre el 2-nov 20:36 UTC y el 3-nov 12:00 UTC.
  Mismo patrón que el 27-oct (429 tras 3). Causa no verificada. La primera corrida con rotativos por palabra no
  alcanzó a medirse.
- Las 52 páginas del tramo 2-nov 10:00-16:00 UTC no son anomalía: el 30-oct 12-18 UTC fueron 34, y el 2-nov fue el
  primer día hábil tras el fin de semana largo.
- Sonda `--universo` (run 41676625042, 16:40 UTC): 24 h completas, 112 páginas, sin 429, **5.494 ítems**; 108 pasan
  el filtro por título. El diseño suponía ~900 por día (promedio de 3 días con fin de semana).
- API de Anthropic: la primera corrida de `privado/clasif/universo.py` falló con 400 «usage limits» (tope mensual
  de la organización US$10, gastado US$10,10). El tope se subió a US$25 con autorización. El gasto sale del crédito
  promocional (US$200 del 26-oct, **vence el 16-nov-2026**), que se consume primero. Recarga automática desactivada.
- Diferencia sin explicar: ~US$8,3 de Opus que el contador de gasto incluye y el CSV de costos (hasta 3-nov 17:58
  UTC) no muestra. Consulta a soporte, conversación 215476685979195: el bot no la resolvió.
- Prueba del universo clasificada (US$7,62): 142 «calza», el filtro por título deja pasar 31; la cascada Haiku → Opus
  pierde 1 de 142 y cuesta ~US$1,62/día hábil. Detalle en el repo privado.
- Cascada en sombra construida por subagente en la rama `worktree-agent-a3f30267570d183b2` (commits `e7baa8d` y
  `0ca0cdd`): `src/sombra.py`, lotes en paralelo (6 hilos), topes US$2,50/corrida, 12 min y fecha límite
  2026-11-15 23:59 Chile; correo de sombra aparte; 84 tests OK en la rama. Diff leído; **sin merge**.

### Pendiente
- Verificador sobre la rama de la sombra, merge y push; secrets `ANTHROPIC_API_KEY` (lo pone Sergio con
  `gh secret set`) y `RADAR_CLASIF_SISTEMA` (texto SISTEMA de `privado/clasif/clasificar.py`).
- Exportar mañana el CSV de costos de Anthropic por clave (diferencia de ~US$8,3).
- El cierre que trae la API de Compra Ágil puede no calzar con la ficha (2109-766: API 03-11 18:00, ficha 04-11
  18:00): revisar `fecha_cierre` antes de usarla para ordenar o marcar «cierra hoy».
- Primera corrida con rotativos por palabra sin medir (la de hoy cortó por 429): mirar el log del 04-11.

### Estado del repo
`main` con 2 commits del 02-11 más esta continuidad, sin push hasta el cierre. `privado/` con cambios sin commit.

## 2026-11-02 (tarde y noche, cierre) — 504 de q resuelto por palabra; clasificador medido; sonda del universo

### Hecho
- `q=` no se apaga: de los 191 ítems que solo trajo hoy, 2 calzan (895072-133-COT26, 5952-109-COT26) y no
  tienen keyword en el título, así que el listado no los ve. Cruce con `privado/clasif/set.jsonl`.
- Corrección a la entrada de la mañana: hoy fueron 12 solicitudes con 504 (~33 s cada una, ~6,7 min), no 14; los
  ~14 min son la búsqueda q entera, que gastó su presupuesto de 15. Diarios 12/12 (digital y audiovisual en el
  reintento), rotativos 14 de 24 intentados.
- Logs de 19 corridas (19-oct a 2-nov): 66 de 133 rotativos dieron 504 cada vez que se buscaron y nunca
  respondieron (sin fecha en `ca_ultima`); 11 más nunca se alcanzaron.
- Sonda `--palabras` (run 41520717922): de las 93 palabras de los 77 términos sin respuesta, 73 responden (200,
  3-7 s) y 20 dan 504, todas comunes (servicios, gestión, diseño, datos, producción, educación, desarrollo…).
- **Decisión:** el rotativo se pide como frase, igual que antes; si no responde, se pide palabra por palabra y
  se queda con la intersección de las palabras que respondieron completas. Las frases y palabras que fallan entran
  en pausa por apariciones (1/2/4/8, `state["ca_pausa"]`), no por días.
  Se descartaron dos alternativas. La pausa por días: el verificador midió que con la rotación real vence antes de
  que el término vuelva, así que no ahorraba nada en unas 2,5 semanas. Partir todos los rotativos en palabras con
  unión: palabras como «municipal» o «programa» (10 a 14 páginas en 3 días) llenaban el correo de ruido.
  Es mejor para el producto porque las frases que responden no cambian (ítems idénticos a HEAD, simulado) y las 77
  que no traían nada recuperan cobertura de título y descripción.
  Costo, no criterio: hasta 1,5 min más de búsqueda q por corrida (15,3 a 16,5 min contra 15 de presupuesto) y
  ~26 min de job estimado.
- Correo: el aviso distingue «no respondieron hoy» de «siguen en pausa y no se pidieron», y nombra los términos sin
  ninguna palabra que respondiera. El aviso de truncados es verdadero también para los rotativos.
- Verificador: FALLA (pausa por días; textos del correo), FALLA (textos del correo, doble solicitud de palabras de
  diarios), FALLA (3 textos), PASA. 64 tests OK.
- Términos que siguen sin cobertura de descripción porque todas sus palabras dan 504: gestión de medios, evaluación
  de política(s), e-learning, gestión de datos. Sus títulos los revisa el listado.

- Sonda `--ventana` (run 41517074064, 20:12 UTC): los 8 términos muertos dan 504 a los 29,5 s con ventanas de
  3 d, 1 d, 6 h y 1 h. La ventana no es la causa. Control «encuesta» con `publicado_hasta`: 200 con 0 ítems en las 4
  (q + hasta probablemente anula la búsqueda; no usar hasta con q).
- Buscador web (`buscador.mercadopublico.cl/compra-agil`, otro backend): «diseño web» 30-oct a 2-nov = 61
  resultados. Datos Abiertos de Compra Ágil solo publica cotizaciones mensuales del mes anterior: no sirve.

- Decisión del 02-11: «biometría», «biométrico», «biométrica» y «blockchain» pasan a términos diarios de q (16
  diarios). «cadena de bloques» sigue rotativa: q la parte en «cadena» (20) y «bloques» (31), casi todo ajeno.
  Costo, no criterio: 4 solicitudes más por corrida (~30 s); Actions gratis por ser repo público.

- Respaldo del cron (`scanner.yml`): el conteo de corridas de hoy filtra `--workflow scanner.yml`. Medido el
  02-11: sin filtro 3 (radar + 2 sondas), con filtro 1. Antes, una sonda manual hacía saltar el respaldo.
- CNA funciona: run 41441187390 leyó 40 noticias en /noticias/Paginas y 40 en /noticias/SiteAssets. El pendiente
  `CERTIFICATE_VERIFY_FAILED` del 31-oct estaba resuelto desde `3a14b63` (30-oct).

- Sonda `--universo` (para la prueba del 03-11): baja todo el listado de Compra Ágil de las últimas 24 h en tramos
  de 6 h y lo sube como artefacto `universo` (retención 3 días). Probada sin red con la API simulada (4 tramos, 8
  ítems, completo=True).

- Clasificador medido con Haiku, Sonnet y Opus 5.5 sobre el set de prueba, y parte 2 del diseño de selección
  escrita: detalle en el repo privado (`privado/docs/SELECCION-RADAR-2026-11-02.md` §4-8, `privado/clasif/`).

- Fuera de este repo, desde esta sesión: repos privados `gestor-documental` y `procesos-ia` creados en GitHub;
  respuestas del MINVU (AP001T0009186) y de CORFO (AH004T0008055) cotejadas en sus proyectos y aclaraciones
  ingresadas (AP001T0009436, AH004T0008155); `ESTADO.md` al día.

### Pendiente
- **Mar 3-nov, después de la corrida de las 09:00 (decisión del 02-11):** `gh workflow run probe-compra-agil.yml -f modo=--universo`; `gh run download <id> -n universo -D
  <scratchpad>`; `python privado/clasif/universo.py <scratchpad>/universo.json` (~US$1,2: Opus y Haiku sobre ~900
  ítems); se revisa `privado/clasif/universo-resultado.md`.
- Mar 3-nov 09:00: primera corrida con rotativos por palabra. En el log: «rotativos que no respondieron como
  frase», «palabras sin respuesta», duración de la búsqueda q, que no haya 429, e ítems del correo.
- El buscador web (`api.buscador.mercadopublico.cl`) responde lo que la API oficial no. Usarlo exige su credencial
  embebida: no se hace sin autorización de ChileCompra; decisión pendiente (requerimiento `INC-1408539-R5Z0W4`).
- Siguen del 02-11: tope o resumen del correo y clasificador dentro del radar; los dos dependen de la prueba del
  universo (orden de construcción en `privado/docs/SELECCION-RADAR-2026-11-02.md` §8).

### Estado del repo
`main`: el commit de cierre quedó sin push (lo frenó el clasificador de permisos; lo sube Sergio). `privado/` al día con su remoto.
Nada a medio camino. 64 tests OK. SDK `anthropic` 2.4.0 instalado en el PC (solo para `privado/clasif/`).

## 2026-11-02 — primera corrida con listado completo de Compra Ágil

### Hecho (medido en el log del run 41441187390, workflow_dispatch 12:00:19 → 12:24:55 UTC)
- Listado: 12 tramos de 6 h desde 2026-10-30T12:00:38Z, 62 páginas, 2.628 publicadas, 64 con keyword en el
  título, marca `__listado__` en 2026-11-02T12:00:38Z. ~10 min, dentro del presupuesto de 18.
- Búsqueda `q=`: 14 términos con HTTP 504 (digital, audiovisual, diseño gráfico, construcción industrializada…),
  ~14 min sin resultado. Correo enviado con 278 ítems nuevos.
- Medición del correo (subagente, título por título): 24 calzan, 30 dudosos, 224 ruido; `q=` trae 191 ítems con 2
  que calzan (el servidor busca cada palabra por separado). 134 de 278 cerraban en < 24 h al llegar el correo.
- radar-emprende no depende de este radar (grep con control positivo).

### Pendiente (técnico; ajustes aprobados el 02-11)
- Apagar `q=` o dejarla solo como respaldo (confirmar antes que el filtro del listado no pierde lo de descripción).
- Tope o resumen del correo. `--workflow scanner.yml` en el conteo del respaldo.
- Rediseño de la selección y ritmo de Compra Ágil (varias pasadas al día): diseño en
  `privado/docs/SELECCION-RADAR-2026-11-02.md` (parte 1 escrita). Prueba de clasificador en `privado/clasif/`
  (set de 1.143 ítems etiquetados, `build.py` y `clasificar.py`); clave de API verificada con Haiku 5.5; falta
  correr los tres modelos (medición de costo autorizada el 02-11).

## 2026-10-31 — separación del repo: código público, notas de negocio privadas

### Hecho
- Movidos a `privado/` (repo privado anidado): `continuidad.md` completa hasta el 30-oct, `triage/` (21 triages y
  `correo-radar-2026-10-29.txt`; las `bases-*` siguen fuera de git), `docs/DISENO-AGENTE-2026-10-12.md`,
  `soporte/reclamo-chilecompra-2026-10-29.txt`. Motivo: la Política de Seguridad v1.1 de TL (§4) pide información
  interna en repos privados; el revisor encontró notas de ofertas y nombres de personas en este repo público.
- Se descartó pasar todo el repo a privado: con la facturación de GitHub de octubre (737 min privados, US$4,42 de
  US$12 incluidos y en alza) el radar en privado podía agotar la cuota en noviembre y cortar las Actions de los demás
  repos privados. Las Actions de repos públicos no consumen cuota.
- Lo ya publicado sigue en el historial de este repo; reescribirlo es trabajo aparte (no hecho).

### Pendiente (técnico)
- Lun 2-nov 09:00: primera corrida con el listado completo de Compra Ágil; revisar en el log páginas por tramo,
  429, tiempo total (< 50 min) e ítems del correo.
- CNA: `CERTIFICATE_VERIFY_FAILED`.
- Respuesta de ChileCompra al incidente de la API (detalle en `privado/continuidad.md`).

### Estado del repo
`main`. `privado/` ignorado por `.gitignore`. Sin nombres de personas en este repo: dos comentarios de
`src/config.py` los tenían (30-oct y 02-11) y se quitaron el 02-11; siguen en el historial de git.

## 2026-12-05 (sesión raíz) — `.gitignore`

### Hecho
- `.netlify/` (estado local de la CLI de Netlify) pasa al `.gitignore`; el índice de la raíz lo marcaba como trabajo
  sin respaldar. Nada más cambia.

### Pendiente (técnico)
- Lo de la entrada del 31-10 sigue.

### Estado del repo
`main` al día con origin (`b974691`, con `[skip netlify]`: sin build). Nada a medio camino.

## 2026-12-05 (radar, sábado) — ChileCompra noticias: 403 solo desde GitHub; sonda nueva

### Hecho
- Run 47518854799 (05-12 12:17 UTC, relanzada): Compra Ágil leyó 80 páginas desde 2026-12-04T10:00:46Z (3.822
  publicadas, 95 con keyword), marca 2026-12-05T12:17:42Z, sin 429; q 19/19 diarios, 21/189 rotativos, 11 con 504.
  Correo con 736 ítems. Exit 3 por ChileCompra.
- ChileCompra noticias: el dominio nuevo (`5b6d7e7`) también da 403 desde el runner. Desde este PC (Chile) la API,
  `/feed/` y la portada dan 200 con el User-Agent del radar y con uno de navegador (CloudFront delante). Causa no
  verificada: bloqueo por IP u origen del runner.
- `src/probe_compra_agil.py --chilecompra` (sin ticket): código, tiempo y cabeceras de la API, `/feed/` y portada con
  dos juegos de cabeceras, más la IP de salida. 68 tests OK; probada en local.

- Sonda en Actions (run 47553498739): API, `/feed/` y portada dan **403 desde el runner con ambas cabeceras**
  («Server: CloudFront», «X-Cache: Error from cloudfront», ~0,1 s). Es un bloqueo en el borde por origen; no se arregla
  con cabeceras. (Un primer dispatch, run 47553421361, corrió sobre el main remoto sin la sonda y se canceló.)

### Pendiente
- ChileCompra noticias: decisión de Sergio. Recomendado: un runner autoalojado en el sandbox Lenovo (Chile) solo para
  esa fuente, sin costo; si el equipo está apagado, el correo sale igual sin esa sección.
- Lo de la entrada del 31-10 sigue.

### Estado del repo
`main` con la sonda (`2ada435`, merge `82ef3f4`) y esta entrada.

## 2026-12-05 (radar, sábado, tarde) — sección «Cierra hoy, servicios» en el correo

### Hecho
- `src/notifier.py`: `_fecha_cierre` (formatos reales: Mercado Público `AAAA-MM-DDTHH:MM:SS`, Compra Ágil
  `AAAA-MM-DD HH:MM`, PNUD `AAAA-MM-DD`, ChileCompra `dd/mm/aaaa[ HH:MM]`, más `fromisoformat` de respaldo) y
  `_render_cierra_hoy`: bloque arriba de las tablas con lo que cierra el día en hora de Chile, ordenado por hora; sin
  empleos PNUD; lo de palabra suelta solo como conteo. Nota visible: en Compra Ágil la fecha de la API puede diferir
  de la ficha (pendiente técnico del 03-11).
- `tests/test_notifier_cierra_hoy.py` (7 tests). Suite: 71 OK.
- Verificador: FALLA (127 de 278 ítems del correo del 02-11 entraban, 87 de palabra suelta; test con formato de
  Compra Ágil inventado) y luego PASA (40 filas ordenadas, conteo de 87).

### Pendiente
- Ver la sección en el primer correo real (lun 07-12 09:00).
- Cierre de Compra Ágil según la API contra la ficha (desde el 03-11): medirlo en una muestra.
- Sin escape HTML de título y enlace en todo `render_html` (anterior a este cambio; ChileCompra ya escapa el título).
- Lo de la entrada anterior (sonda ChileCompra) sigue.

### Estado del repo
`main`; este cambio y esta entrada en un commit propio.

## 2026-12-05 (radar, sábado, noche 2) — ChileCompra noticias por un espejo en el Lenovo

### Hecho
- **Decisión (Sergio: «hazlo en el lenovo… para cuidar este compu»; repo nuevo: «hazlo»).**
  Se eligió un espejo: el Lenovo (usuario de sistema `radar`, con red y sin sudo) corre a las 08:35 L-V
  (`radar-chilecompra.timer`, America/Santiago, Persistent) `sandbox/chilecompra_espejo.py`, que baja 10 días de notas
  de la API de WordPress y sube `posts.json` a **SergioMolinaM/radar-chilecompra-datos** (público) con una deploy key
  de escritura solo para ese repo (id 172244538, generada en el Lenovo; huella de github.com verificada
  SHA256:+DiY3wvv…). El escáner prueba la API y, si falla, lee el espejo por raw.githubusercontent.
  Se descartaron un runner propio (repo público: un PR desde un fork puede correr código en la red local) y un token
  personal en el Lenovo (podría escribir en el código del radar). Se descartó también hacerlo en el PC de Sergio
  (lo pidió así para cuidar ese equipo).
  Es mejor para el producto porque la sección de ChileCompra vuelve al correo sin exponer la red local ni el código
  del radar: lo único que alguien podría alterar con la llave es el JSON, y el escáner solo acepta enlaces de
  chilecompra.gob.cl/.cl sin comillas, < > ni espacios.
  Costo, no criterio: cero (repo público, Actions y el Lenovo).
- `src/sources/chilecompra.py`: `_bajar_api`, `_bajar_espejo`, `_link_valido`; resumen con `via` y `aviso`.
  Espejo más viejo que 26 h = fuente caída (la marca no avanza). Si el espejo no cubre desde la marca, va como
  cobertura parcial en el correo (`scanner.py`).
- Primera corrida del espejo 06-12 01:59 UTC: 10 notas. Prueba local con la API forzada a 403: 5 notas desde
  01-12, 1 aviso (2239-2-LR26). Suite: 79 OK (8 nuevas en `test_chilecompra.py`).
- Primer `systemctl start` falló: `Environment=GIT_SSH_COMMAND=…` sin comillas se cortaba en los espacios.

- Verificador: FALLA (espejo de ayer aceptado en silencio; fecha futura de una nota movía `cc_ultima` y dejaba la
  fuente ciega; `obtenido_utc` sin zona lanzaba) y luego PASA. Correcciones: `_filtrar` (enlace, fecha futura, tope
  de 500 notas, también en la ruta de la API), aviso si el espejo tiene más de 3 h, `obtenido` futuro = caída, tope de
  5 MB, horas de los avisos en America/Santiago (con respaldo UTC-3 si falta la base de zonas, como compra_agil).
  Suite: 85 OK. Script del Lenovo con el mismo sha256 que el del repo (52e0e578…).
- Sin prueba (comprobado a mano por el verificador): topes de bytes y de notas, y el paso del aviso a `parciales`
  en `scanner.py`. Los caminos de git del script del espejo se leyeron, no se ejecutaron (un guardia frenó el remoto
  de prueba).

### Pendiente
- Lun 07-12: que el timer haya corrido a las 08:35 (`journalctl -u radar-chilecompra`) y que el correo traiga la
  sección de ChileCompra «por el espejo» en el log.
- El Lenovo debe quedar enchufado: con batería se suspende y el espejo no corre (el correo lo avisa como caída).

## 2026-12-05 (radar, sábado, noche) — sin cambios de código

### Hecho
- Sesión de ofertas (Ley Karin y GORE Antofagasta); detalle en `privado/continuidad.md`. Sin cambios en `src/` ni en
  los workflows.

### Pendiente
- Lo de las entradas anteriores sigue (sonda ChileCompra, sección «Cierra hoy» en el correo del lunes 07-12).

### Estado del repo
`main` con esta entrada.

## 2026-12-06 (radar, domingo) — sin cambios de código

### Hecho
- Sesión de ofertas: sin correo nuevo del Radar (domingo); se armó una oferta del triage del 05-12. Detalle en
  `privado/continuidad.md`. Sin cambios en `src/` ni en los workflows.

### Pendiente
- Lun 07-12: que el timer del espejo ChileCompra haya corrido a las 08:35 y que el correo traiga la sección «Cierra
  hoy, servicios» y ChileCompra por el espejo (entradas del 05-12).

### Estado del repo
`main` con esta entrada. Nada a medio camino.

## 2026-12-07 (radar, lunes) — prórroga de convenio marco ya no llega como proceso abierto; Compra Ágil relanzada

### Hecho
- Run 47815609823 (07-12 09:00): Compra Ágil 429 a la 1.ª solicitud; correo con 1 ítem. Mercado Público 124 calces,
  ninguno nuevo; PNUD 9, ninguno nuevo. El espejo de ChileCompra corrió a las 08:36 (Chile) y el radar lo usó (la API
  sigue en 403): 8 notas, 5 desde la marca. La sección «Cierra hoy, servicios» no apareció porque no había ítems.
- Run 47823469789 (relanzada a las 09:46): listado de Compra Ágil desde 2026-12-05T10:17:42Z, 19 páginas, 653
  publicadas, 12 con keyword; q con diarios 16/19 y rotativos 10/189, 429 tras 56 solicitudes; correo con 80 ítems y
  la sección «Cierra hoy, servicios» con 1 fila más el conteo de 26 de palabra suelta.
- El único ítem del correo de las 09:00 era falso: la nota 57742 (04-12) anuncia la prórroga de vigencia del convenio
  2239-19-LR23 hasta el 12-05-2027 y el correo la mostró como «2239-2-LR26, cierre 12/05/2027», un proceso que está en
  evaluación. `src/sources/chilecompra.py`: `_NO_ES_PROCESO` suma
  `(extiende|extension|prorroga|amplia)\w*( de)?( su| la| las| los)? vigencia` sobre el título. Test con la nota real
  (`tests/fixtures/chilecompra-post-57742-2026-12-04.json`). Suite: 86 OK.
  Es mejor para el producto porque saca del correo un aviso de cierre que no existe; las extensiones de plazo de
  ofertas siguen entrando (probado con títulos inventados). Riesgo aceptado: un título que junte prórroga y llamado
  abierto se descartaría; no hay ninguno así en los datos. Costo, no criterio: nada.
- Verificador: PASA (control con el regex anterior: la nota entraba; con el nuevo, no). Sus variantes en plural y
  «prórroga de vigencia» se agregaron después y se probaron.

### Pendiente
- Sigue el patrón del 429 en la corrida de las 09:00 y respuesta en la relanzada de media mañana (también el 05-11 y
  el 12-11). La propuesta de relanzar sola sigue sin decidir (entrada del 12-11).
- Lo de las entradas anteriores sigue (cierre de Compra Ágil contra la ficha, escape HTML en `render_html`).

### Estado del repo
`main` con el cambio de `chilecompra.py`, su test y esta entrada. Tarde: sin cambios de código; sesión de ofertas
(detalle en `privado/continuidad.md`). Cierre: sin cambios de código.

## 2026-12-08 (radar, martes) — dos correos en el día; sin cambios de código

### Hecho
- Run 47961973231 (evento `schedule`, 08-12 01:22 UTC): listado de Compra Ágil desde 2026-12-07T10:46:24Z, 71
  páginas, 3.461 publicadas, 72 con keyword; correo con 358 ítems (Compra Ágil 65, Mercado Público 7, palabra suelta
  285, 1 empleo PNUD).
- Run 48055212805 (09:00 Chile): listado desde 2026-12-07T23:22:32Z, 3 páginas, 35 publicadas, 0 con keyword; correo
  con 261 ítems, todos de palabra suelta. ChileCompra por el espejo del 08-12 08:36: 5 notas, 3 desde la marca.
- De los 546 ítems de palabra suelta, «educación superior», «ley rep», «cambio climático» y «convivencia escolar»
  partidos en palabras trajeron casi todo el ruido (217 en el correo de las 09:00); igual aportaron 5 de las 12
  candidatas del triage (Tucapel, SERVIU, U. de Chile, Lo Barnechea, Puerto Montt). No se cambió nada.

### Pendiente
- Lo de las entradas anteriores sigue (429 a las 09:00, cierre de Compra Ágil contra la ficha, escape HTML).

### Estado del repo
`main` con esta entrada.

## 2026-12-09 (radar, miércoles) — 429 a las 09:00, relanzada con correo completo; sin cambios de código

### Hecho
- Run 48297093633 (09:00 Chile): la API de Compra Ágil respondió 429 tras 2 solicitudes; correo con 1 ítem.
- Run 48344580844, relanzada a mano a media mañana: sin 429. Listado de 50 páginas, 2.336 publicadas, 51 con keyword,
  marca 2026-12-09T16:05:49Z; q diarios 19/19 y rotativos 26/189 con 112 solicitudes; ChileCompra por el espejo de
  las 08:35: 3 notas, 0 avisos. Correo con 179 ítems a las 16:28 UTC.

### Pendiente
- Sigue el patrón del 429 a las 09:00 con respuesta en la relanzada (05-11, 12-11, 07-12 y hoy); la propuesta de
  relanzar sola sigue sin decidir (entrada del 12-11).
- Lo de las entradas anteriores sigue (cierre de Compra Ágil contra la ficha, escape HTML en `render_html`).

### Estado del repo
`main` con esta entrada; sin cambios de código.

## 2026-12-10 (radar, jueves) — correo parcial de 620 ítems; sin cambios de código

### Hecho
- Correo del 10-12 con 620 ítems (44 de Compra Ágil) y aviso de revisión parcial: el espejo de ChileCompra era del 09-12
  08:35; los rotativos «gestión» y «servicios» no respondieron, y ocho palabras seguían en pausa. La corrida de las 09:00
  cortó Compra Ágil por 429. Detalle de las ofertas en `privado/continuidad.md`.

### Pendiente
- Sigue el patrón del 429 a las 09:00; la propuesta de relanzar sola sigue sin decidir (entrada del 12-11).
- Lo de las entradas anteriores sigue (cierre de Compra Ágil contra la ficha, escape HTML en `render_html`).

### Estado del repo
`main` con esta entrada; sin cambios de código.

## 2026-12-11 (radar, viernes) — correo de 433 ítems y 429 a las 09:00; sin cambios de código

### Hecho
- Run 48720172884 (05:22 UTC): listado de Compra Ágil de 91 páginas, 4.408 publicadas, 88 con keyword, marca 2026-12-11T05:22:35Z;
  504 en «medios» y «desarrollo»; correo con 433 ítems.
- Run 48778273001 (09:00 Chile): 429 tras 3 solicitudes; marca 2026-12-11T09:22:35Z; correo con 4 ítems. ChileCompra por el espejo de
  las 08:35.

### Pendiente
- Lo publicado desde las 06:22 (Chile) espera la próxima corrida. Sigue la propuesta de relanzar sola (entrada del 12-11).
- Lo de las entradas anteriores sigue.

### Tarde (sesión de ofertas)
- Sin cambios de código. Trabajo de ofertas y triage en `privado/` (repo privado), commit propio. Endpoint de adjuntos de Compra Ágil
  (`servicios-compra-agil.mercadopublico.cl/v1/adjuntos-compra-agil/listar|descargar`) sigue respondiendo sin sesión; la ficha pública
  del buscador cargó vacía en 3181-513-COT26 (defecto ya conocido).

### Estado del repo
`main` con esta entrada (commit del cierre del 11-12); sin cambios de código.

## 2026-12-12 (radar, sábado) — correo de 640 ítems; sin cambios de código

### Hecho
- Run 48934947681 (evento schedule, 12-12 05:12 UTC, 23 min 45 s, success): correo con 640 ítems (92 de Compra Ágil con
  keyword en el título, 9 de Mercado Público, 539 de palabra suelta) y aviso de revisión parcial: rotativos en pausa
  (capacitación, datos, diseño, políticas), «evaluación de programa» y «evaluación de políticas» cortados en 250, y
  noticias de la CNA sin respuesta. Sin cambios en `src/` ni en los workflows. Trabajo de ofertas en `privado/`.
- `guard-antecedentes` falla con UnicodeEncodeError (surrogate `\udc81`) ante comandos PowerShell con texto no ASCII
  y se cierra por seguridad; lo vio un subagente y se repitió en el cierre. Es del arnés, no de este repo.
- Tarde (sesión «Abre sesión»): sin cambios de código. El mismo error del guardia se repitió (`\udc8d`) con un heredoc de Bash
  con tildes; el cambio pasó a un .py del scratchpad. Trabajo de ofertas en `privado/` y `postulaciones/`.
- Noche (sesión «Abre sesión», segunda parte): sin cambios de código. Ofertas y foro en `privado/` y `postulaciones/`.
  Gotcha: Grep (ripgrep) no ve `privado/` ni las carpetas ignoradas de `postulaciones/` cuando busca por carpeta; se
  busca con la ruta del archivo o con Select-String.
- Noche (sesión de la oferta de animación): sin cambios en `src/` ni en los workflows. Oferta en `postulaciones/` y
  notas en `privado/`. Gotcha del arnés: `.antecedentes.json` solo crece y tiene copia en `~/.claude/antecedentes/`; si
  `leer_bases.py` renumera `_lectura/` al agregar bases, la regla vieja apunta a archivos que no existen y bloquea toda
  la carpeta hasta que Sergio borra la regla y la copia a mano. Declarar las fuentes después de bajar todas las bases.

### Pendiente
- Lo de las entradas anteriores sigue (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape
  HTML en `render_html`).
- Arnés: revisar la codificación de `guard-antecedentes.py` (entrada con surrogates).

### Estado del repo
`main` con esta entrada; sin cambios de código.

## 2026-12-13 (radar, domingo, sesión Licitaciones) — sin correo nuevo; sin cambios de código

### Hecho
- Sin correo del Radar desde el del 12-12 02:36 (ya triado). Sesión de ofertas: Lo Barnechea 2735-1564-COT26 y apoyo a
  Pucón 2387-499; detalle en `privado/continuidad.md` y en la carpeta de la oferta. Sin cambios en `src/` ni workflows.

### Pendiente
- Lo de las entradas anteriores sigue (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape
  HTML en `render_html`).

### Estado del repo
`main` con esta entrada; sin cambios de código.

## 2026-12-14 (radar, lunes, sesión Licitaciones) — filtro: «mantención de software» deja de excluirse

### Hecho
- Run 49281233530 (09:00): exit 3. Espejo de ChileCompra del 11-12 08:35 (el Lenovo no aparece en la red) y Compra Ágil
  con 429 tras 9 solicitudes; 0 ítems nuevos, sin correo. Relanzada a las 09:39 (run 49288248840, success): listado desde
  2026-12-13T07:12:53Z, 13 páginas, 541 publicadas, 9 con keyword; 429 en q tras 31 solicitudes; ChileCompra con 4
  notas; correo con 23 ítems.
- Convenio marco 2239-2-LR26 (título según noticias de chilecompra.gob.cl, no cotejado con la API: «Servicios de
  Desarrollo y Mantención de Software, Servicios Profesionales TI y Cloud Computing») cerró el 09-10 sin llegar al
  correo: calzaba la exclusión «mantención de». Primer arreglo (`KEYWORDS_SIEMPRE`, términos que saltaban todas las
  exclusiones): verificador FALLA (licencias, ERP, «ti» como prefijo de «titulados», todo convenio marco). Arreglo final:
  `EXCLUDE_SALVO_SIGUIENTE` en `src/config.py` y `_patron_exclusion` en `src/filters.py`: «mantención de» no excluye
  si le sigue «software»; alimenta `_EXCLUDE_RE`, que leen también `audit.py` y `audit_compra_agil.py`. Exclusión nueva
  «renovación de licencia» (reventa cerrada desde el 01-12). Efecto sobre `data/audit-2026-07-08.csv`: 0 títulos
  cambian. `tests/test_filters_excepcion_mantencion.py` (3 tests). Suite: 89 OK. Verificador: FALLA (primer arreglo)
  y PASA del código en la segunda vuelta.

### Pendiente
- Bajo: «mantención de softwares» sigue excluido; soporte de software de proveedores sin exclusión propia vuelve a pasar
  («mantención de software clínico»); 0 casos en julio.
- Lenovo apagado: el espejo de ChileCompra no corre hasta que se encienda.
- Lo de las entradas anteriores sigue (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape
  HTML en `render_html`).

### Estado del repo
`main` con el arreglo del filtro (commit 1a99bd6, en origin) y esta entrada.

## 2026-12-15 (radar, cierre de la sesión de la noche del 14-12) — sin cambios de código

### Hecho
- Sesión de ofertas, sin tocar `src/`, workflows ni datos del radar. Detalle en `privado/continuidad.md`.
- Día 15-12: dos correos, 571 ítems (06:58) y 371 (09:17), sin repetidos entre ellos. En el segundo, 369 venían de palabra suelta y casi
  todos eran bienes. Sin cambios de código. La ficha pública del buscador cargó vacía en varios códigos (defecto conocido).

### Pendiente
- Lo de la entrada del 14-12 sigue (exclusión «mantención de softwares», Lenovo apagado, 429 a las 09:00, cierre de
  Compra Ágil contra la ficha, escape HTML en `render_html`).

### Estado del repo
`main` con esta entrada; sin cambios de código.

## 2026-12-16 (radar, miércoles) — 429 a las 09:00, relanzada con éxito; sin cambios de código

### Hecho
- Run 49727777925 (evento schedule, 05:36 UTC, 23 min): correo con 514 ítems (89 de Compra Ágil con keyword en el título, 6 de Mercado Público y 419
  de palabra suelta; «datos abiertos» cortado en 250). Espejo de ChileCompra del 15-12 08:35.
- Run 49791518898 (09:00 Chile): 429 tras 5 solicitudes; el listado sí se leyó completo; correo con 1 ítem. Espejo de ChileCompra del 16-12 08:35.
- Run 49800719498 (relanzada a las 09:50 Chile): listado con 9 páginas y 402 publicadas, marca 2026-12-16T12:51:23Z; 429 tras 49 solicitudes
  en la búsqueda por palabra; correo con 25 ítems, ninguno útil.
- La ficha pública del buscador cargó vacía en todos los códigos abiertos. Los adjuntos se leen sin navegador: GET a `listar/<código>` y
  `descargar/<id>` del servicio público de adjuntos, con PyMuPDF en memoria; los escaneados, pasados a imagen.

- Tarde (sesión «Licitaciones»): sin correo nuevo del Radar ni cambios de código. Barrido manual de BuscarLicitacion: 32 términos y 1.335
  licitaciones. En una pestaña de fondo los temporizadores de Chrome bajan a uno por minuto; esperar `ajaxStop` de jQuery en vez de
  `setTimeout` bajó 22 términos a menos de 30 segundos. El portal respondió 403 al reabrir adjuntos de una licitación; no se insistió y los bajó
  una persona. Detalle de negocio en `privado/`.

### Pendiente
- Sigue el patrón del 429 a las 09:00 con respuesta en la relanzada; la propuesta de relanzar sola sigue sin decidir (entrada del 12-11).
- Lo de la entrada del 14-12 sigue (cierre de Compra Ágil contra la ficha, escape HTML en `render_html`, «mantención de softwares»).

### Estado del repo
`main` con esta entrada; sin cambios de código. Trabajo de ofertas en `privado/`.

## 2026-12-17 (radar, jueves) — corrida de las 09:00 completa, sin 429; sin cambios de código

### Hecho
- Run 50047777604 (09:00 Chile, 28 min 37 s, success): listado de Compra Ágil con 74 páginas, 3.556 publicadas y 90 con keyword; marca
  2026-12-17T12:00:43Z; q con 115 solicitudes, sin 429; diarios 17/19 (504 en «digital» y «audiovisual»), rotativos 10/189. ChileCompra por el
  espejo de las 08:36: 20 notas, 3 avisos. Correo con 243 ítems.
- Barrido manual: en BuscarLicitacion el orden vuelve a relevancia en cada búsqueda; hay que fijar «Últimas publicadas» cada vez.
- La vista `resumen-cotizacion` de Compra Ágil, con sesión, muestra monto y plazo cuando la ficha pública carga vacía.

### Pendiente
- Lo de la entrada del 16-12 sigue.

### Estado del repo
`main` con esta entrada; sin cambios de código. Trabajo de ofertas en `privado/`.

## 2026-12-18 (radar, viernes, sesión Licitaciones) — sin cambios de código

### Hecho
- Sesión de ofertas, sin tocar `src/`, workflows ni datos del radar. Detalle en `privado/continuidad.md`.
- Sandbox Lenovo: contenedor Docker `grist-aysen` (gristlabs/grist 1.7.23, volumen `grist-aysen`, 127.0.0.1:8484) para probar software
  de una oferta. Grist 1.7 pide clave de arranque en la primera visita: se evita con `GRIST_IN_SERVICE=true`; el ingreso de prueba
  necesita `GRIST_TEST_LOGIN=1` y se entra por `/o/docs/login`. El túnel SSH desde este PC lo cortó Claude Code por falta de memoria.
- Un .doc de bases sin conversor se pasó a .docx con LibreOffice en el sandbox (`correr`, sin red) antes de `leer_bases.py`.
- `guard-antecedentes` volvió a fallar con UnicodeEncodeError (surrogate) ante un here-string de PowerShell con tildes; se usó Edit.

### Pendiente
- Lo de la entrada del 16-12 sigue (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape HTML en `render_html`).
- Bajar el contenedor `grist-aysen` cuando termine la oferta que lo usa.

### Estado del repo
`main` con esta entrada; sin cambios de código. Trabajo de ofertas en `privado/`.

## 2026-12-18 (radar, viernes, sesión «Revisa radar») — 429 a las 09:00, relanzada; sin cambios de código

### Hecho
- Run 50290807481 (09:00 Chile): Compra Ágil con 429 tras 2 solicitudes; correo con 8 ítems. ChileCompra por el espejo de las 08:35
  (13 notas, 3 avisos). Run 50305637886 (relanzada a las 10:31): listado de 70 páginas, 3.374 publicadas, 92 con keyword, marca
  2026-12-18T13:32:10Z; q 18/19 diarios (504 en «audiovisual») y 10/189 rotativos con 116 solicitudes, sin 429; correo con 314 ítems.
- Bases de Licitaciones Beta (formato LP126/LR126): la ficha clásica dice «No Tiene los Permiso suficientes»; se bajan con sesión
  desde el escritorio → «Licitaciones Beta» (core.pg.mercadopublico.cl) → buscador → «Revisar detalle» → un clic por adjunto.
- Sandbox 2 (segundo equipo de Sergio, Windows 10 con Ubuntu en WSL2, 192.168.100.12, SSH con llave): GeoNode 5.1.1 en Docker
  para la maqueta de una oferta. Detalle en la memoria `sandbox-2-windows-wsl`. Claude Code cortó un túnel SSH de este PC por
  falta de memoria.
- mindicador.cl no respondió (timeout) para el euro; open.er-api.com sí.

### Pendiente
- Lo de la entrada del 16-12 sigue (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape HTML).

### Estado del repo
`main` con esta entrada; sin cambios de código. Trabajo de ofertas en `privado/` y `postulaciones/`.

## 2026-12-20 (radar, domingo) — cierre de la sesión «Revisa radar» del 18-12; sin cambios de código

### Hecho
- Cierre formal: continuidades, ESTADO (fila y vencimiento del 21-12 15:00 de 1404452-86-COT26) y push. Detalle de la oferta en
  `postulaciones/parque-cordillera-1404452-86-geoportal/continuidad.md` y en `privado/continuidad.md`.

### Pendiente
- Lo de la entrada del 16-12 sigue (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape HTML).
- Sandbox 2 con GeoNode corriendo (maqueta de 1404452-86): apagar los contenedores cuando se resuelva esa compra.

### Estado del repo
`main` con esta entrada; sin cambios de código.

## 2026-12-20 (radar, domingo, sesión «licitaciones») — ofertas y triage; sin cambios de código

### Hecho
- Trabajo de ofertas y triage fuera del radar, registrado en `privado/continuidad.md`. Sin cambios en `src/` ni en los workflows.
- Adjuntos de una licitación (no Compra Ágil) en Chrome: el iframe `/AddAttachment?enc=…` de `WizAttachment.aspx` no acepta
  `file_upload` directo ni un envío por JS desde la URL del iframe abierta sola («Hubo un error en la subida del archivo»). Funciona
  un `<input type=file>` puente en la página del asistente, `file_upload` a ese puente, copiar el File al input del iframe con
  DataTransfer y clic real en la flecha verde. `file_upload` solo acepta archivos del scratchpad de la sesión, no de Descargas.
- Sandbox 2 (192.168.100.12) dejó de responder a SSH un rato y volvió solo; causa no verificada (probable Wi-Fi).

### Pendiente
- Lo de la entrada del 16-12 sigue (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape HTML).
- Sandbox 1: bajar el contenedor `grist-aysen` cuando se resuelva esa licitación. Sandbox 2: GeoNode encendido hasta el lunes 21-12.

### Estado del repo
`main` con esta entrada; sin cambios de código.

## 2026-12-21 (radar, lunes, sesión «Licitaciones») — 429 y relanzada; sin cambios de código

### Hecho
- Corrida de las 09:00 (run 50795834861): 429 de Compra Ágil tras 10 solicitudes; correo de 18 ítems. Relanzada a las 09:40 con
  `gh workflow run scanner.yml` (run 50802643200): 45 páginas, 1.873 publicadas, 42 con palabra clave; 429 en la búsqueda `q` tras
  90 solicitudes; correo de 95 ítems a las 13:00 UTC. Sin cambios en `src/` ni en los workflows.
- Mercado Público: `ViewAttachment.aspx` ahora pasa por reCAPTCHA Enterprise y redirige a `ViewAttachmentLC.aspx`; un GET desde
  script no lista adjuntos. Desde Chrome sí: POST del formulario con `DWNL$grdId$ctlNN$search.x/.y` por `fetch`. Chrome deja una
  sola descarga automática por pestaña; para varios adjuntos se arma un zip en la página (JSZip) y se baja una vez. Un `fetch` desde
  la página a un servidor en 127.0.0.1 falla («Failed to fetch»).
- Foro de licitaciones: `#imgPreguntasLicitacion` lleva el `href` a `PublicView.aspx`; la fecha de «Publicación de respuestas» se
  lee ahí y puede diferir de lo anotado (un caso del 21-12: respuestas el 21-12 y no el 18-12).
- Actas de adjudicación: `#imgAdjudicacion` tiene `href` a `PreviewAwardAct.aspx`; los anexos (informe de la comisión) bajan con el
  mismo POST por fila.
- BEO del BID: la ficha PDF de cada proceso está detrás de un desafío de Cloudflare; un script recibe la página de desafío, Chrome
  la descarga a Descargas sin intervención.
- Consulta al mercado de ChileCompra: la página carga con JS; el adjunto se baja por XHR desde
  `servicios-consultas-prd.mercadopublico.cl/v1/consulta-mercado/descargar/<GUID>`.
- Sandbox 2: contenedores de GeoNode detenidos con `docker compose stop` (volúmenes intactos).

### Pendiente
- Lo de la entrada del 16-12 sigue (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape HTML).
- Sandbox 1: bajar `grist-aysen` cuando se resuelva esa licitación.

### Estado del repo
`main` con esta entrada; sin cambios de código.

## 2026-12-21 (radar, lunes, noche, sesión «Licitaciones») — armado de una oferta; sin cambios de código

### Hecho
- Sin cambios en `src/` ni en los workflows. Trabajo de ofertas en `postulaciones/` y `privado/`.
- Foro de licitaciones en Chrome: la URL de `PublicView.aspx` viene en base64 dentro del HTML de la ficha y el extensor la oculta;
  se navega con `location.href` desde JS sin mostrarla.
- Formularios .docx de bases municipales: Word (COM, `SaveAs` formato 17) convierte a PDF; la plantilla puede traer celdas con
  texto blanco y párrafos de relleno que dejan hojas vacías; los saltos de sección «página siguiente» propios no se duplican.
- Redacción con PyMuPDF: angostar el rectángulo de `search_for` (las letras vecinas que tocan el borde también se borran); para un
  dato dentro de una imagen, `apply_redactions(images=PDF_REDACT_IMAGE_PIXELS)` sobre la zona.
- guard-bases-leidas: escribir un archivo nuevo en `<oferta>/bases/` (p. ej. la transcripción del foro) obliga a releer todas las
  partes e imágenes de esas bases antes de escribir otro archivo en la carpeta.

### Pendiente
- Lo de la entrada del 16-12 sigue (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape HTML).
- Sandbox 1: bajar `grist-aysen` cuando se resuelva esa licitación. Sandbox 2: GeoNode detenido (volúmenes intactos).

### Estado del repo
`main` con esta entrada; sin cambios de código.

## 2026-12-22 (martes, sesión «revisa radar») — sin cambios de código

### Hecho
- Corrida de las 09:00 con 429; relanzada a las 17:20 (run 51160360045), correo a las 17:30, también con 429.
- Maquetas en el sandbox: el ambiente temporal se levantó, se capturó y se bajó el mismo día; puertos libres.
- Formularios de Compra Ágil: `form_input` y el primer `file_upload` sueltos, para que los guardias revisen; el resto en `browser_batch`, un archivo por
  paso con 4 s de espera. 22 adjuntos sin duplicados.
- Cierre de la noche: triages del día escritos en `privado/`; el push de `privado` funciona de nuevo. Editar y hacer commit va en un comando y el push en
  otro: `guard-push-continuidad` revisa antes de ejecutar y no ve lo que el mismo comando va a guardar.
- `guard-antecedentes.py` revienta con UnicodeEncodeError cuando el comando de Bash trae una «A» mayúscula con tilde (byte 0x81, sin equivalente en cp1252) y falla cerrado.

### Pendiente
1. Leer la entrada estándar de `guard-antecedentes.py` como UTF-8 (`sys.stdin.buffer`), con su caso en el arnés. Lo decide Sergio: es un hook global.

### Estado del repo
- `main`, solo este archivo.

## 2026-12-24 (jueves, cierre de la sesión del 23-12) — sin cambios de código

### Hecho
- Sin cambios en `src/` ni en los workflows. Trabajo de ofertas en `postulaciones/` y `privado/`.
- Ficha de proveedor de Mercado Público: `proveedor.mercadopublico.cl/ficha/<RUT>` muestra habilidad, acreditación y comportamiento. `todolicitaciones.cl/proveedor/<RUT>`
  sirve de contraste para adjudicaciones.
- `file_upload` en lote suma un máximo de 10,4 MB; una pestaña dormida cambia de tabId.

### Pendiente
1. Lo de la entrada del 16-12 (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape HTML).
2. Entrada estándar de `guard-antecedentes.py` como UTF-8: decide Sergio.

### Estado del repo
- `main`, solo este archivo.

## 2026-12-25 (viernes, cierre de la sesión del 24-12) — sin cambios de código

### Hecho
- Sin cambios en `src/` ni en los workflows. Trabajo de ofertas en `privado/` y `postulaciones/`.
- Corrida del 24-12 con 429, relanzada. Adjuntos de licitaciones: iframe del mismo origen desde el `onclick` de `#imgAdjuntos`, un POST por fila y descarga por blob; varias seguidas quedan en Descargas
  como `.tmp`, completas.
- Foro: `#imgPreguntasLicitacion` trae la dirección en el `href`; se navega con `location.href`.
- OCR y extracción de bases en las dos sandboxes. Copias por borrar cuando ya no se usen: `/var/tmp/radar1224` y `/home/aislado/salida/radar1224` (sandbox 1); `/root/r1224` y `radar1224-out` (sandbox 2).
- Control nuevo antes de informar requisitos: `~/.claude/scripts/exigencias.py <bases.txt>`; lo exige la skill de licitaciones, sección 2.

### Pendiente
1. Lo de la entrada del 16-12 (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape HTML).
2. Entrada estándar de `guard-antecedentes.py` como UTF-8: decide Sergio.

### Estado del repo
- `main`, solo este archivo.

## 2026-12-26 (sábado, cierre de la sesión «Licitaciones» iniciada el 25-12) — sin cambios de código

### Hecho
- Sin cambios en `src/` ni en los workflows. Trabajo de ofertas en `privado/` y `postulaciones/`.
- Adjuntos de Compra Ágil sin navegador: `GET servicios-compra-agil.mercadopublico.cl/v1/adjuntos-compra-agil/listar/<código>` y `/descargar/<id>`.

### Pendiente
1. Lo de la entrada del 16-12 (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape HTML).
2. Entrada estándar de `guard-antecedentes.py` como UTF-8: decide Sergio. El 26-12 falló dos veces con textos en español dentro del comando (`surrogates not allowed`).

### Estado del repo
- `main`, solo este archivo.

## 2026-12-26 (cierre de la sesion «revisa radar») — sin cambios de codigo

### Hecho
- Corrida manual del Radar correcta (run 51948661858). Sin cambios en `src/` ni en los workflows.
- Buscador publico de Compra Agil: el parametro `page_number` de la direccion no sirve para saltar de pagina (vuelve a la 1); las paginas 2 en adelante se abren con el boton. Distingue tildes: sin tilde dio 0 resultados y con tilde, 1.
- Escritorio de proveedor: el aviso de respuestas en foros abre el buscador general y no lista cuales son. El foro se lee en la ficha publica, con el boton de preguntas, que abre un marco con el texto.

### Pendiente
1. Lo de la entrada anterior.
2. `guard-antecedentes.py`: volvio a fallar con acentos dentro del comando (tercera vez). Decide Sergio.

### Estado del repo
- `main`, solo este archivo.

## 2026-12-27 — sesión «revisa radar»; sin cambios de código

### Hecho
- Sin cambios en `src/`, workflows ni configuración. El trabajo del día quedó en el repo privado.

### Pendiente
1. `guard-antecedentes.py` volvió a fallar con acentos dentro del comando (UnicodeEncodeError, cuarta vez). Decide Sergio si se arregla.

### Estado del repo
- `main`, solo este archivo.

## 2026-12-28 (lunes) — 429 a las 09:00, relanzada; sin cambios de código

### Hecho
- Run 52290418732 (09:00 Chile): Compra Ágil con 429 tras 1 solicitud, 0 ítems nuevos, exit 3. Run 52341194152 (relanzada, 20 min): correo con 118 ítems; HTTP 504 en varias palabras rotativas y en «audiovisual».
- La ficha pública del buscador cargó vacía; `resumen-cotizacion/<código>`, con sesión, muestra estado y número de cotizaciones.
- Actas de adjudicación: `#imgAdjudicacion` es un INPUT y la dirección va en su atributo `href`, no en la propiedad; los anexos bajan con un POST por fila.
- Bolsa Nacional de Empleo: «Ver respuestas» muestra las preguntas del aviso; la página se congela con scripts largos y los clics reales funcionan a ratos.

### Pendiente
1. Lo de la entrada del 16-12 (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape HTML).
2. `guard-antecedentes.py` y los acentos dentro del comando: decide Sergio.

### Estado del repo
- `main`, solo este archivo.

## 2026-12-29 (martes, sesión «revisa radar») — 429 en dos corridas, tercera en marcha; sin cambios de código

### Hecho
- Run 52515960861 (09:00 Chile): Compra Ágil con 429 tras 5 solicitudes; correo con 10 ítems. Run 52535383865 (relanzada a las 10:54): 32 páginas, 1.500 publicadas, 35 con palabra clave, 429 tras 33 solicitudes, marca 2026-12-29T08:52:23Z; correo con 19 ítems.
- Run 52538707014 (relanzada a las 11:13, 16 min, success): correo de las 11:29 con 52 ítems y listado completo; sin respuesta en «capacitación», «libro» y «publicación».
- La ficha pública del buscador (`ficha?code=`) no está vacía: tarda más de 8 segundos en cargar. Con 20 a 30 segundos de espera mostró presupuesto, cierre y número de cotizaciones en seis de seis códigos, sin sesión.
- Bases escaneadas: Tesseract está instalado en este equipo (`C:\Program Files\Tesseract-OCR`), solo con inglés; sirve para ubicar cláusulas, con errores de tildes.
- Historial de una licitación: `#imgHistorial` trae la dirección en el atributo `href`. Chrome cambia el tabId de las pestañas dormidas.

### Pendiente
1. Lo de la entrada del 16-12 (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape HTML).
2. `guard-antecedentes.py` y los acentos dentro del comando: decide Sergio. Volvió a fallar hoy.

### Estado del repo
- `main`, solo este archivo, commiteado en el cierre del 29-12. Segundo cierre del día (sesión «Licitaciones», noche): sin cambios de código.

## 2026-12-30 (miércoles, sesión «revisa el radar») — 429 en las dos corridas; sin cambios de código

### Hecho
- Run 52745487000 (09:00 Chile): 429, correo con 27 ítems. Run 52777725746 (relanzada a las 12:11): 429 otra vez, correo con 23 ítems.
- Quedó sin leer lo publicado entre las 09:13 y las 12:11, y lo que solo calza con 19 de las palabras clave.

### Pendiente
1. Relanzar el workflow y leer lo que quedó cortado.
2. Lo de la entrada del 16-12 (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape HTML).
3. `guard-antecedentes.py` y los acentos dentro del comando: decide Sergio.

### Estado del repo
- `main`, solo este archivo.

## 2026-12-31 (jueves, sesión «licitaciones») — listado completo en la relanzada; sin cambios de código

### Hecho
- Run 52960710345 (09:00 Chile): cortada por 429. Run 52971756881 (relanzada a las 10:18, 18 min, success): listado completo desde el 30-12 a las 07:13, sin 429; correo con 175 ítems.
- Sin cambios en `src/` ni en los workflows. El trabajo del día está en el repo privado.
- PDF con Chromium: una portada a página completa con `@page :first` sin margen hace que el navegador reduzca todo el documento a un 72 %. Se imprime aparte y se inserta.
- Playwright y la política de contenido: `wait_for_function` con texto usa `eval` y la política lo bloquea; se espera con `evaluate` en un ciclo.

### Pendiente
1. Lo de la entrada del 16-12 (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape HTML).
2. `guard-antecedentes.py` y los acentos dentro del comando: decide Sergio.

### Estado del repo
- `main`, solo este archivo, commit del 31-12 en la noche.

## 2027-01-01 (viernes, feriado) — corrida de las 09:00 completa, sin 429; sin cambios de código

### Hecho
- Run 53135399315 (09:00 Chile, 16 min, success): listado de Compra Ágil desde el 31-12 a las 08:18, 11 páginas, 356 publicadas, 11 con palabra clave; 54 solicitudes, sin 429; 504 en 12 búsquedas. Correo con 25 ítems y reporte semanal.
- Adjuntos de licitaciones en Chrome: un zip por pestaña, armado con JSZip, funcionó en cinco procesos.
- El Radar no cubre «Licitaciones Beta» ni las sugerencias del portal: exigen sesión iniciada.

### Pendiente
1. Lo de la entrada del 16-12 (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape HTML).
2. `guard-antecedentes.py` volvió a fallar con mayúsculas con tilde dentro del comando. Decide Sergio.

### Estado del repo
- `main`, solo este archivo.

## 2027-01-02 (sábado, sesión «Licitaciones») — corrida manual completa, sin 429; sin cambios de código

### Hecho
- Run 53301587119 (manual, 10:07 Chile, 16 min, success): listado de Compra Ágil desde el 01-01 a las 07:00, 5 páginas, 7 publicadas, 0 con palabra clave; 76 solicitudes, sin 429; 504 en 12 búsquedas. Correo con 144 ítems, todos de palabra suelta. Espejo de ChileCompra del 01-01 a las 08:35.
- Adjuntos de Compra Ágil: 16 códigos bajados con un GET de Python, sin navegador ni sesión. El trabajo del día está en el repo privado.

### Pendiente
1. Lo de la entrada del 16-12 (429 a las 09:00 y relanzar sola, cierre de Compra Ágil contra la ficha, escape HTML).
2. `guard-antecedentes.py`: falló otra vez con mayúsculas con tilde, y un comando que nombra solo la raíz de `postulaciones` le exige las fuentes de una oferta ajena. Decide Sergio.

### Estado del repo
- `main`, solo este archivo.
