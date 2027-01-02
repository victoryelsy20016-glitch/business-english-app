# Rediseño del libro: PUBLICADO en la app (24 dic. 2026, bep-v306)

Víctor dio la orden y el rediseño completo (pp. 2-167) está en `main`. La p. 1 es la portada original.
**Desde ahora las páginas del libro salen de esta carpeta**, no de `unitN.py` / `hires.py` / `integrate*.py` (esos generan el diseño antiguo: no usarlos para regenerar páginas).

Para cambiar una página y publicarla:
1. `cd src/book/rediseno/fonts && npm install` (una vez por chat).
2. `python3 src/book/rediseno/integrar.py render /tmp/rd unit8r 88,89` (módulo y páginas; sin páginas = todo el módulo). Hace JPG, WebP 1920/2560, SVG y mide los botones. Aspecto fijo: SIMPLE=1 PANO=terraza-azul READ=mapa.
3. `python3 src/book/rediseno/integrar.py apply /tmp/rd` (copia a `pages/` y actualiza `book.js`).
4. Si cambia un texto que también está en la app o en las notas del profesor: añadirlo a `textos_app.py` y ejecutarlo.
5. `python3 src/book/rediseno/tb_paginas.py` (rehace las páginas de notas de los PDF del profesor, que llevan la miniatura de la página).
6. Subir VERSION en `sw.js`, PR y merge.

Hecho al publicar: "purple" → "brown" (U3, U5, U10, U12) y "purple/red" → "green/orange" (U1) en app y notas del profesor; "Look at the photo" (U2, ej. 16) y "A change of plan" (p. 59) en las notas; vuelven los botones de la p. 39 (Review 1), que se habían perdido.
Pendiente: 15 botones de la app caen encima de la pestaña del borde (pp. 39, 58, 67, 68, 73, 86, 90, 91, 96, 100, 102, 116); fotos definitivas.
Tarjetas de unidad (bep-v311): pages/card-uN.jpg (640x480) y pages/hd/card-uN.webp (1280x960) salen de la foto de apertura de cada unidad (foto/tranvia, u2-paulista, u3-patio, u4-reunion, u5-rotterdam, u6-feria, u7-atencion, u8-tienda, u9-influencer, u10-mesa, u11-auditorio, u12-terraza), recortadas al centro; no usar cards_hd.py (pone las fotos antiguas). Las mismas tarjetas se ven en vocabulario y en Mi progreso.

Language Analytics (bep-v314): `skills.js` dice qué practica cada pregunta (etiquetadas las Unidades 1-3 y Review 1; para añadir una unidad, etiquetar ahí sus ejercicios). La app guarda cada respuesta en el teléfono (`lalog`) y la pantalla `#analytics` la analiza. Si se cambia el orden o el número de preguntas de un ejercicio en book.js, revisar su línea en `skills.js`.

Informe editorial ELT (24 dic. 2026, bep-v318): aplicados los fallos del informe en libro, claves y app, menos los audios.
- Audioscripts: la fuente es `book.js`. Tras cambiar un guion, `python3` con `sync_tracks` ya no hace falta para las páginas (backr.py lee `book.js` en las 12 unidades); `contentN.py` y `reviews.py` se dejaron iguales a `book.js`.
- Segunda escucha con pista "b" en las 12 unidades (5.3b, 5.4b … 12.4b): al grabar, la "b" es la misma grabación que su pista.
- Tipografía: `r1kit.curly()` pone apóstrofos y comillas tipográficos al renderizar (integrar.py) y pasa las comillas simples de cita a dobles; `text-wrap:pretty` evita palabras sueltas al final de párrafo. En el código se sigue escribiendo con comillas rectas.
- Writing, ej. 21: cada parte del modelo lleva número además de color (contador CSS `hlc` en r1kit.py); el número va también en la muestra de color de la clave.
- Pestaña del borde: STEP = 23,4 mm (antes 24,75), para que la de la Unidad 12 no pase del pie.
- Portada (31 dic. 2026): foto nueva en 8K (foto/portada.jpg, limpia y sin difuminado); se pasa a la app con `python3 src/book/portada_app.py`, que pone el difuminado gris aparte. Subtítulo "12 units for the real world of work"; sale de `../frontmatter.py` p1() con `kit.doc` (no del rediseño).
- Historia: el primer envío son dos contenedores para Busan (3 de octubre); el tercero, de un cliente de Recife, es el que se cruzó (Unidad 7). Rafael pasa a "finance manager" en la Unidad 10.
- Pendiente con los audios: regrabar 1.4 si se cambia "food-tech start-up"; el presentador de 2.3 dice "request".

