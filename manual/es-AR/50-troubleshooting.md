# Solución de problemas

Este capítulo es para cuando algo está roto. Buscá tu síntoma abajo. Para preguntas de "¿cómo hago...?", mirá [las preguntas frecuentes](51-faq.md).

Si tu problema no está acá, ejecutá `omarchy debug` en una terminal. Elegí _Upload log_ y compartí el link en #omarchy-help en [Discord](https://omarchy.org/discord). Si no tenés conexión, elegí _Save in current directory_ y compartí el registro cuando vuelvas a estar en línea.

## Instalar y arrancar

### El pendrive no arranca

Desactivá **Secure Boot** en la configuración UEFI (la pantalla de configuración del firmware, también llamada BIOS) antes de arrancar el pendrive, pero dejá **TPM 2.0** activado. El instalador no puede arrancar con Secure Boot activado. Volvés a [configurar Secure Boot](49-security.md#secure-boot) una vez que Omarchy está instalado. Mirá [Instalar Omarchy](02-getting-started.md).

### No puedo escribir la contraseña del disco al arrancar

Seguramente estás usando un teclado Bluetooth. La contraseña del disco no se puede escribir con uno al arrancar, igual que no podés usar un teclado Bluetooth para entrar al BIOS de una PC. Usá un teclado con cable o con un receptor de 2.4GHz. Mirá [Instalar Omarchy](02-getting-started.md).

### Windows desapareció del menú de arranque

Ejecutá `omarchy boot backend` para ver qué gestor de arranque tenés. Con `systemd-boot`, mantené apretado `Space` mientras arranca la computadora para que aparezca el menú, y si Windows no está en la lista, elegí Windows Boot Manager desde el menú de arranque propio de tu computadora. Con `limine`, ejecutá `limine-scan` para agregar Windows. Mirá [arranque dual](04-dual-boot-install.md#choosing-your-os-at-boot).

### Windows pide una clave de recuperación de BitLocker

Eso pasa cuando un Windows con BitLocker se arranca desde el menú de arranque de Omarchy. Arrancalo desde el menú de arranque propio de tu computadora. Mirá [arranque dual](04-dual-boot-install.md#turning-bitlocker-back-on).

### La configuración de Secure Boot falla o da un error

Mirá la [tabla de solución de problemas de Secure Boot](49-security.md#troubleshooting).

## Actualizaciones

### Una actualización me rompió el sistema

Volvé a la instantánea que se sacó justo antes de la actualización: mirá [instantáneas del sistema](48-system-snapshots.md). Si eso no lo arregla, ejecutá `omarchy debug`, elegí _Upload log_ y compartí el link en #omarchy-help en [Discord](https://omarchy.org/discord). Como último recurso, `omarchy reinstall` vuelve a poner todos los paquetes y configuraciones predeterminados, y pisa tus propios cambios de configuración. Mirá [volver a los valores predeterminados](44-dotfiles.md#resetting-to-the-defaults).

## Iniciar sesión

### Mi contraseña no anda para iniciar sesión o para sudo

Seguramente la escribiste mal diez veces y te bloquearon. El bloqueo se va solo a los dos minutos.

Si tenés otra cuenta de administrador, apretá `Ctrl + Alt + F2` para iniciar sesión con ella en una consola de texto y ejecutá `sudo faillock --reset --user <your-username>`. Si no, esperá a que se vaya el bloqueo antes de volver a intentar.

### Acepta mi contraseña, pero vuelvo a la pantalla de inicio de sesión

Un archivo de entorno de la sesión roto puede impedir que arranque el escritorio aunque la contraseña sea correcta. Conviene revisarlo sobre todo después de editar `~/.config/uwsm/env.d/`.

Apretá `Ctrl + Alt + F2`, iniciá sesión con tu usuario y contraseña de siempre, y mirá el registro de usuario del arranque actual:

```bash
journalctl --user -b -t uwsm_env-preloader --no-pager
```

Buscá un error que nombre uno de tus archivos de entorno, como `bad substitution`, justo antes de un mensaje que dice que no se encontró la marca de salida del entorno. Sacá ese archivo de `env.d` antes de volver a intentar iniciar sesión. Por ejemplo, si el error nombra `99-custom`:

```bash
mkdir -p ~/.config/uwsm/disabled
mv -i ~/.config/uwsm/env.d/99-custom ~/.config/uwsm/disabled/
```

UWSM, el administrador de sesión que arranca el escritorio, se saltea un archivo con un error de sintaxis, pero un error fatal que solo aparece mientras el archivo se ejecuta, como `bad substitution`, igual puede impedir que arranque el escritorio. Volver a una instantánea del sistema no arregla estos archivos, porque `/home` no vuelve atrás.

Cuando puedas entrar, corregí la copia guardada antes de volver a moverla a su lugar. `sh -n` detecta errores de sintaxis sin ejecutar el archivo, pero no puede detectar todos los errores que aparecen al cargarlo. Mantené una terminal que funcione abierta mientras probás los cambios.

### El escritorio no arranca, o la máquina tiene muy poca memoria para él

Tiny es Omarchy sin nada más que el administrador de ventanas. Tenés Hyprland con tus atajos y ventanas de verdad, una barrita de estado con los espacios de trabajo, el reloj y la batería, y un lanzador chico en `Super + Space` que abre apps y reinicia o apaga. La barra superior, los paneles, las notificaciones y las animaciones quedan apagados.

Te sirve en dos casos: como forma de volver a entrar cuando el escritorio completo no arranca, o para usar una máquina con muy poca memoria (una notebook de 2 GB, una Raspberry Pi) o una que tiene que darle toda su memoria a un solo trabajo, como un modelo local.

Para entrar por un arranque, cuando el escritorio está roto:

1. Hacé aparecer el menú de arranque mientras arranca la computadora. En systemd-boot, mantené apretado `Space`. En Limine, apretá cualquier tecla apenas aparece. (`omarchy boot backend` te dijo cuál tenés, cuando las cosas andaban; si no sabés, probá los dos.)
2. En systemd-boot, elegí _Tiny Omarchy_. En Limine, apretá `e` sobre la entrada de Omarchy y agregá `omarchy.tiny` al final de la línea de comandos del kernel.
3. Iniciá sesión, abrí una terminal y arreglá lo que está roto. El próximo arranque vuelve a ser el escritorio completo.

Para quedarte en Tiny hasta que digas lo contrario:

1. Abrí el menú del sistema (`Super + Escape`), mantené apretado `Ctrl`, y _Reiniciar_ pasa a ser _Reiniciar en Tiny_. O ejecutá `omarchy system tiny on`.
2. Para volver, ejecutá `omarchy system tiny off`, que reinicia en el escritorio completo.

`omarchy system tiny status` te dice en cuál estás y cuál va a ser el próximo arranque.

Algunas cosas funcionan distinto en Tiny, porque las partes que normalmente las hacen no están corriendo:

- Bloquear con `Super + Ctrl + L`, cerrar la tapa o suspender te saca a la pantalla de inicio de sesión. Nada se bloquea cuando la máquina queda inactiva, pero en una notebook la pantalla se apaga después de diez minutos sin escribir ni mover el puntero (desplazarse, hacer clic o tocar solos no cuentan), y cualquier tecla la vuelve a prender. Los videos y los juegos la mantienen prendida.
- No hay notificaciones.
- El Wi-Fi y el Bluetooth se configuran desde la terminal: `nmtui` para el Wi-Fi, y `omarchy bluetooth start` para prender el Bluetooth antes de usar `omarchy bluetooth`.
- Todo lo que mostraría un pedido de contraseña necesita `sudo` en una terminal.
- Los temas se cambian con `omarchy theme set`.

## Teclado y pantalla

### Dejaron de andar todos mis atajos con Super

En algunas notebooks ASUS ROG y TUF, `Fn + Super` es una combinación fácil de apretar sin darte cuenta que activa un bloqueo de la tecla Windows en el firmware (pensado para juegos, así no salís de uno sin querer). Nada en la pantalla te avisa que pasó. Mientras el bloqueo está activado, Super no manda nada, así que todos los atajos de Omarchy que usan Super dejan de andar y parece que se rompió Hyprland.

Apretá `Fn + Super` una vez antes de ponerte a revisar `~/.config/hypr/`, y si con eso Super no vuelve, apretalo de nuevo para no dejar el bloqueo activado. Esto no es el bloqueo de Fn, que solo cambia lo que hace la fila de teclas F.

### Algunas apps se ven gigantes en mi pantalla

Las apps GTK y X11 arrancan dibujadas para una pantalla 2x. Si usás una pantalla 1x, elegí 1x para ella en el panel de pantalla (`Super + Ctrl + D`), y después reiniciá cualquier app que se vea gigante. Mirá [monitores](34-monitors.md#when-some-apps-come-out-oversized).

En Spotify, podés usar `Ctrl + Minus` para achicar la interfaz (y `Ctrl + Plus` para agrandarla).

## Hardware

### ¿Anda todo mi hardware?

Ejecutá `omarchy rollcall` en una terminal. Revisa las cosas que suelen faltar en hardware nuevo o poco común, y dice pass, fail o skip para cada una, con el motivo:

| Revisión | Pasa cuando |
| --- | --- |
| `wifi` | El adaptador Wi-Fi tiene driver y NetworkManager lo puede usar |
| `bluetooth` | El controlador Bluetooth tiene driver y está prendido |
| `audio-output` | Los parlantes o los auriculares llegan al sistema de sonido |
| `audio-input` | El micrófono integrado también (notebooks) |
| `panel` | La pantalla integrada está conectada (notebooks) |
| `backlight` | Se puede ajustar el brillo de la pantalla integrada (notebooks) |
| `touchpad` | Se detecta el touchpad integrado (notebooks) |
| `graphics` | El escritorio lo dibuja la GPU, no la CPU |
| `battery` | Se pueden leer la carga y la salud de la batería |
| `services` | No falló ningún servicio del sistema |

El hardware que tu máquina no tiene se saltea, y lo mismo una radio que apagaste vos. El hardware que está pero no tiene un driver que funcione es una falla.

Nombrá las revisiones para correr solo algunas, como `omarchy rollcall wifi bluetooth`. No cambia nada y no pide contraseña.

El informe deja afuera todo lo personal, como nombres de redes, números de serie y tu nombre de usuario, así que lo podés pegar directo en un [issue de GitHub](https://github.com/omacom/omarchy/issues) o en #omarchy-help en Discord.

### El Wi-Fi, el Bluetooth, el audio o el touchpad dejaron de andar de la nada

Antes de reiniciar, probá reiniciar solo la parte que está fallando. _Actualizar > Hardware_ en el menú de Omarchy (`Super + Space`) tiene Wi-Fi, Bluetooth, Audio y Touchpad, y recargar uno de esos resuelve la mayoría de los casos de "hace cinco minutos andaba": unos auriculares Bluetooth que no se vuelven a conectar, un touchpad que dejó de responder después de suspender, un sonido que desapareció cuando desenchufaste un monitor.

### Mis parlantes externos no suenan

Seguramente porque no están configurados como salida principal. Hacé clic en el ícono del parlante a la derecha de la barra superior y se abre el panel de volumen, donde podés elegir el dispositivo de salida (y también mezclar el volumen de cada app).

### Los parlantes de mi notebook suenan raro

En algunas notebooks, Omarchy aplica solo un ajuste que corrige la respuesta en frecuencia de los parlantes integrados. `omarchy audio tuning status` te dice si hay uno activo en tu máquina, y `omarchy audio tuning off` lo apaga si preferís escuchar los parlantes sin procesar.

### La suspensión o la hibernación no andan bien

No todo el hardware duerme bien. Podés ocultar la suspensión con `omarchy toggle suspend` y sacar la hibernación con `omarchy hibernation remove`. Mirá [energía, suspensión e hibernación](37-system-sleep.md).

### La cámara de mi Mac con Intel no aparece

Su firmware se descarga una vez que la Mac estuvo conectada a internet. Mirá [la cámara FaceTime HD](05-mac-support.md#the-facetime-hd-camera).

## Apps

### No aparecen los pedidos de autorización de 1Password para el agente SSH o la CLI

Puede pasar por dos motivos:

1. La aceleración por hardware está desactivada. Para que aparezca el pedido de aprobación completo, tiene que estar activada la opción _Settings > Advanced > Use Hardware Acceleration_ en 1Password. Hay que reiniciar para que empiece a funcionar.
2. No abriste 1Password desde que arrancaste la máquina. Abrilo, y los pedidos aparecen.

![Los ajustes avanzados de 1Password con Use Hardware Acceleration marcado](images/troubleshooting-1password.webp)
