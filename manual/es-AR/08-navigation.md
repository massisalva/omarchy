# Ventanas y espacios de trabajo

Omarchy es un escritorio en mosaico: las ventanas se acomodan para llenar la pantalla en vez de encimarse, y te movés entre ellas, y entre espacios de trabajo (escritorios virtuales), con el teclado. En Omarchy todo se hace con el teclado. _¡TODO!_

Cuando el sistema arranca por primera vez, tenés un espacio de trabajo vacío con la barra superior y el dock, y podés hacer clic en una app del dock o en el logo de Omarchy de la barra. Pero lo rápido es apretar `Super + Space` para abrir el menú de Omarchy, y desde ahí hacés prácticamente todo.

![Un espacio de trabajo vacío con la barra superior arriba y el dock de apps fijadas abajo](images/navigation-dock.webp)

Igual, el menú de Omarchy ni siquiera está pensado para ser la forma principal de manejar el sistema la mayor parte del tiempo. ¡Se puede ir más rápido! Todas las aplicaciones más importantes tienen su propio atajo de teclado. Abrís la terminal con `Super + Return` y un navegador con `Super + Shift + Return`. Probá abrir una después de la otra y vas a ver la magia del mosaico de Hyprland en acción:

![Un navegador y una terminal en mosaico, uno al lado del otro](images/navigation-browser-terminal.webp)

Después podés apretar `Super + J` para apilarlas una arriba de la otra en vez de tenerlas lado a lado:

![El navegador apilado arriba de la terminal](images/navigation-stacked.webp)

Apretá `Super + J` de nuevo para volver a ponerlas lado a lado. Después probá `Super + Shift + Arrow Right` parado en el navegador para intercambiar las ventanas.

Ahora probá `Super + Shift + T` para abrir el monitor de actividad. Va a aparecer como ventana flotante, con una barra de título para arrastrarla y botones para minimizarla, maximizarla, meterla en el mosaico y cerrarla. Toda ventana flotante tiene una, esté donde esté. Podés meterla en el mosaico con su botón o con `Super + T` (y apretarlo otra vez para que vuelva a flotar, porque una ventana en mosaico no tiene barra de título). Ahora apretá `Super + Shift + F` para abrir el administrador de archivos. Te queda un lindo esquema de cuatro ventanas:

![Cuatro ventanas en mosaico: navegador, terminal, monitor de actividad y administrador de archivos](images/navigation-fourway-tiling.webp)

### Moverse

Estos son los atajos que vas a usar todo el día. La lista completa está en [atajos de teclado](10-hotkeys.md), y `Super + K` la muestra en pantalla.

| Atajo | Función |
| --- | --- |
| `Super + Arrow` | Pasar el foco a la ventana que está en esa dirección. El cursor va al centro de la ventana, y en el borde de una pantalla el foco sigue de largo al monitor de ese lado |
| `Super + Shift + Arrow` | Intercambiar la ventana con la que está en esa dirección |
| `Super + 2` | Ir al segundo espacio de trabajo |
| `Super + Shift + 2` | Mandar la ventana con foco al segundo espacio de trabajo (`Super + Shift + 1` la trae de vuelta) |
| `Super + Shift + Alt + 2` | Mandar la ventana con foco al segundo espacio de trabajo sin ir vos ahí |
| `Super + W` o `Super + Q` | Cerrar la ventana |
| `Ctrl + Alt + Delete` | Cerrar todas las ventanas |
| `Super + F` | Pantalla completa |
| `Super + Alt + F` | Todo el ancho, sin tapar la barra superior |
| `Super + Ctrl + F` | Pantalla completa dentro de la ventana (¡ideal para YouTube!) |

Si mantenés apretado `Super` y hacés clic en una ventana con el mouse, podés cambiarla de lugar. Si mantenés `Super` y usás el botón derecho del mouse, podés cambiarle el tamaño libremente.

### Más de un monitor

Con más de un monitor, cada monitor tiene sus propios espacios de trabajo del 1 al 10, y la barra superior de cada monitor muestra sus propios espacios de trabajo y cuál está mostrando.

- `Super + 2` va al segundo espacio de trabajo del monitor donde estás.
- `Super + Tab` recorre los espacios de trabajo del monitor donde estás.
- `Super + Shift + Ctrl + Arrows` manda la ventana donde estás al monitor que está en esa dirección, al espacio de trabajo que ese monitor está mostrando.
- `Super + Shift + Alt + Arrows` lleva el espacio de trabajo donde estás al monitor en esa dirección, donde conserva su número si está libre.

