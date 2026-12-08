# Archivos de configuración (dotfiles)

Casi todo en Omarchy se define en archivos de texto plano, y cambiar tu configuración quiere decir editar uno de ellos. En Linux se los llama dotfiles, porque viven en carpetas ocultas cuyo nombre empieza con un punto. Hay dos lugares para conocer:

- `~/.config` tiene tus archivos, para tus cambios. Las actualizaciones no los tocan, salvo en la rara ocasión en que una actualización tiene que devolver una configuración a la original, y entonces tu versión se guarda al lado como un archivo `.bak.<timestamp>`.
- `/usr/share/omarchy` tiene los valores predeterminados de Omarchy. No los edites: son del paquete de Omarchy, así que tus cambios simplemente se pisan en la próxima actualización. Para cambiar un valor predeterminado, pisalo desde `~/.config`.

La forma más fácil de entrar es el menú de Omarchy (`Super + Space`): _Configurar > Teclado > Atajos de teclado_, _Configurar > Entrada_ y _Configurar > Configuración > [archivo]_ abren las configuraciones clave en tu editor (Plain en las instalaciones nuevas, Neovim en las máquinas instaladas antes de la 4.6; lo cambiás en _Configurar > Predeterminados > Editor_). Cuando editás un archivo así, todo lo que haga falta reiniciar se reinicia solo cuando cerrás el editor.

### Los archivos clave

