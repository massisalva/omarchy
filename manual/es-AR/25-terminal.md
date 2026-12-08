# Terminal

La terminal es donde escribís comandos, y en Omarchy la vas a usar mucho. Abrís una nueva con `Super + Return`.

[Foot](https://codeberg.org/dnkl/foot) es la terminal predeterminada de Omarchy. Es rápida, liviana y anda bien hasta en computadoras viejas. Eso sí, no tiene pestañas ni divisiones propias.

Si usás [Tmux](#tmux), capaz no te importa, pero si no, Omarchy también soporta por completo _Alacritty_, _Ghostty_ y _Kitty_ como alternativas. Elegí la que prefieras en _Instalar > Terminal_ en el menú de Omarchy. `Super + Return` apunta automáticamente a la terminal que hayas instalado así, y podés cambiar entre las terminales instaladas en _Configurar > Predeterminados > Terminal_.

## Tmux

Tmux divide una terminal en paneles y ventanas (o sea, pestañas), y los mantiene corriendo en una sesión después de que cerrás la terminal. Funciona igual sin importar qué terminal uses, e incluso en equipos remotos, así que cuando entrás por SSH a un servidor podés trabajar igual.

`Super + Alt + Return` abre Tmux en una terminal nueva. La primera vez arranca una sesión llamada Work. Cerrar esa terminal no termina la sesión, y el mismo atajo te vuelve a meter en ella.

La mayoría de los atajos de Tmux empiezan con la tecla prefijo: apretá `Ctrl + Space`, soltá y después apretá la tecla siguiente. Así, `Ctrl + Space` y después `s` muestra todas tus sesiones activas.

Omarchy trae una configuración de Tmux pensada para la ergonomía, con un montón de atajos para aprender, así que tené [la hoja de referencia a mano](10-hotkeys.md#tmux) (`Super + Alt + K` la muestra en pantalla).

## Funciones de distribución de Tmux

Como Tmux es programable, un solo comando puede armar toda una distribución. Omarchy trae cuatro funciones para distribuciones de desarrollo comunes. Ejecutalas dentro de una sesión de Tmux. La lista corta está en [funciones de shell](28-shell-functions.md#dev-layouts).

`tdl [agent]` arma una interfaz dividida en tres, al estilo de un IDE, con tu editor a la izquierda, el [agente de IA](32-ai.md) que elijas a la derecha (por ejemplo `c` para opencode, `cx` para Claude o `codex` para OpenAI) y una terminal abajo.

El editor es el que indique `$EDITOR`, así que primero elegí Neovim (u otro editor de terminal) en _Configurar > Predeterminados > Editor_. Plain, el predeterminado de las instalaciones nuevas, se abre en su propia ventana en lugar del panel.

Así, `tdl c` arrancaría esto (o directamente `ic`):

![La distribución tdl: editor a la izquierda, un agente a la derecha y una terminal abajo](images/tmux-tdl.webp)

También podés sumar un segundo agente con `tdl c cx` (opencode + claude) (o directamente `icx`):

![La distribución tdl con dos agentes apilados a la derecha](images/tmux-tdl2.webp)

También está `tds`, que arma un cuadrado de cuatro partes con Neovim arriba a la izquierda, un visor de diferencias en vivo arriba a la derecha, una terminal abajo a la izquierda y opencode abajo a la derecha. Necesita Hunk, de _Instalar > CLI_, y OpenCode, de _Instalar > IA > CLI_.

Además podés armar esta distribución para cada subcarpeta de la carpeta actual con `tdlm [agent]`, y después moverte con `Alt + 1/2/3/4/5/...`:

![La distribución tdlm con una ventana de tmux por carpeta de proyecto](images/tmux-tdlm.webp)

Por último, podés lanzar un enjambre de agentes con `tsl [panes] [command]`. Así, `tsl 4 c` te da una grilla con cuatro agentes de opencode:

![La distribución tsl con cuatro agentes en una grilla](images/tmux-tsl.webp)
