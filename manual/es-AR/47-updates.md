# Actualizaciones

Una sola opción del menú mantiene todo al día: _Actualizar > Omarchy_ en el menú de Omarchy (`Super + Space`), u `omarchy update` en la terminal. Actualiza Omarchy y todos los paquetes del sistema, y antes saca una [instantánea](48-system-snapshots.md), así que una mala actualización nunca está a más de un reinicio de poder deshacerse.

Cuando sale una versión nueva, aparece un ícono de flecha circular a la derecha del reloj. Hacé clic y arranca la actualización.

![El ícono de actualización al lado del reloj en la barra superior](images/update-available.webp)

### Qué hace una actualización

Omarchy en sí se instala como paquetes comunes de pacman (pacman es el administrador de paquetes de Arch) desde el [Repositorio de paquetes de Omarchy](https://github.com/omacom-io/omarchy-pkgs). Una actualización:

1. Saca una instantánea del sistema tal como está.
2. Instala [la última versión de Omarchy](https://github.com/omacom/omarchy/releases) y actualiza todos los paquetes del sistema desde el [Mirror de Arch de Omarchy](https://github.com/omacom-io/omarchy-mirror).
3. Corre las migraciones pendientes, los scriptcitos que ponen tu configuración al día con la versión nueva.
4. Actualiza los paquetes del [AUR](https://aur.archlinux.org/), si instalaste alguno.

### No actualices directo con pacman o yay

Si ya conocés Arch, capaz te tienta ejecutar `pacman -Syu` o `yay -Syu` por tu cuenta. Pero así te perdés la instantánea, las migraciones y las actualizaciones de configuración que Omarchy corre junto con los paquetes nuevos. Por eso Omarchy frena una actualización directa del sistema y te manda a usar `omarchy update`. (Si de verdad sabés lo que hacés, la protección te dice cómo saltearla para una sola transacción.)

### Deshacer una mala actualización

Si tenés un problema después de actualizar, volvé el sistema a la instantánea que se sacó justo antes. Elegí _Sistema > Instantáneas_ en el menú de Omarchy, o mantené apretado `Space` mientras arranca la máquina, y elegí la instantánea de antes de la actualización. En las instalaciones viejas que arrancan con Limine, apretá cualquier tecla cuando arranca Limine y elegí ahí la instantánea. Mirá [instantáneas del sistema](48-system-snapshots.md) para el procedimiento completo, incluido qué hacer cuando la máquina directamente no arranca.

Si lo que se rompió son tus archivos de configuración y no la actualización, mirá [volver a los valores predeterminados](44-dotfiles.md#resetting-to-the-defaults).

### Actualizaciones de firmware

Tus paquetes no son lo único que queda viejo. Muchas notebooks y periféricos distribuyen firmware de BIOS, SSD y docks a través del Linux Vendor Firmware Service, y _Actualizar > Firmware_ en el menú de Omarchy busca e instala lo que tu hardware tenga pendiente. La primera vez que lo usás instala `fwupd`. Mucho firmware solo se puede escribir durante un reinicio, así que no te sorprendas si te pide uno.

Cuando necesitás cambiar algo en el BIOS, mantené apretado `Alt` en el menú del sistema (`Super + Escape`) y _Reiniciar_ pasa a ser _Reiniciar a BIOS_, que reinicia directo en la configuración del firmware sin tener que embocar la tecla justa al arrancar. Desde la terminal, es `omarchy system firmware`.

### Cuatro canales

Un canal decide qué tan frescas son tus actualizaciones. La mayoría de la gente tendría que quedarse en stable.

| Canal | Qué recibís | Para quién es |
| --- | --- | --- |
| stable | Las [versiones oficiales](https://github.com/omacom/omarchy/releases/), más el [mirror estable de Arch de Omarchy](https://github.com/omacom-io/omarchy-mirror), que va un mes atrás de los últimos paquetes de Arch para detectar incompatibilidades nuevas antes de que te causen problemas | Todo el mundo. Las instalaciones nuevas arrancan acá (edge en Apple Silicon, donde podés elegir stable en _Actualizar > Canal_). |
| RC | La versión candidata de la próxima versión mayor, para la validación final | Quien quiera ayudar con los últimos retoques. Date una vuelta por #omarchy-release-candidates en el Discord. |
| edge | Las últimas compilaciones de desarrollo de Omarchy, y los últimos paquetes de Arch apenas salen | Gente con experiencia en Linux que sabe recuperar un sistema con problemas y quiere ayudar a encontrarlos temprano. |
| dev | Omarchy conectado directamente a una copia git del código fuente en `~/omarchy`, junto con los paquetes de edge | Usuarios de Linux con experiencia que trabajan directamente en Omarchy y se bancan que algo se rompa. |

Cambiá de canal con _Actualizar > Canal_ desde el menú de Omarchy, o con `omarchy channel set <stable|rc|edge|dev>` en la terminal, y `omarchy channel current` para ver en cuál estás.

### Cambiar de kernel

El kernel es el núcleo de Linux, la parte que habla con tu hardware. Omarchy arranca con su propio kernel, `linux-omarchy`, pero podés tener otros instalados al lado, como el kernel `linux` estándar de Arch o una versión experimental que estés probando.

Cuando hay más de uno, _Actualizar > Kernel_ en el menú de Omarchy los lista con una marca al lado del que arranca por defecto. Elegí otro, poné tu contraseña una vez y va a arrancar después del próximo reinicio. Los otros kernels siguen en el menú de arranque, así que igual podés elegir uno a mano si el nuevo predeterminado te da problemas.

En la terminal:

- `omarchy kernel` muestra el predeterminado actual.
- `omarchy kernel list` muestra lo que está instalado.
- `omarchy kernel set <kernel>` cambia de kernel.
