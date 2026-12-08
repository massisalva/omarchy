# Soporte para Mac

Omarchy funciona en los dos tipos de Mac, pero las dos instalaciones tienen poco en común:

- **[Mac con Apple Silicon](#omarchy-for-apple-silicon)** (M1, M2, M3 y la MacBook Neo): se instala desde macOS, y Omarchy vive al lado de macOS.
- **[Mac con Intel](#intel-macs)**: se instala desde un pendrive como en una PC, y Omarchy reemplaza a macOS.

¿Te llegó un aviso sobre Omarchy Mac? Andá a [Si venís de Omarchy Mac](#coming-from-omarchy-mac).

## Omarchy para Apple Silicon

Omarchy para Apple Silicon es una solución oficial de Omacom. Se instala al lado de macOS, y elegís entre los dos cuando arranca tu Mac.

Funciona en estas Mac:

| Mac | Chips |
| --- | --- |
| MacBook Air | M1, M2, M3 |
| MacBook Pro | M1, M1 Pro, M1 Max, M2, M2 Pro, M2 Max, M3, M3 Pro, M3 Max |
| MacBook Neo | A18 Pro |
| Mac mini | M1, M2, M2 Pro |
| Mac Studio | M1 Max, M1 Ultra, M2 Max, M2 Ultra |
| iMac | M1, M3 |
| Mac Pro | M2 Ultra |

Las Mac con M4 o más nuevas todavía no están soportadas. El soporte para M4 se está probando en el canal edge y es lo que viene. El instalador revisa tu Mac antes de cambiar nada.

En cualquier Mac con Apple Silicon, M4 y más nuevas incluidas, podés correr Omarchy en una máquina virtual con [Try Omarchy](https://github.com/omacom/try-omarchy).

### Qué necesitás

- macOS 15 Sequoia o posterior, y una cuenta de administrador
- Espacio libre en el disco para Omarchy. El instalador sugiere un tamaño y te deja cambiarlo.
- Una copia de seguridad de tu Mac, corriente y conexión a internet. La instalación descarga varios gigas.

### Instalación

Se instala desde macOS. macOS queda en el disco y no hace falta ningún pendrive.

1. Conseguí el Omarchy Installer. Podés instalarlo con [Homebrew](https://brew.sh):

   ```sh
   brew install omacom/mac/omarchy
   ```

   O bajalo desde [omarchy.org](https://omarchy.org/#install) y abrilo.

2. Ejecutá el instalador. Revisa tu Mac, te muestra el plan y le hace lugar a Omarchy achicando la partición de macOS.
3. Cuando termina la primera etapa, terminá la configuración en la Recuperación de macOS, como te va guiando el instalador: apagá la Mac, mantené apretado el botón de encendido hasta que aparezca "Cargando opciones de arranque", elegí Omarchy y seguí los pasos.
4. En el primer arranque, elegí la contraseña que cifra el disco de Omarchy. No hay clave de recuperación: si te olvidás la contraseña, tus archivos de Omarchy no se pueden recuperar.

### Pasar de Omarchy a macOS y al revés

Apagá la Mac, mantené apretado el botón de encendido hasta que aparezcan las opciones de arranque y elegí uno.

### Para tener en cuenta

- En las MacBook con M1 y M2, se despiertan de la suspensión abriendo la tapa o apretando el botón de encendido.
- Las instalaciones nuevas arrancan en el [canal](47-updates.md#four-channels) edge. Hay un canal stable como en cualquier otra máquina con Omarchy: se cambia en _Actualizar > Canal_ en el menú de Omarchy.
- La hibernación y Secure Boot no están disponibles en las Mac con Apple Silicon.
- Preguntas o problemas: consultá en el [Discord](https://discord.gg/tXFUdasqhY).

El [README del instalador](https://github.com/omacom/omarchy-mac-installer#readme) explica los canales de versiones, cómo actualizar el instalador y cómo sacar Omarchy.

## Macs con Intel

En una prueba simple, una MacBook Pro de 2019 ganó un 36 % de rendimiento solo por instalar Omarchy.

![La misma batería de pruebas terminando en 396 segundos en macOS y en 253 segundos en Omarchy](images/macbook-omarchy.webp)

En una Mac con Intel, Omarchy tiene que ser el **único** sistema operativo instalado. Durante la instalación se borra el disco y macOS ya no va a poder arrancar. Igual, si querés, después lo podés restaurar con Recuperación por Internet.

### Instalar en una Mac con Intel

Primero leé [Instalar Omarchy](02-getting-started.md) y tené listo el pendrive con la ISO x86. Después hay dos partes propias de la Mac: dejar que arranque desde USB y arrancar desde el pendrive.

#### 1. Desactivar el Arranque seguro

Hay que desactivar el Arranque seguro de Apple para poder arrancar tanto desde el pendrive como Omarchy mismo:

1. Apagá tu Mac.
2. Prendela e _inmediatamente_ mantené apretado `Cmd + R` hasta que aparezca la pantalla de carga.
3. Elegí tu usuario y escribí tu contraseña si te la pide.
4. En la pantalla de recuperación, elegí _Utilidades > Utilidad de Seguridad de Arranque_ en la barra de menús.
5. Escribí tu contraseña cuando te la pida para autenticarte.
6. Elegí **Sin seguridad** en las opciones de Arranque seguro.
7. Elegí **Permitir el arranque desde medios externos o extraíbles** en las opciones de Arranque externo.

#### 2. Arrancar la instalación

1. Enchufá el pendrive.
2. Reiniciá tu Mac e _inmediatamente_ mantené apretada la tecla `Option` hasta que aparezca una pantalla con los dispositivos de arranque.
3. Elegí el dispositivo naranja EFI Boot.
4. Seguí con la [instalación como siempre](02-getting-started.md).

El instalador detecta el hardware Mac y aplica solo las correcciones que hacen falta:

- Los drivers y el firmware del Wi-Fi Broadcom.
- El driver de la cámara FaceTime HD en las máquinas con una Broadcom 1570. Su firmware se baja de Apple cuando la Mac está conectada, porque el instalador funciona sin conexión.
- El driver de teclado SPI en los modelos de MacBook que lo necesitan, y un arreglo de suspensión del NVMe para esos mismos modelos.

### Qué Mac con Intel funcionan, y qué tan bien

Lo que funciona depende sobre todo de qué chip de seguridad de Apple tiene la Mac.

| Mac | Modelo | Chip | Qué esperar |
| --- | --- | --- | --- |
| MacBook Pro de 13 pulgadas (2016, dos puertos Thunderbolt 3) | A1706 | T1 | La Touch Bar y el sonido no funcionan |
| MacBook Pro de 13 pulgadas (2016, cuatro puertos Thunderbolt 3) | A1708 | T1 | La Touch Bar y el sonido no funcionan |
| MacBook Pro de 15 pulgadas (2016) | A1707 | T1 | La Touch Bar y el sonido no funcionan |
| iMac (Retina 5K, 27 pulgadas, 2017) | A1419 | Ninguno | Mirá [más abajo](#imac-retina-5k-2017) |
| iMac Pro (2017) | A1862 | T2 | Se configura sola |
| MacBook Pro de 13 pulgadas (2018, cuatro puertos Thunderbolt 3) | A1989 | T2 | Se configura sola |
| MacBook Pro de 15 pulgadas (2018) | A1990 | T2 | Se configura sola |
| MacBook Air (Retina, 13 pulgadas, 2018) | A1932 | T2 | Se configura sola |
| Mac mini (2018) | A1998 | T2 | Se configura sola |
| MacBook Pro de 13 pulgadas (2019, dos puertos Thunderbolt 3) | A2159 | T2 | Se configura sola |
| MacBook Pro de 13 pulgadas (2019, cuatro puertos Thunderbolt 3) | A2178 | T2 | Se configura sola |
| MacBook Pro de 15 pulgadas (2019) | A1990 | T2 | Se configura sola |
| iMac (Retina 5K, 27 pulgadas, 2020) | A2115 (iMac20,1 e iMac20,2) | T2 | Se configura sola |
| MacBook Pro de 13 pulgadas (2020, dos puertos Thunderbolt 3) | A2265 | T2 | Se configura sola |
| MacBook Pro de 15 pulgadas (2020) | A1990 | T2 | Se configura sola |

El chip T1 se usó solo en los primeros modelos de MacBook Pro con Touch Bar, de fines de 2016. El chip T2 vino después, en 2017, y duró hasta el paso a Apple Silicon en 2020.

En los modelos con T2, el instalador configura solo el kernel parcheado `linux-t2`, la configuración de audio T2, el firmware de Wi-Fi/Bluetooth Broadcom de Apple y el control de ventiladores con `t2fanrd`. La Touch Bar funciona con el soporte estilo Boot Camp que trae el kernel.

La gente de la comunidad trabaja todo el tiempo en lo que todavía falta, así que si algo te complica, sumate a #omarchy-on-other en el [Discord](https://discord.gg/tXFUdasqhY) y fijate si hay un arreglo al día.

#### iMac Retina 5K (2017)

La iMac de 27 pulgadas de 2017 no tiene chip T2, así que el instalador la configura como las demás Mac con Intel. Tiene estos problemas conocidos:

- La pantalla no anda en su resolución nativa de 5120×2880: el panel son dos mosaicos, y el driver estándar prende solo uno.
- El sonido no funciona.
- El control de brillo no tiene efecto.
- La suspensión cuelga la máquina, y solo se recupera apagándola y prendiéndola.

Un parche de la comunidad para este modelo arregla la pantalla, el sonido y el brillo: [omarchy-imac18-3](https://github.com/ahmadtv/omarchy-imac18-3).

### La cámara FaceTime HD

Dos cosas para saber sobre la cámara integrada de las Mac con Intel:

**Funciona recién cuando la Mac estuvo conectada.** El firmware de la cámara se baja de Apple. La descarga arranca al iniciar y se reintenta cada 15 minutos mientras el problema sea la red; si el archivo de Apple cambió, se detiene y espera una actualización de Omarchy. Si la cámara no aparece:

| Comando | Qué hace |
| --- | --- |
| `journalctl -u facetimehd-firmware-fetcher` | Dice por qué falló la descarga |
| `sudo systemctl restart facetimehd-firmware-fetcher` | Vuelve a intentar la descarga |

Si la descarga terminó pero la cámara sigue sin aparecer, reiniciá para que se cargue el driver.

**Cerrá las apps de cámara antes de hibernar.** El driver de la cámara cuelga la máquina si está cargado cuando la Mac hiberna, así que Omarchy primero lo descarga, y no se puede descargar mientras una app tiene la cámara abierta. En ese caso la hibernación se cancela con una notificación que nombra la app: cerrala y volvé a hibernar. Eso incluye la hibernación automática con la batería en nivel crítico, y la suspensión seguida de hibernación, que se rechaza antes de suspender. La suspensión común la rechaza el propio driver mientras la cámara está abierta, sin notificación.

## Si venís de Omarchy Mac

Omarchy Mac, el Omarchy anterior para las Mac con Apple Silicon, ahora es parte de Omarchy para Apple Silicon, y todas las Mac que lo corrían están soportadas. Tu instalación actual sigue andando, y sus paquetes del sistema se siguen actualizando, pero ya no recibe actualizaciones de Omarchy.

No hay fecha límite ni actualización en el lugar: hacés una copia de seguridad, sacás la instalación vieja, instalás de cero y restaurás. Los pasos 2 a 5 pasan en macOS, así que abrí esta página en el celular antes de reiniciar.

1. **Hacé la copia desde Omarchy, fuera de la Mac.** Sacar la instalación vieja la borra, y macOS no puede leer el disco de Omarchy. Copiá tu carpeta personal a un disco externo o a otra computadora, incluidas las claves SSH y GPG, los perfiles del navegador y el trabajo que no subiste. Guardá tu lista de paquetes con `pacman -Qqe > ~/packages.txt`. Hacé una copia de macOS también, porque sacar e instalar le cambian el tamaño al disco.
2. **Arrancá tu Mac en macOS.** Apagala, mantené apretado el botón de encendido hasta que aparezcan las opciones de arranque y elegí macOS.
3. **Instalá el Omarchy Installer** como se explica en [Instalación](#installing).
4. **Sacá la instalación vieja.** Abrí el Omarchy Installer y elegí _Installation > Remove Omarchy_. Te muestra lo que va a borrar y le devuelve el espacio a macOS. Si no reconoce tu instalación, se detiene sin tocar el disco. Pedí ayuda en [Discord](https://discord.gg/tXFUdasqhY) en vez de borrar particiones a mano, que puede borrar macOS.
5. **Instalá Omarchy para Apple Silicon** con el instalador.
6. **Restaurá tus archivos.** Traé tu configuración de a partes en vez de copiar todo `~/.config` encima de los valores nuevos, porque la configuración vieja los puede pisar.