Fotocopiables y tests del profesor (24 dic. 2026, bep-v319): revisados y corregidos en las 12 unidades.
- Fuente: `../content13tb.py` (Unidades 1–3, antes no tenían fuente) y `PHOTOCOPIABLES` / `TEST` en `../content4.py` … `../content12.py`.
- `python3 src/book/build_tb_extras.py [--dry] [unidades]` rehace las tres últimas páginas T de cada unidad (fotocopiables, test, clave) y las mete en todos los PDF de `teacher/`. Avisa si una página se llena. Las notas siguen saliendo de `teacher.js` con `tb_paginas.py` (acepta números de página: `tb_paginas.py 51`).
- Criterios: en el ejercicio B la opción correcta va primera en 5 de 10 frases, sin patrón; ningún T/F alterna T F T F; "Underline the correct option in each sentence."; el modelo de Writing tiene las palabras que pide la tarea (el número lo cuenta `tb.words`); las claves de los fotocopiables con una sola solución van en la página de la clave del test.

---

# Rediseño de la Unidad 1 (prueba, sin publicar)

Estado: **versión 9** (19 dic. 2026). No toca el libro publicado: `unit1.py`, `kit.py`, `book.js` y las páginas siguen igual.
Las 10 páginas de la versión 9 están en `muestras/`.

## Cómo seguir en un chat nuevo

1. Clonar el repo y cambiar a la rama `rediseno-u1`.
2. Instalar la fuente de los títulos: `cd src/book/rediseno/fonts && npm install`
3. Renderizar: `cd src/book/rediseno && python3 build.py /tmp/r1` (con `DPI=200` delante para más resolución; `python3 build.py /tmp/r1 10,11` solo esas páginas).
   El script avisa si el contenido de alguna página pasa de la línea del pie (282,4 mm).

## Archivos

- `r1kit.py`: todo el aspecto nuevo (CSS, cuadros, cabecera de sección, pestaña del borde). Va por capas: la base, luego `v2` (más color) y `v3` (gama más oscura y "senior", más color). Para cambiar colores, tocar la capa `v3` del final.
- `unit1r.py`: copia de `unit1.py` con el mismo contenido; solo cambia el aspecto y algunos detalles de maquetación de la apertura, Connected y Writing.
- `build.py`: renderiza a JPG con Chrome (igual que `render.py`).

## Sistema de diseño (lo que pidió Víctor)

- Cada sección se reconoce por **un solo color**, repetido igual en todas las unidades; nunca un color distinto por página ni páginas de un solo color ni oscuras. **Sin morado ni rosado.**
- Colores v3: Vocabulary y Connected **vino tinto** `#7b1e34` (v3: verde petróleo) · Grammar y Real-world task **dorado** `#e0a019` · Reading, apertura e In a nutshell **azul** `#1e5cab` · Functional language / Pronunciation **terracota** `#cc4c28` · Writing **verde bosque** `#2f7b3b` · tinta común azul marino `#14233b`.
- El color de la sección va en: bloque del número de unidad, pestaña del borde, icono y etiqueta de sección, raya del título, números de ejercicio, cabeceras de tabla, primera columna de las tablas de escribir, número de página.
- Tipografía: títulos en **Source Serif 4** (600); texto en Inter; la lectura (Reading) en serif, como un artículo sobre papel con capitular.
- Cuadros con forma y color fijos en todo el libro: Useful language (cabecera azul marino, fondo azul claro) · Check the rules (crema, borde dorado, icono G) · Common errors / Do–Avoid (gris azulado, icono rojo, ✗ rojo / ✓ verde) · Strategy (hoja de libreta amarilla con borde terracota) · Business culture (azul marino) · Next in Connected (verde petróleo claro) · In the app (azul claro) · My performance (verde claro, etiqueta verde sobre el borde) · Scenario (dorado claro).
- Fila de ejemplo (EX) de las tablas y casillas de ejemplo en amarillo suave.

## Comentarios de Víctor

- v1: "muy gris", faltaba color en las unidades y los cuadros.
- v2: el turquesa no le convencía; lo quería "más senior", un poco más oscuro, y un poco más de color en general → v3.
- v3: "se ve muy plano": cambiar el verde petróleo por **vino tinto** (`#7b1e34`, tinte claro arena `#f6eee6`, sin rosado), cuadros con color sin exagerar y aspecto más tridimensional (sombras suaves, relieve en números y pestañas), Strategy y My performance / tips como **hojas arrancadas de libreta** (borde rasgado, agujeritos, renglones, cinta o chincheta) flotando sobre la página; también las notas de las fotos de la apertura → v4 (capas `v4` y `v4b` al final de `r1kit.py`; sin `filter` ni `mask`, porque Chrome rasteriza el texto en el PDF).
- v4: "sigue simplón, le falta diseño": más tridimensionalidad, bordecitos negros, ocre, cuadros con un poco más de color y que cada cuadro tenga una razón de ser → v5 (contorno casi negro `#1b2130` y sombras duras desplazadas en números, pestañas, tablas, cuadros, fotos y tarjetas; ocre `#c47f12` como segundo acento) y v6 (cada cuadro con forma propia: Check the rules = ficha con pestaña de carpeta; Useful language = bocadillo; Common errors = hoja cuadriculada corregida con sello CHECK!; Business culture = globo; Next in Connected = reproductor con barra de progreso; In the app = móvil; Scenario = billete con muescas; tarjetas de rol = acreditaciones con ranura).
- v6: el ocre fuera, en su lugar **azul navy** en todo; la apertura de la unidad "muy blanca/pálida": cargarla de color como las aperturas de las editoriales grandes → v7 (p. 8 con panel navy a sangre arriba, trama de puntos y franja con los colores de sección; p. 9 con la banda de fotos en navy).
- v7: "vino tinto por el azul navy, a ver cómo se ve" → v8 (prueba): Vocabulary y Connected en navy en lugar de vino tinto (capa `v8` al final de `r1kit.py`; para volver al vino tinto basta con quitar esa capa; la v7 está en el commit 966a179).

