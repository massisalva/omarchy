# Teclado, mouse y touchpad

Las distribuciones de teclado y los idiomas de entrada se eligen desde el menú de Omarchy (`Super + Space`), en _Configurar > Teclado_. Todo lo más fino, como la velocidad de repetición de teclas, la sensibilidad del puntero, el desplazamiento natural y los gestos del touchpad, se configura en _Configurar > Entrada_, que abre tus ajustes de entrada en tu editor. Lo que pongas ahí reemplaza los valores predeterminados de Omarchy.

## Distribuciones de teclado

Elegí las distribuciones con las que escribís, como inglés y francés, en _Configurar > Teclado > Teclados_. Las opciones son las mismas que ofreció el instalador. Con más de una, apretá `Super + I` para recorrerlas y `Super + Shift + I` para volver, o usá el indicador de teclado que aparece a la derecha de la barra superior.

## Ajustar teclado, mouse y touchpad

Hyprland te deja configurar todos tus dispositivos de entrada con muchísimo detalle. Podés hacer que la repetición del teclado sea supersónica o que el touchpad use desplazamiento natural. Acá tenés un ejemplo de lo que podés poner en _Configurar > Entrada_:

```lua
hl.config({
  input = {
    -- Use multiple keyboard layouts and switch between them with Left Alt + Right Alt
    kb_layout = "us,dk",
    kb_options = "omarchy:shift_caps_compose,grp:alts_toggle",

    -- Change speed of keyboard repeat
    repeat_rate = 40,
    repeat_delay = 600,

    -- Increase sensitivity for mouse/trackpad (default: 0)
    sensitivity = 0.35,

    touchpad = {
      -- Use natural (inverse) scrolling
      natural_scroll = true,

      -- Use two-finger clicks for right-click instead of lower-right corner
      clickfinger_behavior = true,

      -- Control the speed of your scrolling
      scroll_factor = 0.3,
    },
  },
})

-- Scroll faster in the terminal
o.window("(Alacritty|kitty|foot)", { scroll_touchpad = 1.5 })
```

