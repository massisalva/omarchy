# Instalación con arranque dual

Podés instalar Omarchy en una sola partición junto a Windows u otras instalaciones.

Este método de instalación también cifra la partición con LUKS, así que en la práctica no cambia nada respecto del disco completo; solo necesita espacio libre en el disco.

## Hacer lugar en Windows

Para instalar junto a Windows, escribí `disk management` en el menú Inicio y elegí la opción **Create and format hard disk partitions**.

 ![dual-boot-1](images/dual-boot-1.webp)

Si Windows usa BitLocker, primero [desactivalo](#bitlocker). Después hacé clic derecho en la partición y elegí **Shrink Volume**.

![dual-boot-2](images/dual-boot-2.webp)

 Escribí cuánto querés achicar el volumen. Tené en cuenta que ese va a ser el tamaño de tu futura instalación de Omarchy, partición de arranque incluida.

 ![dual-boot-3](images/dual-boot-3.webp)

Cuando termines, deberías ver algo así, donde la sección de 50 GB es donde vamos a instalar Omarchy en este ejemplo.

 ![dual-boot-4](images/dual-boot-4.webp)

## Instalar Omarchy

La instalación de Omarchy es prácticamente igual a la normal. Después de elegir el disco, te va a aparecer la opción **Free space install**. Elegila para no borrar el disco entero.

 ![dual-boot-5](images/dual-boot-5.webp)

Confirmá que todo esté bien y esperá a que termine la instalación como siempre.
 ![dual-boot-6](images/dual-boot-6.webp)

## Elegir el sistema al arrancar

Ejecutá `omarchy-boot-backend` para ver qué menú de arranque tenés:

- **`systemd-boot`:** Windows aparece solo en el menú. Si el menú no aparece, mantené apretado `Space` mientras arranca la computadora. Si Windows no está en la lista, elegí Windows Boot Manager desde el menú de arranque propio de tu computadora.
- **`limine`:** Ejecutá `limine-scan` para agregar Windows al menú. Apretá cualquier tecla apenas arranca Limine para abrir el menú.

## BitLocker

El instalador se frena si el disco todavía usa BitLocker. En Windows, desactivá BitLocker en todas las unidades de ese disco desde **Control Panel > BitLocker Drive Encryption**, o desactivá **Settings > Privacy & security > Device encryption**. Esperá a que termine de descifrar antes de achicar el volumen. Suspender BitLocker no alcanza.

 ![dual-boot-7](images/dual-boot-7.webp)

Si después volvés a activar BitLocker, arrancá Windows desde el menú de arranque propio de tu computadora y no desde el de Omarchy. Si lo arrancás desde el menú de Omarchy, Windows te pide su clave de recuperación de BitLocker. Y [suspendé BitLocker](48-security.md#windows-and-bitlocker) antes de configurar Secure Boot.

## Reinstalar Windows

Si esta computadora vino con Windows, su clave de producto está guardada en el firmware. Ejecutá `omarchy windows key` para verla, así podés volver a activar Windows si alguna vez lo reinstalás en esta máquina.