## Cambios de contenido que habría que llevar a la app si se aprueba

- p. 15, ej. 21: los colores del texto modelo pasan de "purple" a "green" y de "red" a "orange" (sin morado ni rosado).
- Los objetivos de la unidad pasan de la p. 8 a la parte de arriba de la p. 9 ("In this unit").

## Para aplicarlo al libro (cuando lo apruebe)

Pasar el CSS de `r1kit.py` a `kit.py` / `ukit.py`, asignar la sección de cada página en cada `unitN.py` (como `SECOF` en `unit1r.py`), regenerar las páginas e integrarlas como siempre (ver modelo de corrección), y extenderlo a U2–U12, Reviews y extras.

- v9: marcas de agua sutiles (idea del usuario, 20 dic. 2026: dibujos de línea del mundo/ciudades, 2 por página, cortados por el borde, elegantes y discretos). `wm.py` dibuja monumentos de las ciudades de cada página (Milán: Duomo; Chicago: Willis Tower y The Bean; Fráncfort; Accra; Hamburgo; Róterdam; Lisboa; Madrid; Seúl; São Paulo; El Cairo; Casablanca; Bangalore) en navy al 12 %; la tabla `PLACE` da página, posición y tamaño; se inserta desde `page()` en `r1kit.py` (capa v9: `.wm` detrás del contenido, z-index -1).
- v10: "verde no": Writing pasa de verde a vino tinto (capa v10 en r1kit.py); solo quedan en verde los ✓ de correcto y el resaltado 'green' del ejercicio de colores.
- v11 (20 dic. 2026, mejoras propuestas por Claude y aprobadas): un solo efecto (contorno + sombra dura) reservado a los cuadros; números, pestañas, tablas, fotos y texto de lectura planos, sin degradados ni sombras suaves; Reading en azul cerúleo `#1f86c9` y Speaking en naranja `#dd6a2a` para separarlos del navy y del vino tinto; Strategy y My performance anchos sin inclinar (solo se inclina la nota pequeña); marcas de agua solo en la apertura (pp. 8-9) y en la página final (p. 17). Pendiente para imprenta: 3 mm de sangrado en el panel navy de la portada y prueba impresa de tintes claros y marcas de agua.
- v12 a v17 (22 dic. 2026, prueba con Víctor, sin publicar):
  - Color por sección: Vocabulary azul #2b4c7e, Grammar azul #1e5cab, Reading dorado, Speaking naranja, Connected navy, Writing azul claro, Task rojo apagado, Nutshell gris azulado. Nada de vino tinto, verde, morado ni rosa. El rojo de Task quedó por decidir (recomendación: dejarlo).
  - Pestaña del borde: color = sección, altura = unidad (escalera de 24,75 mm por unidad). Alternativa por decidir: cada sección siempre a la misma altura, que se ve mejor en el canto del libro.
  - Apertura (pp. 8-9): fotos de Lisboa a sangre (foto/tranvia.jpg, foto/terraza.jpg) con el título encima y las 4 personas en tarjetas. Aprobada: "quedó genial". No tocar.
  - Páginas con foto (10, 12, 14, 16): foto limpia arriba, de borde a borde, y título debajo sobre blanco (tabla HERO en r1kit.py). Sin difuminado azul, sin cuadros al lado de la foto, sin línea de color debajo. Las páginas de la derecha van sin foto.
  - Probado y descartado: dibujos de línea (il.py), objetos recortados en las cabeceras (ob.py, obj/), degradado navy sobre las fotos, panel de color con curva. il.py y ob.py se conservan pero no se usan.
  - Fotos hechas gratis por Víctor en Gemini (unos 1120-1400 px): faltan en alta resolución para imprenta; la de la p. 14 es la más floja.
