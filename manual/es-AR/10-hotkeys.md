# Atajos de teclado

Esta es la referencia de todos los atajos que configura Omarchy. No hace falta aprenderla de memoria: `Super + K` muestra en pantalla todos los atajos principales (`Super + Alt + K` los de Tmux y `Super + Ctrl + K` los de Herdr). Si recién empezás, leé primero [ventanas y espacios de trabajo](08-navigation.md).

Super es la tecla Windows en un teclado de PC y Command en uno de Mac.

## Cómo están organizados los atajos

Cada atajo está en un plano, que lo definen sus modificadores, y cada plano tiene una sola función. Eso es lo que evita que los atajos se mezclen, y hace que casi siempre puedas adivinar dónde está cada cosa.

| Plano | Qué hay ahí | Ejemplos |
| --- | --- | --- |
| `Super + tecla` | El sistema: ventanas, espacios de trabajo, distribuciones y los menús principales | `Super + Space` menú de Omarchy, `Super + W` cerrar ventana, `Super + F` pantalla completa |
| `Super + Shift + tecla` | Apps | `Super + Shift + B` navegador, `Super + Shift + E` correo, `Super + Shift + N` editor |
| `Super + Ctrl + tecla` | Paneles y menús del sistema | `Super + Ctrl + A` audio, `Super + Ctrl + N` red, `Super + Ctrl + C` menú de captura |
| `Super + Ctrl + Alt + tecla` | Acciones rápidas y avisos | `Super + Ctrl + Alt + T` mostrar la hora, `Super + Ctrl + Alt + B` batería, `Super + Ctrl + Alt + C` captura de pantalla |

Sumarle `Alt` a un atajo te da una variante de lo mismo, nunca algo que no tenga nada que ver:

- `Super + Shift + B` abre el navegador; `Super + Shift + Alt + B` abre una ventana privada
- `Super + Shift + E` abre el correo; `Super + Shift + Alt + E` arranca uno nuevo
- `Super + F` pasa a pantalla completa; `Super + Alt + F` pasa a ancho completo
- `Super + Ctrl + C` abre el menú de captura; `Super + Ctrl + Alt + C` se saltea el menú y saca una captura de pantalla

Para agregar un atajo:

1. Elegí el plano según lo que hace, y después elegí la tecla.
2. No muevas un atajo que ya existe para hacer lugar. Buscá una tecla libre en el plano que corresponde.
3. Usá `Alt` solo para una variante del atajo que no lo tiene.

Algunos atajos rompen estas reglas porque son cómodos. `Shift` con una flecha o con `Tab` mueve o invierte en vez de abrir una app, y `Print`, las teclas multimedia, `Alt + Tab` y `Ctrl + Alt + Del` funcionan como en todos lados. Son excepciones, no ejemplos para copiar.

Si alguno de los predeterminados no te sirve (por ejemplo, si querés `Super + Shift + S` para capturas como en Windows), cambialo en _Configurar > Teclado > Atajos de teclado_ en el menú de Omarchy.

## Navegación

Mirá [ventanas y espacios de trabajo](08-navigation.md) para un recorrido por estos atajos.

### Menús y ayuda

| Atajo | Función |
| --- | --- |
| `Super + Space` | Menú de Omarchy (apps y todo lo demás) |
| `Super + Alt + Space` | Grilla de apps |
| `Super + Escape` | Menú del sistema (suspender, reiniciar, etc.) |
| `Super + Ctrl + L` | Bloquear la computadora |
| `Super + K` | Mostrar todos los atajos |
| `Super + Alt + K` | Mostrar los atajos de tmux |
| `Super + Ctrl + K` | Mostrar los atajos de herdr |
| `Super + I` | Cambiar el idioma de entrada (con más de una distribución o método de entrada) |
| `Super + Shift + I` | Volver al idioma de entrada anterior |

### Ventanas y foco

