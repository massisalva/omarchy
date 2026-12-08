# Instantáneas del sistema

Sacamos instantáneas automáticamente en cada actualización de Omarchy, pero si querés crear las tuyas, podés usar `omarchy-snapshot create`.

Cómo arrancás desde una instantánea y cómo la restaurás depende del gestor de arranque con el que arranca tu máquina. Las instalaciones UEFI nuevas usan systemd-boot; las instalaciones viejas, las máquinas con BIOS y las Mac con Intel usan Limine. `omarchy-boot-backend` te dice cuál tenés. Una instalación vieja pasa a systemd-boot cuando ejecutás _Configurar > Seguridad > Arranque seguro_ (mirá [Secure Boot](48-security.md#secure-boot)). Ese cambio no se puede deshacer y borra las instantáneas sacadas antes, así que antes asegurate de no necesitar ninguna.

## Con systemd-boot

Elegí _Sistema > Instantáneas_ en el menú de Omarchy y elegí la instantánea desde la que querés arrancar. La máquina se reinicia en ella una vez. O mantené apretada la barra espaciadora mientras arranca la máquina para ver el menú de arranque, donde están todas las instantáneas, la más nueva primero, con su versión de Omarchy y su fecha.

Una instantánea arranca con una capa temporal encima, así que la podés usar como siempre, pero todo lo que cambies se pierde en el próximo reinicio. Para quedártela, convertila en tu sistema: hacé clic en la notificación que aparece cuando iniciás sesión, elegí _Sistema > Instantáneas > Restaurar_ o ejecutá `omarchy-snapshot restore`. La restauración se hace mientras la máquina se reinicia. El sistema como estaba antes queda en el menú de arranque como _Antes de restaurar_, y `omarchy-snapshot restore backup` lo vuelve a poner.

Desde la terminal:

- `omarchy-snapshot list` lista las instantáneas desde las que podés arrancar;
- `omarchy-snapshot boot 12` reinicia una vez en la instantánea 12;
- `omarchy-snapshot restore 12` convierte la instantánea 12 en el sistema en el próximo reinicio, y `omarchy-snapshot restore --cancel` se arrepiente antes de ese reinicio.

## Con Limine

Para arrancar desde una instantánea y restaurarla, la elegís en el gestor de arranque Limine. El menú de arranque viene oculto, así que apretá cualquier tecla apenas arranca Limine para que aparezca.

En esa pantalla, elegí la instantánea desde la que querés arrancar según la fecha y la versión. La versión de Omarchy del momento de la instantánea se ve en la esquina de abajo a la izquierda.

 ![snapshots-bootloader](images/snapshots-bootloader.webp)

Una vez adentro, aparece una notificación que te avisa que estás en una instantánea de arranque y, si le hacés clic, arranca la restauración. Si no, también podés usar `omarchy-snapshot restore`.

 ![snapshots-restore](images/snapshots-restore.webp)

## Qué cubre una restauración

Una restauración trae de vuelta tu sistema de archivos raíz, pero no tu `/home`. Así que sirve para deshacer una actualización del sistema que salió mal, pero no para recuperar archivos personales perdidos.

Eso también significa que tu carpeta `~/.config` queda tal cual. Así que si volvés a una versión anterior de una biblioteca o aplicación que guarda la configuración en un formato nuevo, lo vas a tener que resolver a mano.

Lo mismo pasa con el registro que lleva Omarchy de las migraciones que ya corrieron: vive en tu carpeta personal, así que sobrevive a la restauración. Las migraciones que corrieron después de sacar la instantánea siguen marcadas como hechas, aunque los cambios que hicieron en el sistema de archivos raíz se hayan deshecho, y el próximo `omarchy update` no las vuelve a correr. Así que si actualizás de nuevo después de restaurar y sigue faltando algo que había configurado una actualización anterior, lo más probable es que sea por eso.