- Prueba B (22 dic. 2026, noche; se activa al renderizar): `SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - SIMPLE=1 (simple.css): solo tres familias de cuadro: fondo claro liso (consulta), blanco con línea gris fina, y hoja de libreta amarilla solo para Strategy. Pendiente de que Víctor la confirme.
  - PANO=terraza-azul: una sola foto panorámica en las pp. 14-15 (terraza, río y puente 25 de Abril a la hora azul). Le gustó mucho ("genial"). Regla suya: UNA doble página panorámica por unidad, sin personas cerca ni nada importante en el pliegue. Otras opciones: terraza, salon, copas.
  - Pendiente: la p. 15 tiene 7 líneas para escribir en lugar de 11; ampliar la foto (1493 px) para imprenta.
- Unidad 2, pp. 24-25 (22 dic. 2026, prueba; idea de Víctor): Leo de mañana en São Paulo (izquierda) y Hana de noche en Seúl (derecha), frente a frente, en una sola foto con la luz pasando del día a la noche (foto/pano-u2-dia-noche.jpg). Marca de agua: sol en la 24, luna en la 25 (sunmoon en r1kit.py).
  `UNIT=unit2r SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x 24` (de momento solo están revisadas la 24 y la 25; el resto de unit2r.py es copia sin adaptar).
  - Pendiente: la foto de Hana en la videollamada (u2-call-hana) tiene ventana de día y son las 8 de la noche en Seúl; en la p. 25 hay 7 líneas para escribir en lugar de 11.
  - Panorámica siempre en Connected + Writing, una por unidad.
- U2, pp. 24-25 (22 dic. 2026): panorámica nueva de Víctor con edificios reconocibles de São Paulo (foto/pano-u2-saopaulo.jpg, y=-72). La anterior sigue en foto/pano-u2-dia-noche.jpg. Hana ya con el pelo largo, liso y sin flequillo, como en su retrato (corregido por Víctor en Gemini). Víctor: "quedó fenomenal". Falta la foto nocturna de Hana en la videollamada.
- Sol y luna de las pp. 24-25 (22 dic. 2026): Víctor los quiere casi invisibles, como un detalle que el lector descubra. Ya no son marca de agua grande: ahora miden unos 4 mm, en línea fina, junto al número de página (sol en la 24, luna en la 25).
- U1, p. 12 (22 dic. 2026, prueba; idea de Víctor): READ=mapa pone en "Making connections" un mapa de la Tierra con luces que van de Hamburg, Casablanca y Bangalore (ciudades de los personajes de la lectura) a Lisbon (foto/mapa-conexiones.jpg; los nombres los pone r1kit.py, tabla `cities`). Sin READ=mapa sale la foto de Priya y Daniel. Falta que Víctor elija; Claude recomienda el mapa.
- Unidad 2 completa (22 dic. 2026, noche): pp. 18-27 con el mismo sistema que la Unidad 1. `UNIT=unit2r SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - Fotos de Víctor (Gemini): u2-paulista (18, Avenida Paulista y MASP), u2-oficina (19), u2-manos (20), u2-caminos (22, carreteras que se dividen = elegir el canal), u2-lunes (26). Sin foto: 21, 23 y 27.
  - Apertura: los mensajes A-D del ej. 1 son las tarjetas (mcard) y están todos en la p. 18.
  - p. 22: Business culture pasa al pie, a todo el ancho. Textos y ejercicios sin cambios.
  - Decisiones de Víctor: el mismo sistema en todas las unidades (cambian la ciudad y las fotos); las páginas 11, 13 y 17 se quedan limpias ("lo simple también decora"); no llenar el libro de fotos. Las fotos definitivas para imprenta se harán al final con una IA de pago.
  - Pendiente: foto nocturna de Hana en la videollamada de la p. 24.
- U2, apertura (22 dic. 2026, noche): a Víctor los cuadros A-D sobre la foto le parecían intrusivos. Ahora la foto va limpia (126 mm) y los mensajes van debajo, sobre blanco, con línea gris fina y sin sombra. Regla para las aperturas siguientes: no tapar la foto con cuadros grandes. La apertura de la U1 no se toca.

- Unidad 3 completa (23 dic. 2026): pp. 28-37 con el mismo sistema. `UNIT=unit3r SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - Ciudad: São Paulo, pero otra cara que en la U2 (ladrillo, luz cálida, comida). Verdeo está en una antigua fábrica restaurada.
  - Fotos de Víctor (Gemini): u3-patio (28), u3-mercado (29, Mercado Municipal), u3-ventanas (30, un departamento por ventana), u3-avena (32), pano-u3-verdeo (34-35), u3-acreditaciones (36). Sin foto: 31, 33 y 37. En la 29 siguen los retratos A-D antiguos.
  - pano-u3-verdeo-alta.jpg: la misma foto con la mitad derecha subida poco a poco (82 px) para que en la franja se vean las operarias y las barritas. Si llega una foto con la cámara más lejos, usar esa sin retocar.
  - p. 35, ej. 21: el texto nombra "purple", "teal" y "red"; se han dejado esos colores porque los textos no se cambian. Pendiente de que Víctor diga si se cambian (también en la app).

- Unidad 4 completa (23 dic. 2026): pp. 42-51. `UNIT=unit4r SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - Ambiente: São Paulo una mañana de lluvia, luz azulada fuera y lámparas cálidas dentro; en la 43, Seúl (Bukchon), la ciudad de la que hablan en la reunión.
  - Fotos de Víctor (Gemini): u4-reunion (42), u4-seul (43), u4-mesa (44), u4-corta (46), pano-u4-lluvia (48-49), u4-votar (50). Sin foto: 45, 47 y 51.
  - u4-reunion: la compañera de espaldas llevaba blazer mostaza y parecía Hana, que está en la pantalla; se ha pasado a gris azulado.
  - CARA DE LEO: la buena es la de la p. 4 y la de img/u4-connected.jpg (cara ancha, pelo muy corto, barba corta y cerrada). No usar como referencia la panorámica de la U3: ahí Leo sale distinto y hay que rehacerla.
  - Review 1 (pp. 38-41): pendiente de rediseñar.

