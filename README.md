# El viaje de Nubis

Tira cómica interactiva del INSIVUMEH: Nubis, una nube con mil preguntas, baja del cielo al Observatorio Nacional para aprender la diferencia entre **tiempo** y **clima**.

## Cómo verla

Abrí `index.html` en el navegador. Funciona en compu y en teléfono.

- **🔊 Narrar** reproduce la escena como radionovela, frase por frase con voces de Azure: se resalta la narración o el globo que está sonando. Tocá un globo para oír solo esa frase.
- **⚙️ Opciones**: lectura automática, ficha de Nubis y las páginas originales de Canva.
- Para cambiar de escena: tocá el borde izquierdo o derecho de la imagen, deslizá el dedo o usá los botones.
- Efecto 2.5D: al mover el mouse, arrastrar o inclinar el teléfono, cada capa se mueve a distinta profundidad.
- Escenas 1–4: viento interactivo. Tocá la imagen para soplar, inclinala para cambiar la dirección.

## Contenido

| Ruta | Qué es |
|---|---|
| `index.html` | El libro completo (HTML, CSS y JS en un solo archivo) |
| `img/*_bg.jpg` | Fondo de cada cuadro, sin personajes |
| `img/*_fg.webp` | Personajes recortados (capa delantera) |
| `img/*_d.jpg` | Mapa de profundidad del fondo |
| `img/orig*.jpg` | Páginas originales de la tira en Canva |
| `img/foto*.jpg`, `img/sello.png` | Fotos reales del Observatorio y sello institucional |
| `audio/l/NN_k.mp3` | Una frase por archivo (página NN; k=1 narración, 2+ diálogos, 0 y 9 locutor) |
| `audio/amb/` | Marimba de entrada y cambio de escena, y ambientes en bucle |
| `radionovela/` | Guion por voz (`lineas.json`), script de Azure Speech y mezcla |

Los cuadros `n*` son del guion de 20 escenas; `c10`, `c12` y `c20` se reutilizan de la versión anterior.

## Canon de Nubis

- Nube blanca, sin cuerpo ni gafas en el cielo (escenas 1–3).
- Le salen brazos y piernas al ver el INSIVUMEH (escena 4).
- Recibe sus gafas del equipo en la escena 12.
- Uniforme oficial (suéter, bufanda y pluviómetro) desde la escena 19.
- Trato neutro: es una nube, no tiene género.

La edad del Observatorio (fundado el 15 de septiembre de 1925) se calcula sola con la fecha de Guatemala.

## Radionovela

Voces de Azure Speech: narrador y locutor (es-MX-JorgeNeural), Nubis (es-GT-MartaNeural con tono alto y dulce), científico (es-GT-AndresNeural), científica (es-MX-DaliaNeural) y técnico (es-MX-CecilioNeural).

Para regenerar las voces en la PC con la clave de Azure: ejecutar `radionovela/GENERAR_VOCES.bat` (lee la clave de `G:\GeoTIFF_IA\.env`, no la guarda en el repositorio). Luego `mezcla.py` arma las pistas con la marimba y los ambientes.