| Atajo | Función |
| --- | --- |
| `Super + W` o `Super + Q` | Cerrar ventana |
| `Ctrl + Alt + Del` | Cerrar todas las ventanas |
| `Super + M` | Minimizar la ventana al dock |
| `Super + T` | Pasar la ventana de mosaico a flotante y viceversa |
| `Super + J` | Cambiar la orientación de la ventana (horizontal/vertical) |
| `Super + O` | Despegar la ventana: flotante y fija en todos los espacios |
| `Super + F` | Pantalla completa |
| `Super + Alt + F` | Todo el ancho |
| `Super + Ctrl + F` | Pantalla completa dentro de la ventana |
| `Super + Arrow` | Pasar el foco a la ventana en la dirección de la flecha, cruzando al monitor de ese lado en el borde de la pantalla |
| `Super + Shift + Arrow` | Intercambiar la ventana con otra en la dirección de la flecha, incluso una del monitor de ese lado |
| `Super + Left Mouse` | Arrastrar la ventana |
| `Super + Right Mouse` | Cambiar el tamaño de la ventana |
| `Alt + Tab` | Recorrer hacia adelante las ventanas del espacio de trabajo activo |
| `Alt + Shift + Tab` | Recorrer hacia atrás las ventanas del espacio de trabajo activo |

### Distribuciones

| Atajo | Función |
| --- | --- |
| `Super + L` | Alternar entre las distribuciones dwindle, flotante y desplazamiento |
| `Super + Alt + L` | Alternar las distribuciones en sentido inverso |

### Espacios de trabajo

| Atajo | Función |
| --- | --- |
| `Super + 1…9/0` | Ir a un espacio de trabajo del monitor con foco (0 es el 10) |
| `Super + Tab` | Ir al siguiente espacio de trabajo del monitor con foco |
| `Super + Shift + Tab` | Ir al espacio de trabajo anterior del monitor con foco |
| `Super + Ctrl + Tab` | Volver al último espacio de trabajo usado en el monitor con foco |
| `Super + Shift + 1…9/0` | Mandar la ventana a un espacio de trabajo del monitor con foco |
| `Super + Shift + Alt + 1…9/0` | Mandar la ventana a un espacio de trabajo del monitor con foco sin seguirla |
| `Super + Scroll Wheel` | Recorrer los espacios de trabajo del monitor con foco |
| `Super + S` | Mostrar/ocultar el scratchpad completo |
| `Super + Alt + S` | Mandar la ventana al scratchpad completo |
| `Super + la tecla de arriba de Tab` (acento grave en los teclados de EE. UU.) | Mostrar/ocultar la consola Quake |
| `Super + Shift + la tecla de arriba de Tab` (acento grave en los teclados de EE. UU.) | Mandar la ventana a la consola Quake |

En un touchpad, deslizar con tres y cuatro dedos cambia de espacio de trabajo, mueve ventanas y abre el menú y la consola Quake; los gestos están en [teclado, mouse y touchpad](35-keyboard-mouse-trackpad.md).

### Monitores y zoom

| Atajo | Función |
| --- | --- |
| `Super + Shift + Ctrl + Arrows` | Mandar la ventana al monitor en esa dirección |
| `Super + Shift + Alt + Arrows` | Mandar el espacio de trabajo al monitor en esa dirección |
| `Ctrl + Alt + Tab`| Pasar el foco al siguiente monitor |
| `Ctrl + Alt + Shift + Tab`| Pasar el foco al monitor anterior |
| `Super + /` | Avanzar por las opciones de escala del monitor |
| `Super + Alt + /` | Retroceder por las opciones de escala del monitor |
| `Super + Ctrl + Z` | Hacer zoom en la pantalla (repetir para acercar más) |
| `Super + Ctrl + Alt + Z` | Sacar todo el zoom de la pantalla |

### Cambiar el tamaño de las ventanas

| Atajo | Función |
| --- | --- |
| `Super + Minus` | Agrandar la ventana hacia la izquierda |
| `Super + Equal` | Achicar la ventana hacia la izquierda |
| `Super + Shift + Minus` | Achicar la ventana hacia arriba |
| `Super + Shift + Equal` | Agrandar la ventana hacia abajo |
| `Super + Alt + Minus/Equal` | El mismo cambio de tamaño, en pasos más chicos |
| `Super + Ctrl + Minus/Equal` | El mismo cambio de tamaño, en pasos más grandes |
| `Super + Alt + Home` | Guardar el ancho de la ventana |
| `Super + Home` | Recuperar el ancho guardado |

