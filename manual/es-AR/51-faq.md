# Preguntas frecuentes

Respuestas cortas a las preguntas que la gente hace en sus primeras semanas, con un link al capítulo que tiene la historia completa. Si algo está roto, y no es que no sabés cómo hacerlo, mirá [Solución de problemas](50-troubleshooting.md).

## El primer día

### ¿Cómo abro el menú o una app?

Apretá `Super + Space`. Eso abre el menú de Omarchy, que también es el lanzador de apps: empezá a escribir el nombre de una app y apretá `Enter`. `Super + Alt + Space` muestra todas las apps en una grilla. Mirá [ventanas y espacios de trabajo](08-navigation.md).

### ¿Cómo cierro una ventana?

`Super + W`. Mirá [ventanas y espacios de trabajo](08-navigation.md) para moverlas, cambiarles el tamaño y todo lo demás.

### ¿Cómo veo todos los atajos de teclado?

`Super + K` muestra en pantalla todos los principales. Mirá [atajos de teclado](10-hotkeys.md) para la referencia completa.

### ¿Cómo instalo una app?

Elegí _Instalar > Paquete_ en el menú de Omarchy y escribí su nombre. Si no está, probá _Instalar > AUR_. Mirá [instalar y quitar software](17-other-packages.md).

### ¿Cómo me saco de encima todo el software extra?

Si no querés programas como Obsidian, LibreOffice o cualquiera de las otras cosas preinstaladas, los podés sacar muy fácil:

- **De a un paquete:** abrí _Eliminar > Paquete_ para ver todos los paquetes instalados. Marcá con `Tab` los que quieras sacar y borrá todo lo marcado con `Return`.
- **Web apps:** usá _Eliminar > Web app_ para sacar cualquiera de las web apps preinstaladas que no quieras.
- **Todo de una vez:** abrí _Eliminar > Preinstalados_ para barrer de una vez con todos los extras preinstalados (web apps, TUIs y aplicaciones opcionales). Los atajos de teclado que los abrían se van con ellos, así que te queda una hoja en blanco de atajos para llenar con los tuyos en _Configurar > Teclado > Atajos de teclado_.

### ¿Cómo deshago una actualización que salió mal?

Volvé a arrancar en la instantánea que sacó Omarchy antes de la actualización. Mirá [instantáneas del sistema](48-system-snapshots.md).

### ¿Cómo cambio mi contraseña?

_Actualizar > Contraseña_ en el menú de Omarchy cambia a la vez tu contraseña de inicio de sesión y la del disco. Mirá [seguridad](49-security.md#changing-your-passwords).

### ¿Cómo uso Omarchy al lado de Windows?

Mirá [arranque dual con Windows](04-dual-boot-install.md). Para correr Windows dentro de Omarchy, mirá [Windows en una máquina virtual](24-windows-vm.md).

## Teclado, reloj y región

### ¿Cómo cambio entre distribuciones de teclado?

Elegí las distribuciones que quieras en _Configurar > Teclado > Teclados_ en el menú de Omarchy, y después apretá `Super + I` para pasar de una a otra y `Super + Shift + I` para volver. Cuando tenés más de una, la barra superior muestra la distribución actual, y también podés hacer clic ahí para cambiarla. Mirá [Teclado, mouse y touchpad](35-keyboard-mouse-trackpad.md).

### ¿Cómo paso el reloj a formato de 12 horas?

Hacé clic derecho en el reloj de la barra superior para recorrer los formatos más comunes, incluidos los de 12 horas. También podés definir el formato directamente:

```
omarchy bar set omarchy.clock format "dddd h:mm AP"
```

Eso muestra Domingo 10:55 AM.

### ¿Cómo cambio mi zona horaria?

Abrí _Configurar > Región > Zona horaria_ en el menú de Omarchy y elegila de la lista. Si la zona horaria está bien pero el reloj se atrasó o se adelantó, _Actualizar > Hora_ reinicia la sincronización de la hora por vos.

## Red y discos

### ¿Cómo cambio el DNS, comparto el Wi-Fi o mido la velocidad de la conexión?

El DNS está en _Configurar > Red > DNS_, _Configurar > Red > Código QR_ muestra un código que un celular puede escanear para conectarse a tu Wi-Fi, y _Acciones > Medir velocidad > Velocidad de red_ mide tu conexión. Mirá [redes](36-networking.md).

### ¿Cómo veo qué tan rápido es mi disco?

_Acciones > Medir velocidad > Velocidad de disco_ mide en vivo la velocidad de lectura y escritura de tu disco, o usá `omarchy disk speedtest` desde la terminal.

## Impresoras y pantallas

### ¿Cómo agrego una impresora?

La impresión ya viene configurada y andando, pero las impresoras de la red no aparecen solas, así que cada una la agregás vos:

1. Abrí _Print Settings_ desde la grilla de apps (`Super + Alt + Space`).
2. Elegí _Add_ y dale un momento para buscar. Una impresora conectada por USB, y la mayoría de las impresoras de red, aparecen solas.
3. Si la tuya no está en la lista, elegí _Network Printer > Internet Printing Protocol (ipp)_ y escribí su dirección. Te la dice la pantallita de la impresora o su página web, y suele ser algo como `192.168.1.50` con la cola `ipp/print`.
4. Elegí _Forward_ y elegí un driver. Una impresora moderna anda mejor con el perfil sin driver _IPP Everywhere_, y una más viejita necesita el driver propio del modelo.

Hacé clic derecho en una impresora y elegí _Set as Default_ para que tus apps la usen primero, y _Properties_ para configurar el tamaño de papel, la impresión doble faz y la calidad.

Imprimir a un archivo PDF funciona sin ninguna impresora.

### ¿Cómo hago andar los parlantes y la webcam de mi Apple Studio Display?

Uno pensaría que todo funciona con solo enchufar el USB-C, pero lamentablemente no. La solución que encontré para que ande siempre es usar [el cable WJESOG DisplayPort + USB-A => USB-C](https://www.amazon.com/WJESOG-DisplayPort-Adapter-Converter-Thunderbolt/dp/B0BNX7MS6N/). Con eso, los parlantes y la webcam andan de maravilla.

El control de brillo para las pantallas de Apple (tanto la Studio como la XDR) viene incluido, con las teclas de brillo comunes del teclado. Mirá [monitores](34-monitors.md#apple-displays).

## Archivos

### ¿Cómo cambio dónde se guardan las capturas o las grabaciones de pantalla?

Las capturas de pantalla guardadas van a `~/Pictures/Screenshots` por defecto. Para usar otra carpeta, agregá esto a un archivo en `~/.config/uwsm/env.d/` (por ejemplo `~/.config/uwsm/env.d/capture`):

```
export OMASNAP_SCREENSHOT_DIR="$HOME/Pictures/Captures"
```

Para las grabaciones de pantalla podés hacer lo mismo con `OMARCHY_SCREENRECORD_DIR`.

Omasnap, la herramienta de capturas, crea solo su carpeta de capturas. La carpeta de grabaciones la tenés que crear vos, y después reiniciar Omarchy para que cualquiera de los dos cambios tome efecto.
