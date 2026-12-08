# Portapapeles

Omarchy te da un solo juego de atajos de portapapeles que funcionan (casi) en todos lados, terminal incluida, más un historial del portapapeles que guarda tanto texto como imágenes.

| Atajo | Función |
| ------- | ----------- |
| `Super + A` | Seleccionar todo |
| `Super + C` | Copiar |
| `Super + X` | Cortar |
| `Super + V` | Pegar |
| `Super + Ctrl + V` | Historial del portapapeles |

En Linux, normalmente necesitás `Ctrl + Shift + C/V` para copiar y pegar en la terminal y `Ctrl + C/V` para hacerlo en cualquier otro lado. ¡Eso cuesta muchísimo si no naciste y te criaste en Linux! Y lo mismo pasa con el cambio de Super a Ctrl, si venís de Mac. Los atajos unificados resuelven los dos problemas.

Usá `Super + A` y después `Super + C` para copiar todo lo que haya en un campo de texto o en otra app que acepte `Ctrl + A`. En una terminal, `Ctrl + A` te lleva al principio de la línea de comandos en vez de seleccionar el texto.

_Tené en cuenta que la mayoría de los [agentes de programación](32-ai.md) usan `Ctrl + V` para pegar imágenes, pero `Super + V` para pegar texto._

### Historial del portapapeles

`Super + Ctrl + V` abre el historial del portapapeles, que viene con la shell de Omarchy y funciona tanto para texto como para imágenes.

| Tecla | Función |
| --- | --- |
| `Return` | Pegar la entrada directo en la app donde estabas |
| `Shift + Return` | Solo copiarla al portapapeles |
| `Alt + Return` | Abrirla |
| `Delete` | Sacarla del historial |
| `Shift + Delete` | Borrar todo el historial |

![El historial del portapapeles con las copias recientes y una vista previa de la elegida](images/clipboard-history.webp)

También podés buscar en el historial con solo empezar a escribir:

![El historial del portapapeles reducido a una sola entrada al escribir "reminder"](images/clipboard-history-search.webp)
