# Nubis y el secreto de los relámpagos
### El misterio del trueno que llegó tarde

Radionovela interactiva: 20 escenas y 4 extras opcionales. Página: https://pandameteo-gt.github.io/tira-comica-nubis/secreto-relampagos/

Historia y propuesta educativa: Joel Ixcamparij · Centro Nacional de Monitoreo – INSIVUMEH. **Pendiente de aprobación editorial, institucional y de prevención.** Es un cuento: no representa un evento real, ni es un aviso o pronóstico.

## Voces

Todavía no hay grabaciones: `voz.js` está en `false` y la página usa la voz del navegador. Para generar las voces de Azure de la colección:

1. En la PC que tiene `G:\GeoTIFF_IA\.env`, ejecutar `radionovela/GENERAR_VOCES.bat`. La clave se lee ahí y no se copia.
2. Las 99 frases quedan en `audio/l/`. Si no falla ninguna, `voz.js` pasa solo a `true`.
3. Subir `audio/l/` y `voz.js` al repositorio.

| Personaje | Voz | Origen |
|---|---|---|
| Narrador | es-MX-JorgeNeural | El viaje de Nubis |
| Nubis | es-GT-MartaNeural (+18 % tono) | El viaje de Nubis |
| Científica | es-MX-DaliaNeural | El viaje de Nubis |
| Científico mayor | es-GT-AndresNeural | El viaje de Nubis |
| Técnico | es-MX-CecilioNeural | El viaje de Nubis |
| Docente | es-MX-BeatrizNeural | **Provisional**: la voz usada en «Los ojos del cielo» no está anotada en el repositorio |

## Recursos

- **Estatura:** Nubis mide el 75 % de un adulto, con la misma escala por pose que «Los ojos del cielo» (`ESTANDAR_LECTOR_NUBIS.md`).
- **Lector:** «Estándar del lector de Nubis v1», igual que «Los ojos del cielo».
- **Reutilizados sin cambios:** interfaz, motor de globos, audio y 2.5D; `b_jardin`, `ir2`, `vis0–2`, `nubis_insignia`; ambientes, efectos y tema musical.
- **Reutilizados y recompuestos:** Nubis, científica, técnico y científico mayor, recortados de los cuadros aprobados de «Los ojos del cielo» (`s01_fg`–`s20_fg`). La docente viene de `escuela.webp`, sin el teléfono.
- **Adaptados del arte aprobado:** `b_escuela` (sin la docente) y las aulas `b_aula*` (pared, pizarra, monitor, librera y ventanas de los dos cómics, con banderines nuevos).
- **Nuevos:** niños de espaldas y todos los esquemas científicos, dibujados en SVG editable dentro de `index.html`.

## Pendientes

- [ ] Voces de Azure y confirmación de la voz de la docente.
- [ ] Revisión meteorológica y de prevención, sobre todo escenas 16–18 y extra 4 (refugio, vehículo, 30 minutos).
- [ ] Verificar recomendaciones vigentes de INSIVUMEH y CONRED sobre tormentas eléctricas. La página de CONRED consultada solo trata desconectar equipos y no manipular enchufes.
- [ ] Traducciones a k'iche', kaqchikel, q'eqchi' y mam: el selector avisa que están en preparación y muestra el español.
- [ ] Opcional: fotografías reales acreditadas de nubes para el extra 1; hoy son ilustraciones.
- [ ] Opcional: ilustraciones de estudiantes de frente. Prompt: «Cuatro estudiantes ficticios de primaria guatemalteca, uniforme de camisa blanca y pantalón o falda azul, cuerpo entero, bien separados, contorno marrón, 2D de cuento infantil, mismo estilo que la hoja adjunta, fondo plano #FF00FF, sin texto ni logotipos».

## Fuentes

NOAA/NWS: [ciencia](https://www.weather.gov/safety/lightning-science-overview), [electrificación](https://www.weather.gov/safety/lightning-science-electrification), [prevención](https://www.weather.gov/safety/lightning-tips) · [NOAA/NESDIS: GLM](https://www.nesdis.noaa.gov/our-satellites/currently-flying/goes-east-west/geostationary-lightning-mapper-glm) · [CONRED](https://conred.gob.gt/recomendaciones-por-lluvia/)
