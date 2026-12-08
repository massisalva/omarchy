# Fondos

Cada tema trae su propio conjunto de fondos. Apretá `Super + Ctrl + W` para elegir entre los del tema actual. Un tema sin fondos propios recibe uno dibujado con sus colores: el logo de Omarchy en el color de acento del tema sobre su color de fondo.

## Agregar los tuyos

Los fondos extra se guardan por tema, así que uno que agregás aparece solo con el tema al que lo agregaste. Para agregar uno:

1. Entrá a _Instalar > Estilo > Fondo_ en el menú de Omarchy (`Super + Space`). Eso abre la carpeta donde se guardan los fondos del tema actual.
2. Apretá `Super + Shift + F` para abrir otro administrador de archivos, buscá tu fondo y copialo.
3. Apretá `Super + Ctrl + W`, y ya está entre las opciones.

Agregar los tuyos a un tema que no tenía ninguno reemplaza el fondo con el logo dibujado.

Hay una colección enorme de fondos geniales y bien elegidos en [dharmx/walls](https://github.com/dharmx/walls).

## Fondos de video

Los fondos pueden ser videos además de imágenes fijas. Tirá un archivo `mp4`, `m4v`, `mov`, `webm`, `mkv` o `avi` en la misma carpeta y aparece junto a las imágenes.

Los videos los reproduce el motor de fondos de pantalla OWE. Decodifica el video una sola vez para todos los monitores, reproduce su sonido por la salida de audio predeterminada y pausa la reproducción cada vez que nada lo puede ver. Igual, un fondo de video gasta mucha más energía que uno fijo.

La pantalla de bloqueo muestra un cuadro fijo de un fondo de video, igual que muestra un cuadro fijo de un GIF animado.

## Intros y loops

Un tema le puede dar a un fondo fijo dos tipos de video que lo acompañan. Ninguno de los dos aparece en el selector de fondos.

| | Intro | Loop |
| --- | --- | --- |
| Qué es | Un video corto que se reproduce una vez y después vuelve a la imagen fija | Una versión tranquila de la misma imagen que se sigue moviendo, en lugar de la imagen fija |
| Archivo para `backgrounds/road.webp` | `backgrounds/intros/road.mp4` | `backgrounds/loops/road.mp4` |
| Cuándo se reproduce | Al arrancar, al pasar a un tema que tenga ese fondo elegido y al elegir ese fondo. No al actualizar un tema. | Todo el tiempo, después de la intro si tiene. En batería se muestra la imagen fija, y el loop vuelve cuando enchufás. |

Elegir _Apariencia > Sin animaciones_ apaga tanto las intros como los loops, y Omarchy lo hace por defecto en una máquina virtual. Para apagar solo las intros, ejecutá `omarchy theme bg intro toggle`.
