# Arranque dual con Windows

Podés instalar Omarchy al lado de Windows (u otro sistema operativo) en el mismo disco, y elegir entre los dos cuando arranca la computadora. Omarchy solo necesita espacio sin asignar, que se consigue achicando Windows. La parte de Omarchy queda cifrada exactamente igual que en una instalación de disco completo, con LUKS, el cifrado de disco estándar de Linux.

Son cuatro pasos en total:

1. Desactivá [BitLocker](#bitlocker) en Windows, si está activado.
2. [Hacé lugar](#making-space-on-windows) achicando la partición de Windows.
3. [Instalá Omarchy](#installing-omarchy) en el espacio libre.
4. [Elegí el sistema](#choosing-your-os-at-boot) al arrancar.

Antes de empezar, hacé una copia de seguridad de todo lo que no puedas perder. Cambiar el tamaño de las particiones es algo de rutina, pero sigue siendo una cirugía en tu disco.

## BitLocker

BitLocker es el cifrado de disco de Windows, y el instalador de Omarchy se frena si el disco todavía lo usa. Así que primero desactivalo:

1. En Windows, desactivá BitLocker en todas las unidades de ese disco desde **Control Panel > BitLocker Drive Encryption**, o desactivá **Settings > Privacy & security > Device encryption**.
2. Esperá a que termine de descifrar antes de achicar el volumen.

Suspender BitLocker no alcanza para esto. (Suspenderlo es lo que se hace antes de [configurar Secure Boot](49-security.md#windows-and-bitlocker), que es otra cosa).

![La configuración de Windows con el cifrado del dispositivo desactivado](images/dual-boot-7.webp)

## Hacer lugar en Windows

1. Escribí `disk management` en el menú Inicio y elegí la opción **Create and format hard disk partitions**.

![Buscando "disk management" en el menú Inicio de Windows](images/dual-boot-1.webp)

2. Hacé clic derecho en la partición de Windows y elegí **Shrink Volume**.

![Clic derecho en la partición C: del administrador de discos, eligiendo Shrink Volume](images/dual-boot-2.webp)

3. Escribí cuánto querés achicar el volumen. Ese va a ser el tamaño de tu futura instalación de Omarchy, partición de arranque incluida.

![El diálogo para achicar, con 51200 MB como cantidad a achicar](images/dual-boot-3.webp)

Cuando termines, deberías ver algo así, donde la sección de 50 GB es donde vamos a instalar Omarchy en este ejemplo.

![El administrador de discos mostrando 50 GB sin asignar después de la partición C:](images/dual-boot-4.webp)

## Instalar Omarchy

Arrancá desde el pendrive de Omarchy y seguí el instalador como en [Instalar Omarchy](02-getting-started.md). La única diferencia viene después de elegir el disco: te aparece la opción **Free space install**. Elegila para que el instalador no borre el disco entero.

![El instalador con "Free space install (alongside existing data)" elegido](images/dual-boot-5.webp)

Confirmá que todo esté bien y esperá a que termine la instalación como siempre.

![El instalador pidiendo confirmar la instalación de Omarchy en los 50 GB libres](images/dual-boot-6.webp)

## Elegir el sistema al arrancar

Cómo elegís entre Omarchy y Windows depende de tu gestor de arranque, el programita que arranca el sistema operativo. Ejecutá `omarchy boot backend` para ver cuál tenés:

| Si muestra | Cómo llegar a Windows |
| --- | --- |
| `systemd-boot` | Windows aparece solo en el menú de arranque. Si el menú no aparece, mantené apretado `Space` mientras arranca la computadora. Si Windows no está en la lista, elegí Windows Boot Manager desde el menú de arranque propio de tu computadora. |
| `limine` | Ejecutá `limine-scan` para agregar Windows al menú. Apretá cualquier tecla apenas arranca Limine para abrir el menú. |

## Volver a activar BitLocker

Si después volvés a activar BitLocker, arrancá Windows desde el menú de arranque propio de tu computadora y no desde el de Omarchy. Si lo arrancás desde el menú de Omarchy, Windows te pide su clave de recuperación de BitLocker.

Y si después configurás Secure Boot, antes [suspendé BitLocker](49-security.md#windows-and-bitlocker).

## Reinstalar Windows

Si esta computadora vino con Windows, su clave de producto está guardada en el firmware. Ejecutá `omarchy windows key` para verla, así podés volver a activar Windows si alguna vez lo reinstalás en esta máquina.