| Archivo                  | Para qué sirve              |
| ----------------------- | --------------------- |
| `~/.config/hypr/hyprland.lua` | La configuración principal de Hyprland. Carga los valores predeterminados de Omarchy más tus archivos de ajustes de abajo. [Más información sobre la configuración de Hyprland](https://wiki.hypr.land/Configuring/).  |
| `~/.config/hypr/bindings.lua` | Tus propios atajos de teclado y los cambios a los predeterminados. |
| `~/.config/hypr/monitors.lua` | Los ajustes de monitor que no cubre el panel de monitores, como la rotación, modos extra o mantener un monitor apagado. |
| `~/.config/hypr/input.lua` | Tu distribución de teclado y los ajustes del mouse y el touchpad. |
| `~/.config/hypr/looknfeel.lua` | Los espacios, bordes, animaciones y el resto del aspecto. |
| `~/.config/hypr/autostart.lua` | Los procesos extra que arrancan con la sesión. |
| `~/.config/omarchy/shell.json` | La shell de Omarchy: posición, distribución y widgets de la barra, más los tiempos del salvapantallas, el bloqueo y la inactividad. |
| `~/.config/foot/foot.ini` | Tu terminal (foot es la predeterminada). |
| `~/.XCompose` | Tus emojis de acceso rápido y el autocompletado de nombre y mail. Acordate de ejecutar `omarchy restart xcompose` después de hacer cambios. |

Si terminás haciendo muchos cambios para ajustar tu configuración, conviene hacer una copia de seguridad de todos estos dotfiles. [Stow es una gran forma de hacerlo](https://www.youtube.com/watch?v=NoFiYOqnC4o).

### Volver a los valores predeterminados

Si hacés un lío con la configuración, hay tres niveles para deshacer, de suave a drástico:

| Qué | Cómo | Qué hace |
| --- | --- | --- |
| Una configuración | _Actualizar > Configuración_ en el menú de Omarchy | Devuelve la configuración que elijas a la predeterminada de Omarchy |
| Todas las configuraciones | `omarchy reinstall configs` | Devuelve todas las configuraciones a las predeterminadas |
| Configuraciones y paquetes | `omarchy reinstall` | Reinstala todos los paquetes predeterminados de Omarchy, te pasa al canal estable (edge en Apple Silicon), baja de versión los paquetes que estén demasiado nuevos y restablece todos los archivos de configuración |

Los tres pisan tus propios cambios en las configuraciones que restablecen, así que antes copiá lo que quieras conservar.

Si el problema vino de una actualización y no de tus propios cambios, mejor [volvé a una instantánea](48-system-snapshots.md).

### Cambiar un atajo de teclado

Podés cambiar casi cualquier valor predeterminado desde `~/.config`, como los atajos de teclado. Editá `~/.config/hypr/bindings.lua` para, por ejemplo, reemplazar [Obsidian](https://obsidian.md/) por [Joplin](https://joplinapp.org/) (instalalo con `omarchy pkg add joplin-bin`):

```lua
o.rebind("SUPER + SHIFT + O", "Joplin", "joplin-desktop")
```

`o.rebind` saca el atajo existente antes de agregar el reemplazo. Acepta los mismos argumentos que `o.bind`, incluidos los ayudantes de lanzamiento y las opciones del atajo. Usá `o.bind` para agregar un atajo, o `hl.unbind` para sacar uno sin reemplazarlo.

### Arrancar tus propias apps con la sesión

Si querés que algo corra cada vez que iniciás sesión, como un demonio de sincronización, una app de chat o un script tuyo, ponelo en `~/.config/hypr/autostart.lua`:

```lua
o.launch_on_start("my-service")
```

Así el comando arranca como parte de la sesión, y se cierra como corresponde cuando cerrás sesión.

### Agregar tus propios exports, funciones y alias de shell

Omarchy trae un montón de alias cómodos y funciones útiles, pero es muy común querer sumar los tuyos. Los alias, funciones y exports van en `~/.bashrc`. Ese archivo no se pisa con las actualizaciones. Si querés cambiar algún valor predeterminado de Omarchy, también lo podés hacer ahí sin problema.

### Definir variables de entorno para el escritorio

Las variables que tiene que ver todo el escritorio, no solo tu terminal, van en archivos dentro de `~/.config/uwsm/env.d/` (UWSM es el administrador de sesión que arranca el escritorio). Esos archivos se ejecutan antes de que arranque tu escritorio, así que un error de shell en uno te puede devolver a la pantalla de inicio de sesión. Mantené una terminal que funcione abierta mientras los editás. Para desactivar uno, sacalo de `env.d`. Mirá [cómo recuperar el inicio de sesión](50-troubleshooting.md#my-password-is-accepted-but-i-return-to-the-login-screen) si un cambio no te deja entrar.

### Agregar tus propias opciones al menú

Podés sumarle tus propias filas al menú de Omarchy (`Super + Space`) editando `~/.config/omarchy/extensions/omarchy-menu.jsonc`. Las opciones se identifican con un id con puntos, y el id es lo que las ubica en el árbol, así que `personal` aparece en el menú raíz y `personal.notes` aparece dentro de él:

```jsonc
"personal": {"icon":"","label":"Personal"},
"personal.notes": {"icon":"󰎞","label":"Notes","action":"omarchy-launch-editor ~/notes"},
```

Si reusás un id que ya existe, pisás esa fila en vez de agregar una nueva. El archivo trae todos los campos disponibles documentados como comentarios.

### Correr scripts ante eventos del sistema

Omarchy dispara hooks en un puñado de momentos, y podés colgar tus propios scripts de ellos. Viven en `~/.config/omarchy/hooks/<event>.d/`, una carpeta por evento, y cada archivo que haya adentro y no termine en `.sample` se corre con bash, con tu usuario, cuando pasa el evento:

| Evento | Cuándo se ejecuta |
| ----- | ------------ |
| `post-boot` | Justo después de que arrancó el escritorio |
| `post-update` | Cerca del final de `omarchy update`, después de los paquetes, las migraciones y los reinicios de servicios, y antes de que se actualicen las herramientas de mise |
| `pre-refresh-pacman` | Después de que `omarchy refresh pacman` vuelve a sincronizar la configuración de paquetes y antes de que actualice los paquetes; un cambio de canal lo ejecuta durante ese mismo paso de actualización |
| `theme-set` | Después de un cambio de tema (nombre del tema en `$1`) |
| `font-set` | Después de un cambio de fuente (nombre de la fuente en `$1`) |
| `battery-low` | Cuando queda poca batería (porcentaje en `$1`) |

Cada una de esas carpetas ya trae un archivo `.sample` que muestra cómo es un hook. Sacale el `.sample` al nombre para ponerlo a trabajar. Para instalar un script que escribiste en otro lado, usá `omarchy hook install post-boot ~/my-hook`, que lo copia y lo hace ejecutable.

Dos notas sobre los hooks de paquetes:

- `pre-refresh-pacman` es el lugar para repositorios propios o líneas `IgnorePkg`, ya que corre antes de la transacción de paquetes.
- Un hook que use `sudo` no te vuelve a pedir la contraseña: `post-update` corre mientras la autorización de sudo de `omarchy update` sigue vigente, y `pre-refresh-pacman` corre justo después de que `omarchy refresh pacman` usó sudo.

### Meterle mano al propio Omarchy

Mirá, es tu computadora. Podés hacer lo que quieras con ella. Pero si insistís en cambiar los archivos internos de Omarchy, no edites `/usr/share/omarchy`. Pasate al canal dev con _Actualizar > Canal > Desarrollo_. Eso conecta Omarchy a una copia git del código fuente en `~/omarchy`, que podés cambiar como se te antoje. ¡Acá nadie te va a decir qué hacer!
