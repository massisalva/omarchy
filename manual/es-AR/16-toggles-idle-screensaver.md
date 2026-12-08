# Interruptores, inactividad y salvapantallas

Mucho de lo que cambiás día a día no es realmente un ajuste. Es un modo que prendés por una hora y después apagás: luz nocturna cuando trabajás hasta tarde, no molestar mientras presentás, mantener activo mientras mirás algo. Omarchy los llama interruptores (toggles), y todos funcionan igual: un atajo, una opción del menú y un comando, que mueven el mismo interruptor.

Este capítulo también cubre lo que pasa cuando te alejás: el salvapantallas, el bloqueo por inactividad y la pantalla de bloqueo.

### El menú Alternar

`Super + Ctrl + O` abre directamente _Acciones > Alternar_, o podés llegar ahí desde el menú de Omarchy (`Super + Space`). Al lado, en _Apariencia_, están los interruptores de cómo se ve el escritorio.

Desde la terminal, los mismos interruptores son `omarchy toggle <thing>`. Ejecutá `omarchy toggle` solo para ver todo el grupo.

| Interruptor | Atajo | Comando |
| ------ | ------ | ------- |
| Luz nocturna | — | `omarchy toggle nightlight` |
| Silenciar notificaciones | `Super + Ctrl + Alt + ,` | `omarchy toggle notification silencing` |
| Mantener activo (sin bloqueo por inactividad) | `Super + Ctrl + I` | `omarchy toggle idle` |
| Captura de fallos | — | `omarchy toggle crash-capture` |
| Salvapantallas | — | `omarchy toggle screensaver` |
| Sincronizar el tema de [Herdr](https://herdr.dev) | — | `omarchy toggle theme sync` |
| Barra superior | `Super + Shift + Space` | `omarchy toggle bar` |
| Escritorio en pantalla completa (sin barra ni márgenes) | `Super + Ctrl + Alt + F` | `omarchy toggle fullscreen desktop` |
| Animaciones, desenfoque y sombras | — | `omarchy toggle animations` |
| Touchpad | Tecla `Touchpad Toggle` | `omarchy device touchpad` |
| Pantalla táctil | — | `omarchy device touchscreen` |
| Suspender | — | `omarchy toggle suspend` |
| GPU híbrida | — | `omarchy device gpu hybrid` |

Los interruptores de touchpad, pantalla táctil y GPU híbrida están en _Acciones > Hardware_ (`Super + Ctrl + H`) y no en Alternar, porque aparecen solo cuando de verdad tenés ese hardware. Un touchpad o una pantalla táctil que apagás sigue apagado después de reiniciar.

_Apariencia_ tiene la barra superior (en _Barra de menú_) y las animaciones, más algunas cosas que no son comandos `omarchy toggle` pero se comportan igual: el porcentaje de batería en la barra superior, la distribución predeterminada de los espacios de trabajo y, en _Ventanas_, los espacios entre ventanas (`Super + Shift + Backspace`) y el formato cuadrado con una sola ventana (`Super + Ctrl + Backspace`).

Cuando el escritorio no tiene una GPU para dibujar y tiene que usar el procesador en su lugar, como en las Mac cuya GPU todavía no tiene soporte, en la mayoría de las máquinas virtuales o cuando no carga un driver de video, Omarchy apaga las animaciones, el desenfoque y las sombras para esa sesión y te avisa una vez con una notificación. _Apariencia > Con animaciones_ los vuelve a prender, y Omarchy se acuerda de eso también para las próximas sesiones.

Para consultar un interruptor desde un script, usá `omarchy toggle enabled`, que responde con su código de salida:

```bash
omarchy toggle enabled screensaver-off && echo "screensaver is off"
```

La mayoría de los interruptores son un archivo marcador en `~/.local/state/omarchy/toggles/`. Los marcadores llevan el nombre del estado apagado (`screensaver-off`, `suspend-off`, `bar-off`), así que si existen, la función está desactivada.

### Indicadores en la barra superior

Cuando un modo está prendido, aparece un glifito en el medio de la barra superior, al lado del reloj. Hacé clic ahí para volver a apagarlo. Mirá [indicadores](09-the-top-bar.md#indicators) para saber qué significa cada uno y cómo dejarlos siempre visibles.

### Luz nocturna

La luz nocturna vuelve más cálida la pantalla, a 4000K, y si la alternás otra vez vuelve a 6500K. Prendela o apagala desde el menú de interruptores (`Super + Ctrl + O`) o con `omarchy toggle nightlight`. La maneja un programa llamado hyprsunset, que el interruptor arranca por vos si todavía no está corriendo.

Por defecto, la pantalla queda intacta hasta que pidas calidez. Si preferís que cambie según la hora, abrí _Configurar > Configuración > Hyprsunset_ y reemplazá el perfil por un perfil horario:

```
profile {
    time = 20:00
    temperature = 4000
}
```

Después hacé que hyprsunset arranque al iniciar sesión agregando `o.launch_on_start("hyprsunset")` a `~/.config/hypr/autostart.lua`. El par 4000K/6500K que usa el interruptor es fijo, así que _Configurar > Configuración > Hyprsunset_ es también el lugar si querés otra temperatura.

### No molestar

`Super + Ctrl + Alt + ,` silencia las notificaciones, y el indicador de la campana tachada queda en la barra superior mientras está prendido. No se pierde nada: las notificaciones silenciadas quedan retenidas, y `Super + Shift + Alt + ,` vuelve a mostrar las últimas. Mirá [silenciar las notificaciones](12-notices.md#silencing-notifications) para saber qué pasa igual.

### Inactividad

Cuando dejás de usar la máquina, el salvapantallas arranca a los dos minutos y medio y la pantalla se bloquea a los cinco. Los tiempos están en un bloque `idle` en el nivel superior de `~/.config/omarchy/shell.json`:

```json
{
  "version": 1,
  "idle": {
    "screensaver": 150,
    "lock": 300
  }
}
```

Los dos números son segundos contados desde que quedaste inactivo, no uno a partir del otro. Así que, con los valores predeterminados, la pantalla de bloqueo toma el control a los cinco minutos, haya aparecido el salvapantallas o no. Guardá el archivo y la shell toma los tiempos nuevos al instante.

Si cerrás el salvapantallas antes del momento del bloqueo, eso cuenta como actividad y el bloqueo pendiente se cancela. No te quedás afuera por echarle un vistazo a la máquina.

Para que deje de bloquearse por inactividad del todo, `Super + Ctrl + I` (o `omarchy toggle idle`) prende mantener activo, y aparece en la barra superior el indicador de la taza de café. Es el que conviene apretar antes de una presentación larga o de una compilación que querés seguir. Apretalo otra vez para volver a lo normal. `omarchy toggle idle status` muestra el estado actual como JSON, por si lo necesitás desde un script.

Esto es sobre el bloqueo y el salvapantallas, no sobre la energía. Suspender e hibernar tienen su propia configuración en [energía, suspensión e hibernación](37-system-sleep.md).

### El salvapantallas

El salvapantallas de Omarchy es arte ASCII pasando por efectos de texto aleatorios, uno por monitor. Cualquier tecla, clic, scroll o movimiento del mouse lo cierra.

Podés arrancarlo cuando quieras desde _Sistema > Salvapantallas_ (`Super + Esc` abre el menú Sistema), que lo muestra aunque hayas apagado el salvapantallas por inactividad. Por defecto no tiene atajo propio.

`omarchy toggle screensaver` es lo que apaga el de inactividad, si preferís pasar directo de trabajar a bloqueado.

El logo que dibuja lo podés cambiar en _Apariencia > Marca > Salvapantallas_. Subí un png o un svg y Omarchy lo convierte a ASCII. Mirá [marca personal](42-branding.md).

### La pantalla de bloqueo

`Super + Ctrl + L` bloquea la máquina. Eso abre la pantalla de bloqueo de la shell de Omarchy, apaga la pantalla, vuelve tu distribución de teclado a la primera para que no escribas la contraseña en el alfabeto equivocado y, si lo tenés abierto, bloquea 1Password de paso.

La pantalla de bloqueo acepta una contraseña, y también una huella digital una vez que configures una. Eso, y las demás formas de autenticarte, se explican en [autenticación por hardware](38-hardware-authentication.md).