Un monitor no pierde sus espacios de trabajo cuando lo desenchufás: se suman a los de otra pantalla, numerados después de los que ya tiene, y vuelven a sus números de antes cuando el monitor regresa.

### Distribución dwindle vs. desplazamiento

La distribución predeterminada de Omarchy se llama dwindle. Mantiene siempre visibles todas las ventanas que abrís en un mismo espacio de trabajo, aunque tenga que achicarlas.

![La distribución dwindle con tres ventanas compartiendo un espacio de trabajo](images/navigation-dwindle-layout.webp)

Pero también podés pasar un espacio de trabajo a la distribución con desplazamiento, donde las ventanas se alinean una al lado de la otra, más allá del borde visible de la pantalla. O podés hacerlo flotante, donde las ventanas se superponen libremente y las ubicás vos.

![La distribución con desplazamiento, con dos ventanas de alto completo y un aviso de que la distribución del espacio de trabajo es desplazamiento](images/navigation-scrolling-layout.webp)

Si apretás `Super + L`, un espacio de trabajo pasa a flotante; otra vez, a desplazamiento, y una tercera vez lo devuelve a dwindle. `Super + Alt + L` las recorre en el sentido contrario.

La barra superior marca el espacio de trabajo donde estás con su distribución: un cuadrado para dwindle, un triángulo para flotante y un círculo para desplazamiento. Hacer clic en esa marca también cambia la distribución, y lo mismo la tecla de pantalla en las notebooks que la tienen.

La elección es por espacio de trabajo, y se mantiene. Así podés tener el espacio de trabajo 1 en dwindle para navegar y el 2 con desplazamiento para programar, y van a volver así después de reiniciar.

Una ventana que flota de todos modos (una que sacaste con `Super + T`, o una app que siempre se abre flotante) sigue flotando cuando el espacio de trabajo vuelve al mosaico.

### La distribución predeterminada

Los espacios de trabajo nuevos, y cualquiera al que no le hayas dado una distribución propia con `Super + L`, usan la distribución predeterminada. Elegila en _Apariencia > Distribución_: Mosaico, Flotante o Desplazamiento. `omarchy hyprland workspace layout default scrolling` la configura desde una terminal.

Si cambiás la predeterminada, todos los espacios de trabajo sin ventanas pasan a ella, mientras que los que tienen ventanas conservan la que tienen. Una ventana minimizada en el dock sigue contando como ventana del espacio de trabajo de donde salió.

### Espacios de trabajo flotantes

Un espacio de trabajo flotante funciona como un escritorio tradicional: las ventanas se superponen, y las movés y les cambiás el tamaño vos. Cada ventana tiene una barra de título con los colores de tu tema y botones para minimizar, maximizar, meter en el mosaico y cerrar.

![Un espacio de trabajo flotante con ventanas superpuestas, cada una con barra de título y botones para minimizar, maximizar, meter en el mosaico y cerrar](images/navigation-floating-workspace.webp)

- Hacé clic en una ventana para traerla al frente.
- Cambiale el tamaño desde cualquier borde o esquina.
- Hacé doble clic en una barra de título para maximizar la ventana sin tapar la barra superior, y otra vez para que vuelva a su tamaño anterior.
- `Super + M` también minimiza la ventana con foco. Una ventana minimizada espera en el dock; hacé clic en su app para traerla de vuelta.

Chrome y los demás navegadores basados en Chromium tienen la misma barra de título, porque Omarchy los configura para usar la barra de título del sistema. Un navegador al que le volviste a poner su propio marco no usa esa barra sino su propia cabecera; `Super + Alt + F` lo maximiza y `Super + M` lo minimiza.

### El dock

Todos los espacios de trabajo tienen un dock, con tus apps fijadas, todo lo que está abierto y un botón de aplicaciones que abre una grilla con todas las apps. `Super + Alt + Space` y _Aplicaciones_ en el menú de Omarchy también abren esa grilla. El dock se queda a la vista mientras el espacio de trabajo está vacío, y cuando tiene una ventana se esconde hasta que el puntero llega a su borde. Una ventana en pantalla completa lo esconde del todo.

![El dock a la vista sobre dos ventanas en mosaico, el administrador de archivos y Neovim](images/navigation-dock-windows.webp)

![La grilla de aplicaciones con un campo de búsqueda y un ícono por cada app instalada](images/navigation-apps-grid.webp)

