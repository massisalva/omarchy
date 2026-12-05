# Soporte para Mac

## Omarchy para Apple Silicon

Omarchy para Apple Silicon es una solución oficial de Omacom, que salió por primera vez con Omarchy 4.5. Se instala al lado de macOS, y elegís entre los dos cuando arranca tu Mac.

¿Te llegó un aviso sobre Omarchy Mac? Andá a [Si venís de Omarchy Mac](#coming-from-omarchy-mac).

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

Se instala desde macOS. Instalá el Omarchy Installer con [Homebrew](https://brew.sh):

```sh
brew install omacom/mac/omarchy
```

O bajá el Omarchy Installer desde [omarchy.org](https://omarchy.org/#install) y abrilo.

El instalador revisa tu Mac, te muestra el plan y le hace lugar a Omarchy achicando la partición de macOS. macOS queda en el disco y no hace falta ningún pendrive. Cuando termina la primera etapa, te guía para terminar la configuración en la Recuperación de macOS: apagá la Mac, mantené apretado el botón de encendido hasta que aparezca "Cargando opciones de arranque", elegí Omarchy y seguí los pasos.

En el primer arranque, Omarchy te pide una contraseña que cifra su disco. No hay clave de recuperación: si te olvidás la contraseña, tus archivos de Omarchy no se pueden recuperar.

Para pasar después de Omarchy a macOS o al revés, apagá la Mac, mantené apretado el botón de encendido hasta que aparezcan las opciones de arranque y elegí uno.

### Si venís de Omarchy Mac

Omarchy Mac ahora es parte de Omarchy para Apple Silicon, y todas las Mac que lo corrían están soportadas. Tu instalación actual sigue andando, y sus paquetes del sistema se siguen actualizando, pero ya no recibe actualizaciones de Omarchy. No hay fecha límite ni actualización en el lugar: hacés una copia de seguridad, sacás la instalación vieja, instalás de cero y restaurás. Los pasos 2 a 5 pasan en macOS, así que abrí esta página en el celular antes de reiniciar.

1. **Hacé la copia desde Omarchy, fuera de la Mac.** Sacar la instalación vieja la borra, y macOS no puede leer el disco de Omarchy. Copiá tu carpeta personal a un disco externo o a otra computadora, incluidas las claves SSH y GPG, los perfiles del navegador y el trabajo que no subiste. Guardá tu lista de paquetes con `pacman -Qqe > ~/packages.txt`. Hacé una copia de macOS también, porque sacar e instalar le cambian el tamaño al disco.
2. **Arrancá tu Mac en macOS.** Apagala, mantené apretado el botón de encendido hasta que aparezcan las opciones de arranque y elegí macOS.
3. **Instalá el Omarchy Installer** como se explica en [Instalación](#installing).
4. **Sacá la instalación vieja.** Abrí el Omarchy Installer y elegí Installation > Remove Omarchy. Te muestra lo que va a borrar y le devuelve el espacio a macOS. Si no reconoce tu instalación, se detiene sin tocar el disco. Pedí ayuda en [Discord](https://discord.gg/tXFUdasqhY) en vez de borrar particiones a mano, que puede borrar macOS.
5. **Instalá Omarchy para Apple Silicon** con el instalador.
6. **Restaurá tus archivos.** Traé tu configuración de a partes en vez de copiar todo `~/.config` encima de los valores nuevos, porque la configuración vieja los puede pisar.

### Para tener en cuenta

- En las MacBook con M1 y M2, se despiertan de la suspensión abriendo la tapa o apretando el botón de encendido.
- Omarchy para Apple Silicon tiene un canal stable como cualquier otra máquina con Omarchy. Se cambia en _Actualizar > Canal_ en el menú de Omarchy.
- Preguntas o problemas: consultá en nuestro [Discord](https://discord.gg/tXFUdasqhY).

El [README del instalador](https://github.com/omacom/omarchy-mac-installer#readme) explica los canales de versiones, cómo actualizar el instalador y cómo sacar Omarchy.

## Macs con Intel

En una prueba simple, logramos un 36 % más de rendimiento en una MacBook Pro de 2019 solo por instalar Omarchy.

 ![macbook-omarchy](images/macbook-omarchy.webp)

### Instalar Omarchy en una Mac

Por ahora, Omarchy solo se puede usar como **único** sistema operativo instalado. Durante la instalación se borra el disco y macOS ya no va a poder arrancar.

Igual, si querés, después lo podés restaurar con Recuperación por Internet.

Para esta parte, damos por hecho que ya leíste [Primeros pasos](02-getting-started.md) y tenés el pendrive listo. Si no, dale, hacelo ahora.

#### Desactivar el Arranque seguro

Hay que desactivar el Arranque seguro de Apple para poder arrancar desde el pendrive y también el sistema operativo. Para desactivarlo:

1. Apagá tu Mac
2. Prendela e _inmediatamente_ mantené apretado Command-R hasta que aparezca la pantalla de carga
3. Elegí tu usuario y escribí tu contraseña si te la pide
4. En la pantalla de recuperación, elegí **Utilidades > Utilidad de Seguridad de Arranque** en la barra de menús
5. Escribí tu contraseña cuando te la pida para autenticarte
6. Elegí «Sin seguridad» en las opciones de Arranque seguro
7. Elegí «Permitir el arranque desde medios externos o extraíbles» en las opciones de Arranque externo

#### Arrancar la instalación

1. Enchufá el pendrive
2. Reiniciá tu Mac e _inmediatamente_ mantené apretada la tecla Option hasta que aparezca una pantalla con los dispositivos de arranque
3. Elegí el dispositivo naranja EFI Boot
4. Seguí con la [instalación como siempre](02-getting-started.md)

El instalador detecta el hardware Mac y aplica solo las correcciones que hacen falta: los drivers y el firmware del Wi-Fi Broadcom, el driver de la cámara FaceTime HD en las máquinas con una Broadcom 1570 (su firmware se baja de Apple cuando la Mac está conectada, porque el instalador funciona sin conexión), el driver de teclado SPI en los modelos de MacBook que lo necesitan y un arreglo de suspensión del NVMe para esos mismos modelos.

### Limitaciones conocidas

La gente de la comunidad trabaja todo el tiempo en soluciones para estas cosas, así que si alguna te complica, sumate a #omarchy-on-other en nuestro [Discord](https://discord.gg/tXFUdasqhY) y fijate si hay formas nuevas de resolverlo.

#### Cámara FaceTime HD

El driver de la cámara cuelga la máquina si está cargado cuando la Mac hiberna, así que primero se descarga. No se puede descargar mientras una app tiene la cámara abierta, así que la hibernación se cancela con una notificación que nombra la app: cerrala y volvé a hibernar. Eso incluye la hibernación automática con la batería en nivel crítico, y la suspensión seguida de hibernación, que se rechaza antes de suspender. La suspensión común la rechaza el propio driver mientras la cámara está abierta, sin notificación.

El firmware de la cámara se baja de Apple, así que la cámara funciona recién cuando la Mac estuvo conectada. La descarga arranca al iniciar y se reintenta cada 15 minutos mientras el problema sea la red; si el archivo de Apple cambió, se detiene y espera una actualización de Omarchy. Si la cámara no aparece, `journalctl -u facetimehd-firmware-fetcher` dice por qué, `sudo systemctl restart facetimehd-firmware-fetcher` lo vuelve a intentar, y un reinicio carga el driver si la descarga terminó pero la cámara sigue sin aparecer.

#### Equipos con chip T1

El chip Apple T1 salió a fines de 2016 y se usó solo en los primeros modelos de MacBook Pro con Touch Bar.
- MacBook Pro de 13 pulgadas (2016, dos puertos Thunderbolt 3) – Modelo: A1706
- MacBook Pro de 13 pulgadas (2016, cuatro puertos Thunderbolt 3) – Modelo: A1708
- MacBook Pro de 15 pulgadas (2016) – Modelo: A1707

#### Problemas conocidos

- La Touch Bar no funciona
- El sonido no funciona

#### Equipos con chip T2

El chip de seguridad Apple T2 salió en 2017. Se dejó de usar con el paso a Apple silicon (chips de la serie M), a partir de 2020.

- iMac Pro (2017) – Modelo: A1862
- MacBook Pro de 13 pulgadas (2018, cuatro puertos Thunderbolt 3) – Modelo: A1989
- MacBook Pro de 15 pulgadas (2018) – Modelo: A1990
- MacBook Air (Retina, 13 pulgadas, 2018) – Modelo: A1932
- Mac mini (2018) – Modelo: A1998
- MacBook Pro de 13 pulgadas (2019, dos puertos Thunderbolt 3) – Modelo: A2159
- MacBook Pro de 13 pulgadas (2019, cuatro puertos Thunderbolt 3) – Modelo: A2178
- MacBook Pro de 15 pulgadas (2019) – Modelo: A1990
- iMac (Retina 5K, 27 pulgadas, 2020) – Modelo: A2115 (iMac20,1 e iMac20,2)
- MacBook Pro de 13 pulgadas (2020, dos puertos Thunderbolt 3) – Modelo: A2265
- MacBook Pro de 15 pulgadas (2020) – Modelo: A1990

En estos modelos, el instalador configura solo el kernel parcheado `linux-t2`, la configuración de audio T2, el firmware de Wi-Fi/Bluetooth Broadcom de Apple y el control de ventiladores con `t2fanrd`. La Touch Bar funciona con el soporte estilo Boot Camp que trae el kernel.

#### iMac Retina 5K (2017)

La iMac de 27 pulgadas de 2017 no tiene chip T2, así que el instalador la configura como las demás Mac con Intel.

- iMac (Retina 5K, 27 pulgadas, 2017) – Modelo: A1419

#### Problemas conocidos

- La pantalla no anda en su resolución nativa de 5120×2880: el panel son dos mosaicos, y el driver estándar prende solo uno
- El sonido no funciona
- El control de brillo no tiene efecto
- La suspensión cuelga la máquina; solo se recupera apagándola y prendiéndola

Un parche de la comunidad para este modelo arregla la pantalla, el sonido y el brillo: [omarchy-imac18-3](https://github.com/ahmadtv/omarchy-imac18-3).