Para cambiar el tamaño se usan las dos teclas a la derecha del 0, tengan impreso lo que tengan: `-` y `=` en los teclados de EE. UU., `+` y `´` en los daneses y suecos, `+` y `\` en los noruegos, `ß` y `´` en los alemanes, `'` y `¡` en los españoles, y `-` y `^` en los japoneses (JIS). `Super + K` las muestra como las tiene impresas tu teclado. En JIS, `Super + ^` es `Super + Equal`, mientras que `Super + Shift + -` (que escribe `=`) es `Super + Shift + Minus`. La escala del monitor y el administrador de contraseñas usan `/`; en las distribuciones que escriben `/` solo con Shift, como casi todas las europeas, usan en cambio la tecla a la izquierda del Shift derecho (`-` en la danesa y la alemana).

### Grupos de ventanas

| Atajo | Función |
| --- | --- |
| `Super + G` | Agrupar/desagrupar ventanas |
| `Super + Alt + G` | Sacar la ventana del grupo |
| `Super + Alt + Tab` | Pasar a la siguiente ventana del grupo |
| `Super + Alt + Shift + Tab` | Pasar a la ventana anterior del grupo |
| `Super + Alt + Scroll Wheel` | Recorrer las ventanas del grupo |
| `Super + Alt + 1/2/3/4/5` | Ir a una ventana específica del grupo |
| `Super + Alt + Arrow` | Meter la ventana en el grupo en la dirección de la flecha, incluso uno del monitor de ese lado |
| `Super + Ctrl + Left/Right` | Moverse entre las ventanas de un grupo en mosaico |

## Controles del sistema

| Atajo                  | Función              |
| ----------------------- | --------------------- |
| `Super + Ctrl + A`           | Panel de audio    |
| `Super + Ctrl + B`           | Panel de Bluetooth    |
| `Super + Ctrl + N`           | Panel de Wi-Fi/red    |
| `Super + Ctrl + D`           | Panel de pantalla    |
| `Super + Ctrl + P`           | Panel de energía    |
| `Super + Ctrl + X`           | Panel de agentes    |
| `Super + Ctrl + Alt + D`           | Panel de calendario    |
| `Super + Ctrl + Alt + E`           | Panel de reloj mundial    |
| `Super + Ctrl + 1-9`           | Abrir/cerrar un panel de la barra según su posición    |
| `Super + Ctrl + S` | Menú para compartir (con LocalSend) |
| `Super + Ctrl + C` | Menú de captura (captura de pantalla, grabación, selector de color) |
| `Super + Ctrl + O` | Menú de alternar |
| `Super + Ctrl + H` | Menú de hardware |
| `Super + Ctrl + E` | Selector de emojis |
| `Super + Ctrl + .` | Convertir archivos multimedia |
| `Super + Shift + Ctrl + A` | Abrir tu agente predeterminado |
| Tecla `Power` | Menú del sistema |
| `Super + Shift +` tecla `Copilot` | Menú de Omarchy |

## Ajustes

| Atajo                  | Función              |
| ----------------------- | --------------------- |
| `Shift + Brightness Up` | Brillo de pantalla al máximo |
| `Shift + Brightness Down` | Brillo de pantalla al mínimo |
| `Alt + Brightness Up/Down` | Cambiar el brillo de a 1% |
| `Alt + Volume Up/Down` | Cambiar el volumen de a 1% |
| `Keyboard Brightness Up/Down` | Subir/bajar la luz del teclado |
| `Keyboard Backlight` | Recorrer los niveles de luz del teclado |
| `Ctrl + Brightness Up/Down` | Subir/bajar la luz del teclado, en teclados sin teclas propias para eso |
| `Mic Mute` | Silenciar el micrófono |
| `Shift + Mute` | Cambiar la salida de audio |
| `Touchpad Toggle` | Prender o apagar el touchpad |
| Tecla `Display` | Cambiar la distribución del espacio de trabajo |
| `Alt + Play` | Tema siguiente |
| `Alt + Shift + Play` | Tema anterior |