- Review 1 (23 dic. 2026): pp. 38-41, SIN fotos (decisión de Víctor). `UNIT=review1r SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - review1r.py toma el contenido de ../review1.py y ../reviews.py y solo cambia el aspecto; sirve de base para las Reviews 2-4. Todo en navy, pestaña "R1" a la altura de la última unidad que repasa.
  - Se quita la foto de la p. 41 (r1-culture): ningún ejercicio la nombra.
- U3, p. 35, ej. 21 (23 dic. 2026): Víctor aprueba cambiar "purple" por "brown" (marrón claro #d9bfa3; el naranja se confundía con el ámbar y el rojo). Al integrar el rediseño hay que cambiarlo también en la app y en las notas del profesor.

- Unidad 5 completa (23 dic. 2026): pp. 52-61. `UNIT=unit5r SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - Ciudad: Róterdam (agua, viento, cristal, amarillo; sin ladrillo rojo).
  - Fotos de Víctor (Gemini): u5-rotterdam (52), u5-cubos (53), u5-calendario (54), u5-singapur (56), pano-u5-wifi (58-59), u5-tres (60). Sin foto: 55, 57 y 61.
  - pano-u5-wifi-ancha.jpg: la misma foto con la pared izquierda ensanchada, sin la sombra de la pared y con la cama y la maleta 45 px más arriba, para que la maleta entre en la franja.
  - p. 55: en Check the rules la estructura va en negrita (el original tenía cursivas anidadas por error; el texto no cambia).
  - p. 59, ej. 21: los colores del correo y los de la clave no coincidían en este diseño; ahora son los mismos. "purple" pasa a "brown", como en la p. 35: cambiarlo también en la app (u5a16) y en las notas del profesor.
- Víctor (23 dic. 2026): no insistir ahora en que la cara de Leo sea exacta; todas las fotos se rehacen al final con la IA de pago. La panorámica de la U3 se queda como está.

- Unidad 6 completa (23 dic. 2026): pp. 62-71. `UNIT=unit6r SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - Ciudad: Busan (mar, cristal, sin ladrillo).
  - Fotos de Víctor (Gemini): u6-gamcheon (63), u6-maleta (64), u6-terraza (66), pano-u6-lluvia (68-69: Leo sin maleta y con el móvil muerto, el taxi que lo recoge), u6-plano (70). Sin foto: 65, 67 y 71.
  - PENDIENTE: la foto de la p. 62 es provisional (img/u6-hero.jpg, la del libro). Cuando llegue la feria nueva: guardarla como foto/u6-feria.jpg y cambiar FERIA en unit6r.py. Tiene que ser una feria: el ej. 1a pregunta dónde está la gente.
  - Textos y ejercicios sin cambios. p. 69: 5 líneas para escribir.
- U2, pp. 24-25 (23 dic. 2026; idea de Víctor): fuera la pantalla de la videollamada (era redundante con la panorámica). En su lugar, dos micrófonos pequeños en las esquinas de la foto: el de Leo silenciado (rojo), el de Hana encendido (`mics` en r1kit.py). El ej. 16 dice "Look at the photo" en vez de "Look at the screen": al integrar, cambiarlo también en la app y en las notas del profesor. Ya no hace falta la foto nocturna de Hana.
- U5, p. 60 (23 dic. 2026; idea de Víctor): tres relojes de pared analógicos en lugar de los tres portátiles. Foto de Víctor (ChatGPT) sin agujas; relojes.py dibuja las horas (10:10, 15:10, 22:10) y r1kit.py (`clocks`) escribe los nombres. São Paulo y Seúl se llevan 12 h, por eso llevan a.m. / p.m.

- Review 2 (23 dic. 2026): pp. 72-75, SIN fotos. `UNIT=review2r SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - Textos sin cambios. Se quita la foto de la p. 75 (r2-culture; ningún ejercicio la nombra), "My progress" pasa debajo del texto, y se añaden líneas para escribir: preguntas de los ej. 2 y 9, 7 líneas en el ej. 6 (antes 2) y 4 en el ej. 7.

