# Estándar del lector · Las aventuras de aprendizaje de Nubis

Vale para todas las aventuras nuevas, incluida «Nubis y el secreto de los relámpagos». Referencia viva: `ojos-del-cielo/`.

## Distribución
| Zona | Escritorio y teléfono acostado | Vertical |
|---|---|---|
| Arriba | Idioma, modo, Radionovela, Narrar, Cuaderno, pantalla completa y Opciones | Igual, en íconos |
| Centro | CSS Grid 3fr / 1fr: historieta 75 %, actividades 25 % (68/32 en teléfono acostado) | Historieta arriba, actividades en hoja inferior plegable |
| Abajo | Progreso, globos, Atrás, selector de escena y Siguiente | Igual, en dos filas |

## Reglas
1. La página nunca se desplaza. Solo se desplaza por dentro el panel de actividades, si hace falta.
2. Historieta, panel y navegación se ven al mismo tiempo. Los avisos salen arriba, nunca sobre la navegación.
3. La historieta conserva 16:9, centrada, y usa toda la altura disponible.
4. Narración junto al título; globos en la barra inferior.
5. El panel se pliega con un botón y recuerda la elección. Modo «Leer» = panel plegado.
6. Cada escena carga su propia actividad (`R[id]`). Sin actividad, `main` pierde la clase `con-reto` y la historieta usa todo el ancho.
7. Cada actividad cambia la ilustración o la pantalla de la escena, no solo un texto.
8. Todo reto es opcional, funciona con teclado y no usa sonido ni color como única pista.
9. Se conservan voces (Azure: Nubis = es-GT-MartaNeural, tono +18 %, ritmo +2 %), narración, ilustraciones, animaciones, traducciones y sugerencias.
10. Con «reducir movimiento» activado, los fondos deben seguir viéndose.

## Historias sin actividades (como la 1)
Mismo lector sin panel: historieta centrada y barra inferior fija.

## Tamaños que se prueban
1366×650, 1920×950, 390×745, 844×390 y 820×1100. En cada uno: controles dentro de la ventana y recorrido completo solo con «Siguiente».

El CSS común está en el bloque «ESTÁNDAR DEL LECTOR DE NUBIS v1» de cada `index.html` y en `lector-nubis.css`.

## Estatura oficial de Nubis

Nubis tiene la estatura de un niño o niña: **75 % de la altura de los adultos del INSIVUMEH** cuando comparten escena (adulto de 350 px → Nubis de unos 262 px, en un lienzo de 1280 × 720). Se mide de los pies a la punta de la cabeza, sin contar lo que levante con las manos. Saltando o con las piernas dobladas se reduce un poco, para que la cabeza conserve el mismo tamaño.