## Abrir aplicaciones

| Atajo                  | Función              |
| ----------------------- | --------------------- |
| `Super + Return`           | Terminal    |
| `Super + Alt + Return` | Terminal con Tmux |
| `Super + Ctrl + Return` | Herdr (administrador de agentes) |
| `Super + Shift + Return` o `Super + Shift + B`  | Navegador    |
| `Super + Shift + Alt + B`           | Navegador (privado/incógnito)    |
| `Super + Shift + F`           | Administrador de archivos    |
| `Super + Shift + Alt + F`           | Administrador de archivos en la carpeta actual de la terminal    |
| `Super + Shift + M`           | Música (Spotify)    |
| `Super + Shift + Alt + M`           | Música (cliamp)    |
| `Super + Shift + /`           | Administrador de contraseñas (1password)    |
| `Super + Shift + Q` o tecla `Calculator`  | Calculadora (Omacalc)    |
| `Super + Shift + D`           | Docker (lazydocker, si está instalado)    |
| `Super + Shift + T`           | Actividad (btop)    |
| `Super + Shift + N`           | Editor (Plain, o el que elegiste como predeterminado)  |
| `Super + Shift + C`           | Calendario ([HEY](https://hey.com/))  |
| `Super + Shift + E`           | Correo ([HEY](https://hey.com/))  |
| `Super + Shift + Alt + E`           | Correo nuevo ([HEY](https://hey.com/))  |
| `Super + Shift + A`           | IA (ChatGPT)  |
| `Super + Shift + Alt + A`           | IA (Grok)  |
| `Super + Shift + G`           | Mensajería (Signal)  |
| `Super + Shift + P`           | Google Fotos  |
| `Super + Shift + S`           | Google Maps  |
| `Super + Shift + Alt + G`           | Mensajería (WhatsApp)  |
| `Super + Shift + Ctrl + G`           | Mensajería (Google)  |
| `Super + Shift + O`           | Obsidian  |
| `Super + Shift + W`           | Escritura (Omawrite)  |
| `Super + Shift + X`           | X |
| `Super + Shift + Alt + X`           | X (publicación nueva) |
| `Super + Shift + Y`           | YouTube |

Cambiá o agregá atajos en _Configurar > Teclado > Atajos de teclado_.

En la edición China, los atajos de los servicios que no funcionan en China continental abren sus reemplazos locales: `Super + Shift + A` abre DeepSeek, `Super + Shift + Alt + A` Qwen, `Super + Shift + Y` Bilibili, `Super + Shift + S` Amap y `Super + Shift + X` Weibo. Ahí quedan sin asignar los atajos de Spotify, Signal, HEY, WhatsApp, Google Messages y Google Photos.

## Portapapeles universal

| Atajo                  | Función              |
| ----------------------- | --------------------- |
| `Super + A`           | Seleccionar todo en las apps que aceptan `Ctrl + A`    |
| `Super + C`           | Copiar    |
| `Super + X`           | Cortar (no en la terminal)    |
| `Super + V`           | Pegar    |
| `Super + Ctrl + V`           | Administrador del portapapeles    |

Funcionan en todos lados, terminal incluida. Mirá [portapapeles](11-unified-clipboard-history.md).

## Captura

| Atajo              | Función                       |
| ------------------- | ------------------------------ |
| `Print Screen`            | Captura de pantalla                      |
| `Super + Ctrl + Alt + C`            | Captura de pantalla (la misma, para teclados sin tecla Print Screen) |
| `Super + Ctrl + C` | Menú de captura |
| `Alt + Print Screen`            | Grabación de pantalla                     |
| `Super + Shift + Ctrl + Alt + C` | Grabar la pantalla sin audio, sin pasar por el menú (apretalo otra vez para detener) |
| `Super + Print Screen` | Selector de color |
| `Super + Ctrl + Print Screen` | Extraer texto al portapapeles |
| `Super + Alt + [` | Achicar la webcam superpuesta mientras grabás |
| `Super + Alt + ]` | Agrandar la webcam superpuesta mientras grabás |
| `Alt + Shift + L` | Copiar la URL actual de una web app o del navegador |
| `Alt + Shift + D` | Descargar el video de la página actual a `~/Videos` |
| `Alt + Space` | Empezar/terminar el dictado (requiere _Configurar > Predeterminados > Dictado_) |
| `Right Alt` | Mantener apretado para dictar (requiere _Configurar > Predeterminados > Dictado_) |

Para las grabaciones de pantalla, el atajo primero te pregunta qué audio querés y después empieza a grabar. Apretalo otra vez para terminar. Mirá [capturas de pantalla y grabación](14-screenshots-recording.md) para los detalles.

Todas las opciones de captura también están en _Acciones > Capturar_ en el menú de Omarchy (`Super + Space`).

## Notificaciones

| Atajo                  | Función              |
| ----------------------- | --------------------- |
| `Super + ,` | Actuar sobre la última notificación: abrirla o apretar su único botón, elegir entre sus opciones, o descartarla si no tiene ninguna  |
| `Super + Shift + ,` | Descartar todas las notificaciones |
| `Super + Ctrl + ,` | Controlar las notificaciones con el teclado  |
| `Super + Alt + ,` | Descartar la última notificación  |
| `Super + Shift + Alt + ,` | Abrir el historial de notificaciones  |
| `Super + Ctrl + Alt + ,` | Silenciar/reactivar las notificaciones  |

## Estilo

| Atajo                  | Función              |
| ----------------------- | --------------------- |
| `Super + Ctrl + T` | Elegir otro tema (también `Super + Ctrl + Shift + Space`) |
| `Super + Ctrl + W` | Elegir el fondo del tema (también `Super + Ctrl + Space`) |
| `Super + Backspace` | Activar/desactivar la transparencia de una ventana |
| `Super + Ctrl + Backspace` | Activar/desactivar el formato cuadrado con una sola ventana |

Agregá tus propias imágenes de fondo con _Instalar > Estilo > Fondo_ en el menú de Omarchy.

Todas las opciones de estilo también están en _Apariencia_ en el menú de Omarchy (`Super + Space`).

## Alternar

| Atajo                  | Función              |
| ----------------------- | --------------------- |
| `Super + Ctrl + I` | Activar/desactivar el bloqueo por inactividad |
| `Super + Ctrl + Delete` | Prender/apagar la pantalla de la notebook |
| `Super + Ctrl + Alt + Delete` | Activar/desactivar el espejo de la pantalla de la notebook |
| `Super + Shift + Space` | Mostrar/ocultar la barra superior  |
| `Shift + Play` | Pasar a la siguiente fuente multimedia |
| `Super + Shift + Backspace` | Activar/desactivar los espacios entre ventanas |
| `Super + Ctrl + Alt + F` | Escritorio a pantalla completa (barra superior + espacios entre ventanas) |

## Recordatorios

| Atajo                  | Función              |
| ----------------------- | --------------------- |
| `Super + Ctrl + R` | Crear un recordatorio  |
| `Super + Ctrl + Alt + R` | Ver todos los recordatorios  |
| `Super + Ctrl + Shift + R` | Borrar todos los recordatorios  |

## Avisos

| Atajo                  | Función              |
| ----------------------- | --------------------- |
| `Super + Ctrl + Alt + T` | Mostrar la hora como notificación  |
| `Super + Ctrl + Alt + B` | Mostrar la batería como notificación  |
| `Super + Ctrl + Alt + W` | Mostrar/ocultar el clima como notificación  |

## Tmux

La mayoría de los atajos de Tmux empiezan con la tecla prefijo: la apretás, la soltás y después apretás la tecla siguiente. El prefijo es `Ctrl + Space` (`Ctrl + B` también funciona). Podés cambiar estos atajos en `~/.config/tmux/tmux.conf`. Mirá [terminal](25-terminal.md#tmux) para saber qué es Tmux.

### Paneles

| Atajo                  | Función              |
| ----------------------- | --------------------- |
| `Prefix + v` | Dividir el panel al costado (vertical) |
| `Prefix + h` | Dividir el panel abajo (horizontal) |
| `Prefix + x` | Cerrar el panel |
| `Prefix + z` | Hacer zoom en el panel (pantalla completa) |
| `Alt + Return` | Dividir el panel abajo (sin prefijo) |
| `Alt + Shift + Return` | Dividir el panel al costado (sin prefijo) |
| `Alt + Escape` | Cerrar el panel (sin prefijo) |
| `Ctrl + Alt + Arrows` | Moverse entre paneles |
| `Ctrl + Alt + Shift + Arrows` | Cambiar el tamaño de los paneles |

### Ventanas

| Atajo                  | Función              |
| ----------------------- | --------------------- |
| `Prefix + c` | Ventana nueva |
| `Prefix + k` | Cerrar la ventana |
| `Prefix + r` | Renombrar la ventana |
| `Alt + 1-9` | Ir a una ventana específica |
| `Alt + Arrow Left/Right` | Moverse entre ventanas |
| `Alt + Shift + Arrow Left/Right` | Mover la ventana a la izquierda/derecha |

### Sesiones

| Atajo                  | Función              |
| ----------------------- | --------------------- |
| `Prefix + C` | Sesión nueva |
| `Prefix + K` | Cerrar la sesión |
| `Prefix + R` | Renombrar la sesión |
| `Prefix + N` | Sesión siguiente |
| `Prefix + P` | Sesión anterior |
| `Alt + Arrow Up/Down` | Moverse entre sesiones |
| `Prefix + s` | Listar las sesiones |
| `Prefix + d` | Desconectarse de la sesión |

### Modo copia (estilo vi)

| Atajo                  | Función              |
| ----------------------- | --------------------- |
| `Prefix + [` | Entrar al modo copia |
| `v` | Empezar la selección (en modo copia) |
| `y` | Copiar la selección (en modo copia) |

### General

| Atajo                  | Función              |
| ----------------------- | --------------------- |
| `Prefix + q` | Recargar la configuración |
| `Prefix + ?` | Mostrar los atajos de Tmux |
| `Prefix + :` | Línea de comandos |

### Funciones de distribución de Tmux

Estas funciones se tienen que ejecutar dentro de una sesión de Tmux. Mirá [funciones de distribución de Tmux](25-terminal.md#tmux-layout-functions) para ver cómo queda cada una.

| Comando | Función |
| ------- | -------- |
| `tdl <ai> [<second_ai>]` | Crear una distribución de desarrollo con editor, IA y terminal |
| `tdlm <ai> [<second_ai>]` | Crear una distribución de desarrollo por subcarpeta |
| `tds` | Crear un cuadrado de desarrollo con editor, visor de diferencias, terminal y opencode |
| `tsl <count> <command>` | Crear una distribución de enjambre con varios paneles |

## Terminal Ghostty

Ghostty es una de las [terminales](25-terminal.md) que podés instalar desde _Instalar > Terminal_ en el menú de Omarchy.

| Atajo                  | Función              |
| ----------------------- | --------------------- |
| `Ctrl + Shift + E` | Nueva división abajo |
| `Ctrl + Shift + O` | Nueva división al costado |
| `Ctrl + Alt + Arrows` | Moverse entre divisiones |
| `Super + Ctrl + Shift + Arrows` | Cambiar el tamaño de la división de a 10 líneas |
| `Super + Ctrl + Shift + Alt + Arrows` | Cambiar el tamaño de la división de a 100 líneas |
| `Ctrl + Shift + T` | Pestaña nueva  |
| `Ctrl + Shift + Arrows` | Moverse entre pestañas |
| `Alt + Numbers` | Ir a una pestaña específica |
| `Shift + Pg Up/Down` | Desplazarse por el historial |
| `Ctrl + Left mouse` | Abrir el enlace en el navegador |

## Administrador de archivos

| Atajo              | Función                       |
| ------------------- | ------------------------------ |
| `Ctrl + L`            | Ir a una ruta                     |
| `Space`               | Vista previa del archivo (las flechas navegan) |
| `Alt + Up`       | Subir a la carpeta de arriba        |

## Neovim (con lazyvim)

### Navegación

| Atajo                   | Función                        |
| ------------------------ | ------------------------------- |
| `Space`                    | Mostrar las opciones de comandos            |
| `Space Space`              | Abrir un archivo con búsqueda difusa      |
| `Space E`                  | Mostrar/ocultar la barra lateral                  |
| `Space G G`                | Mostrar los controles de git               |
| `Space S G`                | Buscar en el contenido de los archivos             |
| `Ctrl + W W`               | Saltar entre la barra lateral y el editor |
| `Ctrl + Left/right arrow`  | Cambiar el tamaño de la barra lateral          |
| `Shift + H`                      | Ir a la pestaña de la izquierda             |
| `Shift + L`                      | Ir a la pestaña de la derecha            |
| `Space B D`                | Cerrar la pestaña                  |

### En la barra lateral

| Atajo                   | Función                        |
| ------------------------ | ------------------------------- |
| `A`                        | Crear un archivo en la carpeta superior      |
| `Shift + A`                | Crear una subcarpeta en la carpeta superior    |
| `D`                        | Borrar el archivo/carpeta marcado     |
| `M`                        | Mover el archivo/carpeta marcado       |
| `R`                        | Renombrar el archivo/carpeta marcado     |
| `?`                        | Mostrar la ayuda de todos los comandos      |

[Mirá todos los atajos de Neovim que configura LazyVim](https://www.lazyvim.org/keymaps).

## Emojis rápidos

Podés usar `Super + Ctrl + E` para abrir un selector completo de emojis que escribe lo que elegiste directo en la app donde estás, o usar estos accesos rápidos. Apretá `Shift + CapsLock`, soltá y después escribí las dos teclas que siguen. La pista es la palabra en inglés que explica la letra.

| Atajo       | EM | Pista       |
| ------------ | -- | ---------- |
| `Shift + CapsLock M S` | 😄 | smile (sonrisa)      |
| `Shift + CapsLock M C` | 😂 | cry (llorar)        |
| `Shift + CapsLock M L` | 😍 | love (amor)       |
| `Shift + CapsLock M V` | ✌️ | victory (victoria)    |
| `Shift + CapsLock M H` | ❤️ | heart (corazón)      |
| `Shift + CapsLock M Y` | 👍 | yes (sí)        |
| `Shift + CapsLock M N` | 👎 | no         |
| `Shift + CapsLock M F` | 🖕 | fuck       |
| `Shift + CapsLock M W` | 🤞 | wish (deseo)       |
| `Shift + CapsLock M R` | 🤘 | rock       |
| `Shift + CapsLock M K` | 😘 | kiss (beso)       |
| `Shift + CapsLock M E` | 🙄 | eyeroll (revolear los ojos)    |
| `Shift + CapsLock M I` | 😉 | wink (guiño)       |
| `Shift + CapsLock M P` | 🙏 | pray (rezar) |
| `Shift + CapsLock M D` | 🤤 | drool (babearse)      |
| `Shift + CapsLock M M` | 💰 | money (plata)      |
| `Shift + CapsLock M X` | 🎉 | xellebrate (festejar) |
| `Shift + CapsLock M 1` | 💯 | 100%       |
| `Shift + CapsLock M T` | 🥂 | toast (brindis)      |
| `Shift + CapsLock M O` |👌 | ok |
| `Shift + CapsLock M G` |👋 | greeting (saludo) |
| `Shift + CapsLock M A` |💪 | arm (brazo) |
| `Shift + CapsLock M B` |🤯 | blowing (volarse la cabeza) |

## Autocompletados rápidos

| Atajo       | Completa       |
| ------------ |  ---------- |
| `Shift + CapsLock Space Space` | — (raya)   |
| `Shift + CapsLock Space N` | Tu nombre (el que ingresaste en la configuración)  |
| `Shift + CapsLock Space E` | Tu email (el que ingresaste en la configuración)  |

Podés agregar los tuyos editando `~/.XCompose` y después ejecutando `omarchy restart xcompose` en la terminal para que se tomen los cambios.