- Vercel (23 dic. 2026): vercel.json hace que solo `main` cree copias (el plan gratis tiene 10 GB y cada copia pesa unos 420 MB). Toda rama nueva tiene que llevar ese archivo; si sale de `main`, ya lo lleva.

- Unidad 7 completa (23 dic. 2026): pp. 76-85. `UNIT=unit7r SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - Ciudad: Santos (puerto, grúas, luz de día); la panorámica pasa en Seúl de noche.
  - Fotos de Víctor (ChatGPT): u7-atencion (76), u7-santos (77), u7-paquete (78), u7-entrega (80), pano-u7-almacen (82-83), u7-cascos (84). Sin foto: 79, 81 y 85.
  - pano-u7-almacen-pliegue.jpg: la misma foto, recortada por la izquierda y con la mitad derecha un 12 % más ancha, para que el pliegue caiga entre dos cajas.
  - Textos y ejercicios sin cambios. p. 83: 4 líneas para escribir, como en el original.
- U6, p. 62 (23 dic. 2026): ya lleva la feria de Busan definitiva (foto/u6-feria.jpg). La Unidad 6 no tiene nada pendiente.
- Writing, norma para las 12 unidades (23 dic. 2026, aprobada por Víctor): la instrucción del texto largo termina en "Write in your notebook." y las líneas de la página (4-7) quedan para apuntar ideas. Hecho en U1-U7 (pp. 15, 25, 35, 49, 59, 69, 83; en la U1 va dentro de la frase: "Write your profile (100–130 words) in your notebook. Then …"). Hacerlo igual en U8-U12. Al integrar el rediseño, cambiarlo también en la app y en las notas del profesor.
- U5, p. 59 (23 dic. 2026; aviso de Víctor): el título pasa de "Can we move our call?" a "A change of plan", porque repetía el del episodio de la p. 58 ("Can we move the call?", que no se toca). Al integrar, cambiarlo también en teacher.js (p. 59) y, si sale, en la app.

- Portada nueva, PROPUESTA sin aprobar (23 dic. 2026): `python3 portada.py /tmp/portada` (necesita s1.jpg y s2.jpg, dos dobles páginas del interior, en esa carpeta). Misma foto de siempre (foto/portada.jpg), título en Source Serif 4, nivel B1+ grande; fuera el subtítulo de la U1, el turquesa, el ocre y las tres fotitos.
  - Serie: misma composición; cambia el color (B1+ navy, B2 teja, C1 azul claro). Lomo de 10 mm calculado para 168 páginas en papel blanco a color de KDP: recalcular al final.
  - Idea "escena de la historia" (23 dic. 2026, sin decidir): una persona con maleta ante una ciudad. `FOTO=portada-busan` o `FOTO=portada-lisboa python3 portada.py /tmp/portada`. Son recortes de u6-gamcheon y tranvia, solo para probar: tienen poca resolución. Si se elige, hace falta foto nueva en alta calidad y con la persona más grande.

- Unidad 8 completa (23 dic. 2026): pp. 86-95. `UNIT=unit8r SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - Ciudad: Seúl de día y con nieve.
  - Fotos de Víctor: u8-tienda (86), u8-seul-nieve (87), u8-mochila (88), u8-taladro (90), pano-u8-cata (92-93), u8-demo (94). Sin foto: 89, 91 y 95. En la 87 siguen las fotos antiguas de la silla y los auriculares.
  - u8-mochila y u8-taladro: la pared lisa está ensanchada para que el objeto entre entero en la franja.
  - Textos y ejercicios sin cambios, salvo "Write in your notebook" (p. 93). Los cuadros Strategy pasan de columna en la 91 (derecha) y la 93 (izquierda), porque no cabían.
  - Sin usar: extra-negociacion.jpg (tres personas en una mesa), por si sirve en la Unidad 10.
- U5, pp. 58-59 (23 dic. 2026; idea de Víctor): la pared lisa detrás de Leo es ahora más ventanal con la ciudad (foto/pano-u5-ventanal.jpg, hecha con ventanal_u5.py a partir de pano-u5-wifi-ancha.jpg). En las fotos definitivas, pedirlo así: ventana de lado a lado detrás de Leo.

