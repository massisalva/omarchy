# Fondos

Cada tema trae su propio conjunto de fondos, y podés sumar los tuyos en `~/.config/omarchy/backgrounds/[theme]`. Si querés agregar un fondo extra, por ejemplo, al tema nord, solo tenés que poner el archivo en `~/.config/omarchy/backgrounds/nord`.

La forma más fácil es entrar a _Instalar > Estilo > Fondo_ en el menú de Omarchy. Eso abre la carpeta donde se guardan los fondos de ese tema. Apretá `Super + Shift + F` para abrir otro administrador de archivos, buscá tu fondo y copialo. A partir de ahí va a estar entre los fondos que podés ir cambiando con `Super + Ctrl + W`.

Un tema sin fondos propios recibe uno dibujado con sus colores: el logo de Omarchy en el color de acento del tema sobre su color de fondo. Agregá los tuyos para reemplazarlo.

Los fondos pueden ser videos además de imágenes fijas. Tirá un archivo `mp4`, `m4v`, `mov`, `webm`, `mkv` o `avi` en la misma carpeta y aparece junto a las imágenes. Los videos los reproduce el motor de fondos de pantalla OWE. Decodifica el video una sola vez para todos los monitores, reproduce su sonido por la salida de audio predeterminada y pausa la reproducción cada vez que nada lo puede ver. Igual, un fondo de video gasta mucha más energía que uno fijo.

Los temas pueden traer una intro corta para un fondo fijo. Para `backgrounds/road.webp`, el video que le corresponde vive en `backgrounds/intros/road.mp4`. Se reproduce solo al arrancar, al pasar a un tema que tenga ese fondo elegido y al elegir ese fondo, y después vuelve a la imagen fija. Los videos de intro no aparecen en el selector de fondos y nunca se repiten en loop.

Elegir _Apariencia > Sin animaciones_ también apaga las intros de los fondos. Omarchy lo hace por defecto en una máquina virtual. El comando `omarchy theme bg intro toggle` prende y apaga las intros por separado. Actualizar un tema no reproduce ninguna intro.

Una imagen fija también puede tener un loop, una versión tranquila de la misma imagen que se sigue moviendo, en `backgrounds/loops/road.mp4`. Se reproduce en lugar de la imagen fija, después de su intro si tiene, y se detiene cuando se apagan las animaciones. En batería se muestra la imagen fija, y el loop vuelve cuando enchufás. Los loops no aparecen en el selector de fondos.

Hay una colección enorme de fondos geniales y bien elegidos en [dharmx/walls](https://github.com/dharmx/walls).

La pantalla de bloqueo muestra un cuadro fijo de un fondo de video, igual que muestra un cuadro fijo de un GIF animado.