| Hacé esto | Para |
| --- | --- |
| Clic en una app | Abrirla, o traer su ventana al frente. Otro clic va pasando por sus ventanas |
| Clic del medio en una app | Abrir una ventana nueva |
| Clic derecho en una app | Dejarla fija en el dock, sacarla o cerrarla |
| Arrastrar un ícono por el dock | Moverlo. Si arrastrás una app abierta entre las demás, queda ahí |
| Arrastrar el botón de aplicaciones hacia otro borde de la pantalla | Mover el dock ahí |
| Clic derecho en el botón de aplicaciones | Elegir _Posición_, _Distribución_, _Visibilidad_ y _Fondo_ |
| Clic derecho en una app de la grilla, o apretar `Delete` | Desinstalarla |

Algunas apps responden distinto al clic. Archivos solo trae de vuelta una ventana del espacio de trabajo donde estás y, si no, abre una nueva. Terminal y Agente siempre abren otra ventana, aunque primero vuelve una ventana minimizada. Las apps que dejás fijas en el dock se ven atenuadas mientras no están abiertas.

El menú del botón de aplicaciones, _Apariencia_ en el menú de Omarchy y los comandos en una terminal cambian los mismos ajustes:

| Ajuste | Qué hace | En el menú de Omarchy | Desde una terminal |
| --- | --- | --- | --- |
| _Posición_ | Elige el borde de la pantalla donde va el dock | _Apariencia > Dock > Posición del dock_ | `omarchy dock position left` |
| _Distribución_ | Elige [la distribución predeterminada](#the-default-layout) | _Apariencia > Distribución_ | `omarchy hyprland workspace layout default scrolling` |
| _Visibilidad_ | Deja el dock siempre visible, hace que se oculte con la primera app o lo deja siempre oculto | _Apariencia > Dock > Visibilidad_ | `omarchy dock visibility always` |
| _Fondo_ | Deja los íconos siempre _Esmerilado_ o _Transparente_ | _Apariencia > Dock > Fondo del dock_ | `omarchy dock background glassy` |

Salvo que elijas un fondo, en un espacio de trabajo vacío los íconos quedan sueltos, y cuando el espacio tiene una ventana se apoyan en un estante esmerilado que desenfoca lo que hay detrás.

Para desactivar el dock, usá _Apariencia > Dock > Visibilidad > Desactivar dock_ u `omarchy dock visibility off`.

### Agrupar ventanas

Un grupo son varias ventanas que comparten un mismo lugar del mosaico, como pestañas. Las ventanas se agrupan con `Super + G`. Una vez que estás en un grupo, cada ventana que abras mientras esté activo va a pertenecer al grupo. Te movés entre las ventanas agrupadas con `Super + Ctrl + Arrow Left/Right`, o con `Super + Alt + 1/2/3/4` para ir directo a una ventana del grupo según su orden.

Podés sacar una ventana del grupo con `Super + Alt + G` o desarmar todo el grupo apretando `Super + G` de nuevo. Por último, podés meter en el grupo ventanas que están afuera con `Super + Alt + Arrows`.

### Despegar ventanas

Podés despegar una ventana de su espacio de trabajo con `Super + O`. Eso la deja fija como ventana flotante que te sigue a cualquier espacio de trabajo al que vayas. Ideal para reproductores de video y cosas así.

![El monitor de actividad despegado y flotando sobre dos ventanas en mosaico](images/navigation-popped-window.webp)

### Espacio de trabajo scratchpad

Hay un espacio de trabajo especial, el scratchpad, de tamaño completo, que se superpone a cualquier espacio de trabajo donde estés. Accedés a lo que tiene con `Super + S`, y mandás ventanas ahí con `Super + Alt + S`.

Funciona bien para controles o una terminal que querés usar rápido sin salir del espacio de trabajo actual.

### Consola Quake

Por último, hay una consola Quake de media altura que se despliega encima de cualquier espacio de trabajo donde estés. La mostrás y la escondés con `Super + la tecla de arriba de Tab` (el acento grave en los teclados de EE. UU.), y mandás una ventana ahí con `Super + Shift + la tecla de arriba de Tab`.

La primera vez que se abre, arranca tu [agente](32-ai.md) predeterminado, o te pide que elijas uno si todavía no elegiste. Mientras la consola tiene una sola ventana, se despliega como un panel centrado en vez de ocupar toda la pantalla. Poné una segunda app y vuelve a todo el ancho, así las dos tienen lugar para estar lado a lado.

Para sacar una ventana del scratchpad o de la consola, mandala directo a otro espacio de trabajo con algo como `Super + Shift + 1`.

### ¡Cuesta acostumbrarse!

Lleva un tiempito acostumbrarse a moverse así por el escritorio, pero una vez que le agarrás la mano, ¡te va a costar volver a un escritorio tradicional manejado con el mouse!