Podés [ver todas las opciones de entrada](https://wiki.hypr.land/Configuring/Basics/Variables/#input) en la wiki de Hyprland.

### La tecla de composición

CapsLock funciona como un Bloq Mayús común, y `Shift + CapsLock` es la tecla de composición, la que arranca los [emojis rápidos](10-hotkeys.md#quick-emojis) y [otros autocompletados](10-hotkeys.md#quick-completions). Si preferís tener la tecla de composición en otro lado, reemplazá `omarchy:shift_caps_compose` en `kb_options`. Por ejemplo, esto pasa la tecla de composición a Right Alt:

```lua
hl.config({
  input = {
    kb_options = "compose:ralt",
  },
})
```

### Usar Alt como Super

En algunos teclados no es cómodo usar la tecla Windows o Cmd como Super. Podés intercambiarla con Alt con este cambio:

```lua
hl.config({
  input = {
    kb_options = "omarchy:shift_caps_compose,altwin:swap_alt_win",
  },
})
```

### Teclas de función

La fila de arriba del teclado de una notebook manda las teclas multimedia (volumen, brillo, etc.) por defecto, y manteniendo apretado `Fn` te da F1-F12. `Fn + Esc` lo traba al revés hasta que lo vuelvas a apretar.

La mayoría de los teclados recuerdan esa traba solos. Las notebooks ASUS y los teclados estilo Apple se lo dejan a Linux, que los arranca en las teclas multimedia en cada inicio. Para que arranquen en F1-F12, ejecutá `omarchy device keyboard toprow fnkeys` (y `omarchy device keyboard toprow mediakeys` para volver). En algunas notebooks se aplica después de reiniciar. Las Mac con Apple Silicon mantienen su propio ajuste.

## Gestos del touchpad

Deslizá los dedos en el touchpad para moverte por el escritorio:

| Gesto | Acción |
| --- | --- |
| Tres dedos a la izquierda / derecha | Espacio de trabajo anterior / siguiente, incluidos los vacíos |
| Tres dedos hacia arriba | Mostrar/ocultar la consola Quake |
| Tres dedos hacia abajo | Abrir el menú de Omarchy |
| Cuatro dedos a la izquierda / derecha | Mover la ventana activa al espacio de trabajo anterior / siguiente |
| Cuatro dedos hacia abajo | Activar/desactivar la pantalla completa |

Para cambiar uno, anulalo en _Configurar > Entrada_ antes de agregar tu propio [gesto del touchpad](https://wiki.hypr.land/Configuring/Advanced-and-Cool/Gestures/), porque Hyprland no acepta dos gestos con los mismos dedos y la misma dirección:

```lua
hl.gesture({ fingers = 3, direction = "up", action = "unset" })
hl.gesture({ fingers = 3, direction = "up", action = "fullscreen" })
```

Para apagar todos los gestos de Omarchy, poné `omarchy_default_gestures = false` cerca del principio de `~/.config/hypr/hyprland.lua`, antes de que se carguen los valores predeterminados de Omarchy.

En las notebooks Dell XPS con touchpad háptico, también podés poner la fuerza del clic en baja, media o alta en _Acciones > Hardware > Respuesta háptica_.

## Escribir en chino, japonés y coreano

Estos idiomas se escriben con un método de entrada: tipeás sonidos o trazos en un teclado común, y el método de entrada los convierte en caracteres. Omarchy te configura uno y les da a todos los idiomas los mismos atajos para cambiar.

### Configurarlo

Al instalar, elegí japonés, coreano, chino (simplificado, Pinyin), Taiwán (Zhuyin) o Hong Kong (Cangjie) cuando el instalador te pregunte por el teclado. Omarchy configura solo el teclado y el método de entrada que corresponde, incluso durante la configuración sin conexión del primer arranque.

| Opción del instalador | Método de entrada |
| --- | --- |
| Japonés | Mozc |
| Japonés (teclado US) | Mozc con una distribución de teclado US |
| Coreano | Hangul estándar de dos juegos |
| Chino (simplificado, Pinyin) | Pinyin |
| Taiwán (Zhuyin) | Chewing, en su disposición Zhuyin estándar |
| Hong Kong (Cangjie) | Cangjie, con las formas de caracteres de Hong Kong |

Después de instalar, agregá o sacá métodos de entrada en _Configurar > Teclado > Métodos de entrada_. Igual que _Teclados_, el selector se abre dentro del menú de Omarchy con lo que tenés elegido ya marcado. Hacé clic o apretá `Enter` para marcar o desmarcar una opción, y cada cambio se aplica al instante. Desmarcar un método de entrada lo saca del ciclo sin desinstalarlo, y la distribución de teclado sigue disponible.

Elegir un idioma de entrada no cambia el idioma del escritorio. Al revés, elegir japonés, coreano o chino en _Configurar > Región > Idioma_ suma su método de entrada si todavía no tenés ninguno.

### Cambiar mientras escribís

La escritura arranca en modo latino.

| Tecla | Qué hace |
| --- | --- |
| `Super + I` | Pasa al siguiente método de entrada o distribución de teclado |
| `Super + Shift + I` | Vuelve para atrás, así que con tres configurados podés moverte entre dos vecinos |
| Tocar `Shift` solo | Sale de un método de entrada como Pinyin a letras latinas, y vuelve con el siguiente toque, como en Sogou, Microsoft Pinyin y macOS. `Shift` más una letra sigue escribiendo una mayúscula. |
| 全角/半角 (teclados japoneses) | Prende y apaga la entrada en japonés |
| 変換 / 無変換 (teclados japoneses) | Prende / apaga la entrada en japonés |
| 한/영 (coreano) | Prende y apaga Hangul |
| 한자 (coreano) | Convierte a Hanja |

Con coreano, 한/영 y 한자 funcionan tanto si tu teclado tiene teclas propias para eso como si manda Right Alt y Right Ctrl en su lugar, como hacen muchas notebooks. Así que ahí Right Alt y Right Ctrl no son modificadores comunes, y el dictado se prende y se apaga con `Alt + Space`.

El indicador de teclado aparece a la derecha de la barra superior cuando tenés más de una distribución de teclado o método de entrada. Hacé clic para cambiar el idioma de entrada; el japonés muestra あ para hiragana. Si además tenés varias distribuciones de teclado, hacé clic derecho en el indicador para recorrerlas.

Para elegir entre caracteres japoneses, pasá a japonés, escribí una palabra como `nihongo` y apretá `Space` dos veces. Apretá `Enter` para aceptar.

### Bueno saber

- Las teclas de Hangul, Zhuyin y Cangjie quedan en sus posiciones estándar aunque escribas letras latinas con Dvorak, Colemak o AZERTY. Si las tuyas no, porque agregaste Hangul o Chewing en una versión anterior de Omarchy, desmarcalo y volvé a marcarlo en _Configurar > Teclado > Métodos de entrada_ para que sus teclas pasen ahí. Omarchy no toca un motor con el que ya escribís.
- `Ctrl + Space` sigue libre para Tmux y Herdr, y `Shift + CapsLock` sigue siendo la tecla de composición.
- `Super + I` funciona junto con las teclas de cambio de Fcitx que ya uses, y tus teclas de cambio personalizadas se conservan. Podés pisar el atajo en _Configurar > Teclado > Atajos de teclado_.
- Quick, Boshiamy y Array vienen en el mismo paquete que Cangjie y aparecen en el selector de _Métodos de entrada_.
- Los métodos de entrada y la tecla de composición usan el servicio [Fcitx5](https://fcitx-im.org/) que ya corre en cada sesión. Para otras disposiciones o teclas del motor, instalá su herramienta de configuración con `omarchy pkg add fcitx5-configtool` y abrila desde una terminal.

### Desde la terminal

`omarchy setup keyboard` y `omarchy setup input` abren los mismos selectores que el menú. Para sumar un idioma directamente, usá `omarchy setup input mozc`, `hangul`, `pinyin`, `chewing` o `cangjie5`.
