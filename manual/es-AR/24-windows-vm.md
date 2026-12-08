# Máquina virtual de Windows

Cuando hay un programa de Windows que sí o sí necesitás, como Microsoft Office, podés correr Windows 11 en una máquina virtual (VM) directamente en tu escritorio de Omarchy. Está pensada para aplicaciones comunes: no tiene acceso directo a la GPU, así que no sirve para jugar ni para editar video. Está disponible en máquinas x86_64 y aarch64 (en aarch64 instala Windows 11 para Arm, también en las Mac con Apple Silicon que corren Omarchy).

## Instalar

Antes de empezar, revisá dos cosas:

- **Virtualización.** Tu máquina necesita KVM, la virtualización que trae Linux, y la mayoría la soporta. En x86_64 a veces está desactivada en el BIOS; en aarch64 Linux tiene que arrancar con acceso al modo hipervisor (EL2). El instalador te avisa si KVM no está disponible.
- **Espacio en disco.** Necesitás lo que le des a Windows, más unos 10GB para la imagen en sí.

Después:

1. Elegí _Instalar > Windows_ en el menú de Omarchy (`Super + Space`).
2. Respondé cuánta RAM, cuántos núcleos de CPU y cuánto disco darle (64GB o más es el mínimo razonable).
3. Elegí un usuario y una contraseña de Windows. Si los dejás vacíos, quedan `docker` / `admin`.
4. Esperá la descarga. 10-15 minutos es normal, y podés seguir el progreso en el navegador en `http://127.0.0.1:8006`. El navegador te pide el mismo usuario y contraseña antes de abrir la consola.

![Un escritorio de Windows con Outlook abierto, corriendo en una ventana de Omarchy](images/windows-vm.webp)

## Usarla

Una vez instalada, abrí _Windows_ desde el menú de Omarchy (`Super + Space`). Eso arranca la VM si todavía no está corriendo y te conecta a pantalla completa por RDP, el protocolo de escritorio remoto de Windows. Dale 15-30 segundos si arranca en frío.

La sesión lleva sonido, tu micrófono y un portapapeles compartido, así que copiar texto entre Linux y Windows funciona sin más. La resolución sigue el tamaño de tu ventana, y Omarchy le pasa tu escala de pantalla, así que no se ve todo borroso en una pantalla HiDPI.

Cuando cerrás la ventana, la VM se apaga sola. Si preferís dejarla corriendo, por ejemplo porque tenés algo trabajando adentro, abrila con `omarchy windows vm launch --keep-alive`.

El resto de los controles están en el mismo comando:

```bash
omarchy windows vm status    # is it running?
omarchy windows vm stop      # shut it down
omarchy windows vm launch    # start and connect
```

## Compartir archivos

La carpeta `~/Windows` de tu carpeta personal se comparte automáticamente con la VM. Poné ahí los archivos que quieras que Windows pueda ver. El disco virtual de la VM está en `~/.windows`.

Windows no puede llegar a ninguna otra parte de tu sistema de archivos, así que estás protegido de cualquier cosa fea del lado de Windows. Tampoco nada de tu red puede llegar a Windows: sus puertos solo responden en localhost, y la consola web del puerto 8006 pide el usuario y la contraseña de Windows, así que otra cuenta local no puede manejar la VM.

Las dos carpetas pueden ser enlaces simbólicos a carpetas que sean tuyas, algo útil cuando querés el disco virtual en una unidad más grande. El instalador mide el espacio libre en el sistema de archivos que de verdad contiene `~/.windows`. Mantené las dos como carpetas separadas, sin que una quede dentro de la otra: al desinstalar se vacía la carpeta del disco y se conserva la compartida, y Omarchy no borra nada si no puede distinguir una de la otra.

## Licencias

La versión instalada es Windows 11 Pro, sin activar. Vas a necesitar tu propia clave de licencia para usar las funciones limitadas.

Si esta computadora vino con Windows, la clave OEM sigue en el firmware aunque hayas instalado Omarchy. Mostrala con `omarchy windows key`. Esa clave está atada a esta computadora. Activa un Windows reinstalado en este hardware, pero en general no activa la VM.

## Cambiarla o quitarla

Para cambiar los recursos asignados más adelante, ejecutá `omarchy windows vm install` en una terminal, que reescribe la configuración de la VM según tus respuestas.

El archivo de Docker Compose de la VM está en `/var/lib/omarchy/windows/docker-compose.yml` y es de root, así que un proceso que corra con tu usuario no puede reescribirlo. Si necesitás editarlo a mano (por ejemplo, para montar un dispositivo USB), editalo con `sudo` y mirá todas las opciones en [el proyecto Dockur Windows](https://github.com/dockur/windows).

Para borrar todo, usá _Eliminar > Windows_ desde el menú de Omarchy. Eso borra el disco de la máquina virtual en `~/.windows` y todo lo instalado dentro de Windows, así que antes copiá fuera de la máquina virtual lo que necesites. Tu carpeta compartida `~/Windows` no se toca.
