# Nubis y el misterio de la gota perdida
### El increíble viaje del agua por la cuenca de Atitlán

Radionovela interactiva: 20 escenas y 4 extras opcionales. Cuarta historia de la colección.

Página: https://pandameteo-gt.github.io/tira-comica-nubis/gota-perdida/

Historia y propuesta educativa: Joel Ixcamparij · Centro Nacional de Monitoreo – INSIVUMEH. **Pendiente de aprobación editorial e institucional.** Es un cuento: Gotita, la escuela, el cafetal, las fechas y las medidas son inventados. No es una observación real, un aviso ni un pronóstico.

## Cómo verla
En esta carpeta: `python -m http.server`, y abrir `http://localhost:8000`. También funciona abriendo `index.html`, sin el efecto de profundidad del fondo.

## Voces
Todavía no hay grabaciones: `voz.js` está en `false` y la página usa la voz del navegador.
1. En la PC que tiene `G:\GeoTIFF_IA\.env`, ejecutar `radionovela/GENERAR_VOCES.bat`.
2. Las 108 frases quedan en `audio/l/`. Si no falla ninguna, `voz.js` pasa solo a `true`.
3. Subir `audio/l/` y `voz.js`.

| Personaje | Voz de Azure | Estado |
|---|---|---|
| Nubis | es-GT-MartaNeural, tono +18 %, ritmo +2 % | aprobada |
| Narrador | es-MX-JorgeNeural | aprobada |
| Científica | es-MX-DaliaNeural | aprobada |
| Científico mayor | es-GT-AndresNeural | aprobada |
| Técnico | es-MX-CecilioNeural | aprobada |
| Gotita | es-MX-MarinaNeural, tono +8 % (respaldo: NuriaNeural) | **propuesta, falta aprobar** |

Para escuchar primero a Gotita, dejar en `lineas.json` solo una de sus líneas y ejecutar el .bat. `script-voices.csv` trae el guion por escena; la duración queda vacía hasta tener audio real.

## Arte
- **Nubis:** 20 poses, una distinta por escena, generadas con ChatGPT a partir de la imagen oficial. Los logos del suéter y de la bufanda (rótulo e íconos, sello del INSIVUMEH y CIV) no los dibujó la IA: son los originales, colocados encima. Pluviómetro sin burbujas. Mide el 75 % de un adulto. Va en su propia capa (`sNN_nb.webp`).
- **Gotita:** diminuta. Solo se ve en grande dentro de la lupa. Seis poses generadas con ChatGPT (`got_1` a `got_6`).
- **Fondos generados con ChatGPT** sobre composiciones propias: `b_bahia`, `b_corredor`, `b_mesa`, `b_ladera`, `b_cafetal`, `b_cafetal2`; `vista` sale de `b_bahia`.
- **Sin cambios:** `b_alba`, música y ambientes de la colección.
- **Reutilizado y recompuesto:** científica, técnico, científico y estudiantes, recortados de «Los ojos del cielo» y «El secreto de los relámpagos» sin cambiar su escala.
- **Adaptado:** `b_patio` (escuela del cómic 3, con cerros verdes y piso de cemento) y `b_aula` (ventana con vista al lago).
- **Dibujo vectorial propio:** la libreta, los mapas y todos los esquemas.
- **Sonidos nuevos, sintetizados:** `toc` (saludo de Gotita), `lapiz`, `gotas`, `lago`.

## Geografía
- Orilla: GSHHG, simplificada. Ríos San Francisco y Quiscab: línea entre puntos de monitoreo de AMSCLAE, no el cauce exacto.
- Panorámica: vista al sur desde Panajachel. El orden (Atitlán detrás de Tolimán, San Pedro a la derecha) sale del rumbo a cada cima; las alturas están exageradas.
- La divisoria del extra 1 es ilustrativa. No se tuvo acceso a la cartografía de microcuencas.

## Pendientes
- [ ] Aprobar la voz y el diseño de Gotita.
- [ ] Generar las voces de Azure.
- [ ] Cotejar divisoria, cauces y panorámica con cartografía de AMSCLAE o fotos propias.
- [ ] Revisión científica final de Joel.
- [ ] Traducciones a k'iche', kaqchikel, q'eqchi' y mam: el selector avisa que están en preparación y muestra el español.
- [ ] Enlazar esta historia desde los otros cómics cuando se publique.

## Fuentes
NASA, USGS y AMSCLAE. Enlaces en ⚙️ Opciones › Créditos y fuentes.