- Unidad 9 completa (23 dic. 2026): pp. 96-105. `UNIT=unit9r SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - Ciudad: Seúl en verano (río Han, verde, sol).
  - Fotos de Víctor (Gemini): u9-influencer (96), u9-han (97), u9-paraguas (98), u9-te (100), pano-u9-viral (102-103), u9-ascensor (104). Sin foto: 99, 101 y 105.
  - pano-u9-viral-ancha.jpg (ventanal_u9.py): una hoja de ventana más en el centro, para que quepan las personas y el portátil en la franja.
  - p. 97: fuera la foto antigua de la tienda (ningún ejercicio la nombra); los comentarios de los clientes van en una ficha.
  - Textos sin cambios, salvo "Write in your notebook" (p. 103).
- Review 3 (23 dic. 2026): pp. 106-109, SIN fotos. `UNIT=review3r ...`. Fuera la foto de la p. 109 (r3-culture). p. 108: barras del gráfico corregidas (la longitud no correspondía al porcentaje); al integrar, corregirlo también en ../reviews.py.

- Unidad 10 completa (23 dic. 2026): pp. 110-119. `UNIT=unit10r SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - Ciudad: Seúl a principios de marzo (luz dorada, una escena de noche; el correo de la p. 117 habla del 6 de marzo).
  - Fotos de Víctor (Gemini): u10-mesa (110), u10-noche (111), u10-mercado (112), u10-naranja (114), pano-u10-final (116-117), u10-cafe (118). Sin foto: 113, 115 y 119.
  - p. 111: las notas de la pizarra van en una ficha y la regla de Rafael en una hoja amarilla; el pie de foto "the night before" pasa a la ficha.
  - Textos sin cambios, salvo "Write in your notebook" (p. 117) y "purple" → "brown" (p. 117, ej. 21): cambiar los dos también en la app (u10a16) y en las notas del profesor.
  - Leo sale casi rapado: en los próximos prompts, "short dark hair with natural volume on top and a full hairline" en lugar de "very short".

- Fotos cambiadas a petición de Víctor (23 dic. 2026). Criterio para TODAS las panorámicas: las personas de la escena van juntas y cerca, en una mesa corta, enteras en la página IZQUIERDA (ahí está el ej. 16, "Look at the photo"); la derecha se completa con oficina o ventana. Nunca separadas en los extremos de una mesa larga ni pantallas mirando a la cámara sin motivo.
  - pp. 48-49 (U4): pano-u4-equipo-ancha. pp. 102-103 (U9): pano-u9-oficina-ancha. pp. 116-117 (U10): pano-u10-cara-ancha. `encuadres.py` las hace a partir de las originales: ensancha la zona sin personas para que el pliegue no corte a nadie.
  - pp. 88-89 (U8; idea de Víctor): una sola foto, pano-u8-banco-ancha: teléfono antiguo y móvil a la izquierda, maleta grande y pequeña a la derecha, el centro vacío. Sustituye a la mochila. La p. 89 (Grammar) pasa a llevar foto; textos sin cambios. Así la U8 tiene dos panorámicas (88-89 y 92-93).
  - p. 90: el taladro se queda.

- Unidad 11 completa (23 dic. 2026): pp. 120-129. `UNIT=unit11r SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - Ciudad: São Paulo en junio (puente Octávio Frias); la panorámica pasa en Seúl de noche.
  - Fotos de Víctor (Gemini y ChatGPT): u11-auditorio (120), u11-saopaulo (121), u11-escalera (122), u11-aburridos (124), pano-u11-pitch (126-127), u11-resultados (128). Sin foto: 123, 125 y 129.
  - p. 121: los cuatro gráficos A-D van en fila debajo de la foto (función `mini`), con los mismos datos.
  - p. 127: la tabla del ej. 23 pasa a todo el ancho, al pie. Textos sin cambios, salvo "Write in your notebook" (ej. 23) y "purple" → "brown" (ej. de colores B21, que no está puesto en ninguna página).
  - Siguiente: Unidad 12 y Review 4.

- Unidad 12 completa (23 dic. 2026): pp. 130-139. `UNIT=unit12r SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - Ciudad: Seúl a principios de verano.
  - Fotos de Víctor: u12-terraza (130), u12-seul (131), u12-cima (132), u12-escuchar (134), pano-u12-brindis (136-137), u12-entrevista (138). Sin foto: 133, 135 y 139. En la 131 siguen los tres retratos antiguos de los jefes (el ej. 2 los usa).
  - u12-seul y u12-cima son de una tanda anterior de Gemini que no se usó en la U11.
  - pano-u12-brindis-ancha.jpg (encuadres.py): la parte derecha ensanchada para que el pliegue no corte a Marina. Leo lleva la camisa blanca ("lucky shirt", ep. 6 y 12).
  - p. 135: la nota Strategy pasa a la columna izquierda. Textos sin cambios, salvo "Write in your notebook" (p. 137) y "purple" → "brown" (p. 137, ej. 21): cambiar los dos también en la app y en las notas del profesor.
- Review 4 (23 dic. 2026): pp. 140-143, SIN fotos. `UNIT=review4r ...`. Fuera la foto de la p. 143 (r4-culture); la línea del gráfico de la p. 142, en azul.
- Con esto están rediseñadas todas las unidades y Reviews (pp. 8-143). Falta: páginas del principio y del final (gramática, wordlist, audioscripts), portada, integrar en main cuando Víctor lo diga y las fotos definitivas.

