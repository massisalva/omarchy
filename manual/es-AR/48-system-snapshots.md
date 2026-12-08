# Instantáneas del sistema

Una instantánea es una copia guardada de tu sistema desde la que podés volver a arrancar cuando algo se rompe. Omarchy saca una automáticamente antes de cada actualización, así que una mala actualización nunca está a más de un reinicio de poder deshacerse. Podés sacar las tuyas cuando quieras con `omarchy snapshot create`.

Una instantánea cubre el sistema, no tus propios archivos. Trae de vuelta el sistema de archivos raíz, que es donde viven el sistema operativo y sus paquetes, pero no `/home`. Así que sirve para arreglar una actualización del sistema que salió mal, y no para recuperar archivos personales perdidos. Para eso necesitás una copia de seguridad propia: mirá [las instantáneas no son copias de seguridad](#snapshots-are-not-backups).

## ¿Qué gestor de arranque tenés?

El gestor de arranque es el programita que arranca Omarchy cuando se prende la máquina, y también es donde aparecen las instantáneas al arrancar. Omarchy usa uno de dos, y los pasos cambian. Ejecutá `omarchy boot backend` para ver cuál tenés:

| Si muestra | Tenés | Lo vas a encontrar en |
| --- | --- | --- |
| `systemd-boot` | systemd-boot | Las instalaciones UEFI nuevas |
| `limine` | Limine | Las instalaciones viejas, las máquinas con BIOS y las Mac con Intel |

## Con systemd-boot

1. **Arrancá la instantánea.** Elegí _Sistema > Instantáneas_ en el menú de Omarchy (`Super + Space`) y elegí la instantánea desde la que querés arrancar. La máquina se reinicia en ella una vez. Si el sistema no llega a arrancar lo suficiente para eso, mantené apretado `Space` mientras arranca la máquina para ver el menú de arranque, donde están todas las instantáneas, la más nueva primero, con su versión de Omarchy y su fecha.
2. **Probala.** Una instantánea arranca con una capa temporal encima, así que la podés usar como siempre, pero todo lo que cambies se pierde en el próximo reinicio.
3. **Convertila en tu sistema.** Hacé clic en la notificación que aparece cuando iniciás sesión, elegí _Sistema > Instantáneas > Restaurar_ o ejecutá `omarchy snapshot restore`. La restauración se hace mientras la máquina se reinicia.

El sistema como estaba antes de restaurar queda en el menú de arranque como _Antes de restaurar_, y `omarchy snapshot restore backup` lo vuelve a poner.

Desde la terminal:

| Comando | Qué hace |
| --- | --- |
| `omarchy snapshot list` | Lista las instantáneas desde las que podés arrancar |
| `omarchy snapshot boot 12` | Reinicia una vez en la instantánea 12 |
| `omarchy snapshot restore 12` | Convierte la instantánea 12 en el sistema en el próximo reinicio |
| `omarchy snapshot restore --cancel` | Te arrepentís antes de ese reinicio |

## Con Limine

1. **Abrí el menú de arranque.** Viene oculto, así que apretá cualquier tecla apenas arranca Limine para que aparezca.
2. **Arrancá la instantánea.** Elegí la instantánea desde la que querés arrancar según la fecha y la versión. La versión de Omarchy del momento de la instantánea se ve en la esquina de abajo a la izquierda.

![El menú de arranque de Limine con una lista de instantáneas con fecha debajo de Omarchy](images/snapshots-bootloader.webp)

3. **Convertila en tu sistema.** Una vez que iniciaste sesión, aparece una notificación que te avisa que estás en una instantánea de arranque. Hacé clic para arrancar la restauración, o ejecutá `omarchy snapshot restore`.

![Una notificación que avisa que estás en una instantánea y que tenés que restaurarla antes de reiniciar](images/snapshots-restore.webp)

Una instalación con Limine pasa a systemd-boot cuando ejecutás _Configurar > Seguridad > Arranque seguro_ (mirá [Secure Boot](49-security.md#secure-boot)). Ese cambio no se puede deshacer y borra las instantáneas sacadas antes, así que antes asegurate de no necesitar ninguna.

## Lo que una restauración no toca

Como `/home` no vuelve atrás, hay dos cosas que te pueden sorprender después de restaurar:

- **Tu carpeta `~/.config` queda tal cual.** Si volvés a una versión anterior de una biblioteca o aplicación que guarda la configuración en un formato nuevo, lo vas a tener que resolver a mano.
- **También se conserva el registro que lleva Omarchy de las migraciones que ya corrieron.** Vive en tu carpeta personal, así que las migraciones que corrieron después de sacar la instantánea siguen marcadas como hechas, aunque los cambios que hicieron en el sistema de archivos raíz se hayan deshecho, y el próximo `omarchy update` no las vuelve a correr. Así que si actualizás de nuevo después de restaurar y sigue faltando algo que había configurado una actualización anterior, lo más probable es que sea por eso.

## Las instantáneas no son copias de seguridad

Las instantáneas protegen el sistema, no tu trabajo. No incluyen tu carpeta personal y viven en el mismo disco que todo lo demás, así que no pueden traer de vuelta un archivo que borraste, y desaparecen si se muere el disco o te roban la notebook. Omarchy no hace copias de seguridad de tus archivos por vos. Tenés que elegir una forma y configurarla.

Lo que vale la pena guardar está todo en tu carpeta personal: tus documentos, fotos y proyectos, tus ajustes en `~/.config` y tus claves en `~/.ssh`. Tres formas fáciles de tener una segunda copia:

- **Sincronizar con la nube.** Instalá Dropbox con _Instalar > Servicio > Dropbox_ y guardá tus documentos en su carpeta. Mirá [apps y servicios comerciales](22-commercial-apps-services.md).
- **Copiar a un disco externo.** Enchufalo y fijate dónde aparece en Archivos. Si se monta en `/run/media/$USER/Backup`, ejecutá `rsync -a ~/ "/run/media/$USER/Backup/home/"`. Las veces siguientes copia los archivos que cambiaron y conserva los que borraste de la notebook. Usá un disco cifrado si copiás archivos sensibles como las claves SSH.
- **Copiar a otra máquina.** El mismo `rsync` funciona por SSH: `rsync -a ~/Work/ nas:Work/`. Para una carpeta que querés espejar todo el tiempo mientras trabajás, mirá `rsw` en [funciones de shell](28-shell-functions.md).

El código está más seguro subido a un remoto de git. Para saber qué archivos de configuración son tuyos para guardar, mirá [dotfiles](44-dotfiles.md).

Elijas lo que elijas, una copia de seguridad que va en la misma mochila que la notebook cubre solo la mitad de lo que puede salir mal.
