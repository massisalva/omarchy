# Energía, suspensión e hibernación

Este capítulo cubre cómo ahorra energía tu máquina: el perfil de energía con el que corre, la suspensión (dormir, con tu sesión guardada en memoria) y la hibernación (tu sesión guardada en el disco y la máquina apagada). La suspensión viene activada por defecto. La hibernación se configura con un comando. Si alguna de las dos se porta mal en tu hardware, la podés apagar.

### Perfiles de energía

Un perfil de energía equilibra rendimiento contra duración de la batería. En una notebook, Omarchy recuerda tu perfil por separado para cuando está enchufada y cuando anda con batería, y cambia entre los dos cuando la enchufás y desenchufás. De entrada, eso es rendimiento enchufada y equilibrado con batería.

La forma más rápida de cambiarlo es el panel de energía de la barra superior (`Super + Ctrl + P`), que lista los perfiles que ofrece tu máquina. En las notebooks compatibles también fija un límite de carga, con una carga única al 100 % para cuando viajás.

![El panel de energía con la carga y la salud de la batería, un día de historial de batería y los tres perfiles de energía](images/power-panel.webp)

Desde la terminal:

| Comando | Qué hace |
| --- | --- |
| `omarchy powerprofiles list` | Muestra los perfiles que ofrece tu máquina |
| `omarchy powerprofiles set autodetect power-saver` | Fija el perfil para el estado en el que estás ahora |
| `omarchy powerprofiles set battery power-saver` | Fija el perfil para un estado nombrándolo, sin desenchufar nada |

Lo que elijas es lo que vas a tener la próxima vez que estés en ese estado.

En una máquina con muy poca memoria, o en una que tiene que darle todo lo que tiene a un solo trabajo, podés correr Omarchy sin la barra superior, los paneles ni las animaciones. Mirá [Tiny](50-troubleshooting.md#the-desktop-wont-start-or-the-machine-has-too-little-memory-for-it).

### Activar o desactivar la suspensión

La suspensión está en el menú del sistema, en _Sistema_ dentro del menú de Omarchy o con `Super + Esc`. Cerrar la tapa de una notebook con batería también la suspende (mirá [monitores](34-monitors.md#extending-and-mirroring-laptop-displays) para ver qué hace la tapa cuando está enchufada).

Si la suspensión no anda bien siempre en tu máquina, ejecutá `omarchy toggle suspend` en la terminal para ocultar la opción del menú del sistema. El mismo comando la vuelve a mostrar.

### Activar o desactivar la hibernación

La hibernación no queda configurada hasta que la pedís:

1. Asegurate de tener lugar en el disco. La hibernación crea un volumen `/swap` en tu disco de arranque del tamaño de tu RAM, así que en una máquina de 32GB siempre vas a necesitar más de 32GB libres para él.
2. Ejecutá `omarchy hibernation setup` en la terminal.
3. Buscá la opción de hibernar en el menú del sistema (_Sistema_ o `Super + Esc`) y fijate si anda bien siempre en tu sistema.

Si no, sacala de nuevo con `omarchy hibernation remove`.

La hibernación funciona con los dos gestores de arranque (systemd-boot o Limine), pero no mientras [Secure Boot](49-security.md#secure-boot) está activado, y no está disponible en las Mac con Apple Silicon.

### NVIDIA DGX Spark y otras máquinas GB10

En las máquinas NVIDIA GB10, como la DGX Spark y la ASUS Ascent GX10, la suspensión y la hibernación vienen apagadas, igual que en el DGX OS de NVIDIA, porque todavía no se comprobó que la suspensión funcione en ese hardware. Ahí no aplican ni el interruptor de suspensión ni la configuración de hibernación.

Para volver a activarlas igual, borrá `/etc/systemd/sleep.conf.d/omarchy-sleep-disabled.conf` con `sudo rm`. Suspender vuelve a aparecer en el menú, y la hibernación se puede configurar como en las demás máquinas. Ejecutar `sudo omarchy apply hardware --install-user "$USER"` vuelve a poner el archivo.