- Páginas finales (23 dic. 2026): pp. 144-167, SIN fotos. `UNIT=backr SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - backr.py toma el contenido de ../back13.py, ../extras.py y ../extras2.py y lo recoloca; los textos no cambian. No se mueve ninguna página (las unidades remiten a "audioscript on page N").
  - Pestaña del borde a la altura de su unidad, como en las unidades: Grammar azul, Wordlist azul oscuro, Audio navy.
  - Gramática (144-150): una franja por unidad con su número y título; donde sobra sitio, líneas "My own examples" (nuevo).
  - Wordlist (151-154): una unidad por columna, tres por página. La p. 155 queda libre y pasa a ser "My own words" (nuevo): tabla para apuntar palabras propias, con EX.
  - Audioscripts (156-167): una unidad por página, con ficha de audio, título y página en cada pista. Mismo tamaño de letra en las 12.
  - Al integrar: integrate_back.py usa los módulos antiguos; hay que apuntarlo a backr.PAGES.
- Falta: páginas del principio (1-7), portada, integrar en main cuando Víctor lo diga y las fotos definitivas.

- U8, pp. 92-93 (23 dic. 2026; idea de Víctor): mesa más corta y las dos parejas más cerca (foto/pano-u8-cata-cerca.jpg, hecha con cata_u8.py a partir de pano-u8-cata.jpg). El pliegue cae en el centro vacío de la mesa. En las fotos definitivas, pedirlo así.

- Páginas del principio (23 dic. 2026): pp. 1-7. `UNIT=frontr SIMPLE=1 PANO=terraza-azul DPI=300 python3 build.py /tmp/x`
  - frontr.py: textos de ../frontmatter.py. p. 1: propuesta de portada, PROVISIONAL (falta que Víctor decida). p. 3: las diez páginas de una unidad con el color y el icono de cada sección, y una frase nueva sobre los colores y la pestaña. p. 4: tres fotos de las ciudades de la serie. pp. 5-7: índice con la foto de la ciudad o escena de cada unidad.
  - p. 3: se quita "Classroom language" de "At the back of the book": esa sección no existe en el libro. Al integrar, corregirlo también en ../frontmatter.py.
  - Pendiente: retratos de la p. 4 (fm-*.jpg) a 146 px; rehacerlos con las fotos definitivas.
- Con esto está rediseñado el libro entero (pp. 1-167). Falta: decidir la portada, repaso de Víctor, fotos definitivas e integrar en main cuando lo diga.

- Portada (23 dic. 2026, noche): a Víctor la propuesta con la foto de la pareja le seguía pareciendo "el antiguo diseño". portadas3.py hace dos opciones con el sistema del interior: A = Lisboa con el tranvía (puesta como p. 1, provisional; recomendada) y B = nueve escenas del libro sobre navy. Falta que elija. Para imprenta hace falta la foto de Lisboa en alta (ahora 1120 px).

- PORTADA DECIDIDA (23 dic. 2026): Víctor se queda con la portada ORIGINAL, sin cambios. Las propuestas (portada.py, portadas3.py) quedan descartadas; no volver a proponerlas.

Fotos definitivas (30-31 dic. 2026): se hacen en ElevenLabs con Nano Banana 3 (4K las aperturas y panorámicas, 2K el resto). Hechas: caras de los cuatro personajes (img/fm-*.jpg), toda la Unidad 1, las 12 panorámicas (U2-U12, 5000 px de ancho) y 12 aperturas (u2-paulista, u3-patio, u4-reunion, u5-rotterdam, u6-gamcheon, u7-santos, u8-tienda, u9-han, u10-mesa, u10-noche, u11-saopaulo, u12-terraza; 3000 px).
- Personajes: pedirlas SIEMPRE con los retratos nuevos (img/fm-leo, fm-hana, fm-tom, fm-emma) como referencia y con las cabezas de la foto antigua tapadas con un óvalo gris; si se ven las caras antiguas, el modelo las copia. Leo: pelo muy corto y liso, sin rizos. Referencias tapadas: rama `fotos-referencia` (no se publica).
- Las panorámicas nuevas miden 420,6 x 180 mm: al cambiar una, ajustar `y` (y `h`) en HERO de r1kit.py.
- 31 dic. 2026: hechas también en 2K las 35 fotos interiores que quedaban por debajo de 200 ppp impresas (U2-U12 y img/u3-diego). Con esto todas las fotos del libro pasan de 225 ppp a su tamaño de página; las nueve entre 226 y 237 (u12-escuchar, u12-entrevista, u7-paquete, u7-entrega, u7-cascos, u11-escalera, u3-ana, u3-rafael, u3-helena) se dejan como están.

- Klara (bep-v344): lee el texto impreso de cada página en `api/_klara-pages.json`. Si cambia el texto de alguna página, repetir `python3 src/book/rediseno/textos_klara.py`.

Traducción al tocar (prueba, p. 12): textos en src/glosas/p012.txt; medir.py mide las palabras de la página y montar.py crea glosas.js. Shadowing: src/shadow. Al subir versión: cambiar VERSION en sw.js y APPV en index.html (iguales).
