# Nubis y el abrigo de Nochebuena

Cuento de 12 escenas para el día 24 del Calendario de Adviento. Guion: Joel Ixcamparij, revisión 4.

- **Estado:** publicado el 24 de diciembre de 2026 a pedido de Joel. Ya tiene narración completa (botón «Narrar»; al tocar una frase, suena sola). Enlazado desde el día 24 del Calendario de Adviento (botón en la ventana del sticker). No está en el índice de cómics y conserva `noindex`.
- **Arte:** fondos y personajes generados con ChatGPT a partir del arte de esta colección y de fotos de Joel (CNM y La Aurora). Son capturas de 1248 px; conviene reemplazarlas por los originales.
- **Meteoróloga de turno:** adaptada con ChatGPT del personaje que dio Joel. En la escena 2 solo está iluminado el segundo nivel del CNM. Los lentes color vino (`m1` a `m5`) se dibujaron encima, sin cambiar la figura.
- **Logos:** recortados de `ojos-del-cielo/img/nubis_insignia.webp` y `logo_ins.webp`. El rótulo del CNM se compuso con tipografía parecida a la de la fachada.
- **Mapa y pantalla de la cobija:** dibujo propio e ilustrativo. Costas de Natural Earth (dominio público). No son imagen satelital ni mapa oficial.
- **Cómic 3D por capas** (mismo sistema de «El viaje de Nubis»), en `img/`:
  - Fondo limpio `b_*_bg.jpg` con mapa de profundidad `b_*_d.jpg` (Depth Anything V2 small): cada píxel se desplaza según su distancia (WebGL).
  - Recortes `l_*.webp`: casa, árbol, caseta, edificio del CNM, pantalla de la sala, arbustos y avión. Salen de los mismos fondos; no se redibujó nada.
  - Personajes, uno por archivo; faroles, primer plano y globos en capas propias.
  - Se mueve con el ratón, el dedo o la inclinación del teléfono. La posición y la profundidad de cada capa están en `index.html`.
  - `fondos_locales.js` solo se usa al abrir `index.html` con doble clic.
- **Globos:** se acomodan solos junto a quien habla, sin tapar caras. Las escenas largas (5, 6, 7, 9 y 11) se leen por partes con «Siguiente».
- **Voces:** 41 frases en `audio/l/` (`EE_K.mp3`: escena y frase).
  - **Nubis (16 frases):** IA local (Chatterbox es-MX), como en el cómic 1, a partir de la voz dulce `nubis.wav`. Se hicieron 8 interpretaciones por frase y se eligió la más parecida al Nubis del cómic 1, con mejor entonación y fiel al guion. La semilla elegida está en `radionovela/lineas_nochebuena.json`. La versión con Azure directo (Marta +18 %) sonaba robotizada; su generador queda como respaldo.
  - **Los demás (20 frases):** IA local (Chatterbox es-MX), con `generar_nochebuena_local.py`. La niña usa `gotita2`. 
  - Todas se compararon con el guion por transcripción automática. Falta la escucha final de Joel.
- **Transiciones:** `audio/amb/` tiene `tema`, `cambio` y `final`, los mismos archivos de la radionovela del cómic 1, con los mismos tiempos.
- **`exportar/Nubis_Nochebuena.zip`:** es el paquete anterior a las voces.
- **Dedicatoria («Para quienes nos cuidan»):** diapositiva final, después de la escena 12. Texto de Joel.
  - Paisaje y Nubis volando generados con ChatGPT a lápiz y acuarela; los logos del suéter y la bufanda son los originales, colocados encima. Capas: `b_ded_bg` (cielo), `l_ded_montes`, `l_ded_pueblo`, `l_ded_techos` y `nv` (Nubis).
  - Fuegos artificiales en vivo detrás de los volcanes: unos 75 segundos con gran final y luego uno de vez en cuando. Al tocar el cielo se lanza uno.
  - Sonidos: grabaciones reales de dominio público (CC0) de Freesound, tomadas del conjunto ESC-50 y con un eco ligero: `estallido_1` a `4` y `chisporroteo`, de soundmary (117615 y 117616); `estallido_5`, de daveincamas (160563). En `audio/amb/`.
  - Voz: Nubis con la IA local (13_1 a 13_5).
