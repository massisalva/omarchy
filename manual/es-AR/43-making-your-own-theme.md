# Crear tu propio tema

Un tema es una carpeta en `~/.config/omarchy/themes`. Su corazón es un archivo de colores, `colors.toml`, que Omarchy convierte en configuraciones que combinan para cada app a la que le da tema. Mientras tu tema esté dentro de esa carpeta, va a aparecer en el menú para elegir temas.

Hay dos formas de hacer uno:

- **A mano.** Copiá uno de los temas que ya existen como base (buscalos en `/usr/share/omarchy/themes`) y después ajustalo a tu gusto.
- **Con Aether.** La app Aether, que viene incluida, te deja crear un tema nuevo con una interfaz gráfica encantadora para jugar con los colores y buscar fondos. Abrila desde la grilla de apps con `Super + Alt + Space`.

### A qué le da tema colors.toml

El archivo principal que tenés que ajustar es `colors.toml`. Ahí se define el conjunto de colores que se usa para generar la configuración de:

- Toda la shell de Omarchy (barra superior, menú, notificaciones, OSD y pantalla de bloqueo) y Hyprland
- La terminal (Foot/Alacritty/Ghostty/Kitty) y btop
- Chrome y los demás navegadores basados en Chromium
- Neovim, Helix, VSCode y Obsidian
- Las apps Qt, los íconos de las apps, el método de entrada y el selector para compartir pantalla
- La luz del teclado
- Varias herramientas de IA (Claude, Pi, Hermes, T3 Code, Herdr)

### Modo claro

Si estás haciendo un tema claro, poné `mode = "light"` al principio de tu `colors.toml`. Así va a quedar emparejado automáticamente con el modo claro en todas las apps. (Dejar un archivo vacío llamado `light.mode` en la raíz del tema también funciona.)

### Pantallas de arranque e inicio de sesión

La pantalla que pide la contraseña del disco al arrancar, y la de inicio de sesión, dibujan el logo de Omarchy en el color `accent` de tu tema sobre su `background`, con el campo de la contraseña en su `foreground` y `red` para una contraseña incorrecta. No hace falta incluir nada extra para ellas, y el `unlock.png` o el `preview-unlock.png` de un tema no se usan. En las Mac con Apple Silicon, la pantalla de la contraseña del disco mantiene el aspecto predeterminado de Omarchy, sea cual sea el tema.

### Darle tema a apps que Omarchy no cubre

Si usás una app que no está en la lista de arriba, podés enseñarle a Omarchy a darle tema vos mismo con una plantilla. Poné un archivo en `~/.config/omarchy/themed/` con el nombre de la configuración que genera más la extensión `.tpl`, y escribí la configuración usando `{{ background }}`, `{{ foreground }}`, `{{ accent }}`, `{{ red }}`, `{{ color0 }}` a `{{ color15 }}` y el resto de la paleta como marcadores. Cada vez que cambiás de tema, el archivo se regenera con los colores de ese tema.

En esa carpeta hay un `alacritty.toml.tpl.sample` totalmente comentado para copiar. Lista todas las variables que podés usar, más los modificadores `_strip` y `_rgb` para las apps que quieren los colores sin el `#` o en RGB decimal. Tus plantillas tienen prioridad sobre las de Omarchy, así que también podés usar esto para cambiar cómo se le da tema a una app incluida.

### Compartir tu tema

Para compartir tu tema, subilo a un servidor git público, como GitHub. Después, la gente lo puede instalar con _Instalar > Estilo > Tema_ en el menú de Omarchy (`Super + Space`) usando esa URL.

Llamá al repositorio `omarchy-[themename]-theme`, y el tema aparece bien, solo como `[themename]`, en el menú para elegir temas después de instalarlo. Ese `[themename]` pasa a ser el nombre de la carpeta del tema, así que tiene reglas:

- Tiene que empezar con una letra, un dígito o un guion bajo.
- El resto puede tener letras, dígitos, `.`, `_`, `+` y `-`.
- Las mayúsculas se pasan a minúsculas solas.
- Cualquier otra cosa, como un espacio, una comilla o un carácter que no sea del inglés, se rechaza al instalar.

Así que `omarchy-tokyo-night-theme`, `omarchy-flexoki_light-theme` y `omarchy-c++-theme` se instalan sin problema.

Podés hacer que tu tema se sume a [la página de temas extra](https://omarchy.org/themes/) mandando un pull request al [repositorio omarchy-site](https://github.com/omacom-io/omarchy-site).

### Qué puede tener un tema instalado

Instalar el tema de otra persona tendría que cambiar cómo se ve tu escritorio, nunca qué ejecuta. Por eso Omarchy trata distinto a los dos tipos de tema:

- **Un tema que escribís vos** en `~/.config/omarchy/themes` puede tener lo que quieras. Es tu computadora y tu archivo, y Omarchy aplica todo.
- **Un tema que instalás desde el repositorio de otra persona** con `omarchy theme install` conserva todo lo que es color y pierde el puñado de archivos que ejecutarían código en tu máquina.

Qué se descarta de un tema instalado, y por qué:

| Archivo | Por qué se descarta |
| --- | --- |
| Cualquier archivo `.lua` | El `hyprland.lua` de un tema es Lua que tu compositor ejecuta al iniciar sesión |
| Las configuraciones de la terminal (`alacritty.toml`, `foot.ini`, `ghostty.conf`, `kitty.conf`) | Una configuración de terminal indica el programa que abre tu terminal |
| `vscode.json` | Indica una extensión de VSCode para instalar |

Todo lo demás sigue funcionando exactamente como lo escribió el autor del tema: `btop.theme`, `chromium.theme`, `helix.toml`, `shell.toml`, los fondos y las vistas previas se conservan. Solo lo que se descartó se regenera a partir de `colors.toml` en tu máquina. Así que, si vas a distribuir un tema, no lo armes alrededor de esos archivos.

Omarchy distingue unos de otros según si el tema tiene su propio repositorio git adentro, que es lo que deja `omarchy theme install` cuando lo clona.
