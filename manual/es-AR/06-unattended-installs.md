# Instalaciones desatendidas

Este capítulo es para quienes instalan Omarchy en muchas máquinas o máquinas virtuales (VMs) y no quieren responder las preguntas del instalador cada vez. Si estás instalando tu propia computadora, lo podés saltear.

La ISO de Omarchy se puede instalar sola, sin nadie frente al teclado. Le das las respuestas como unos pocos archivos en una segunda unidad chiquita. Si el instalador encuentra una segunda unidad con la etiqueta `cidata` que tiene esos archivos, los copia, se saltea por completo el asistente de configuración y reinicia solo en el sistema terminado. Sin una compilación especial de la ISO, sin una entrada extra en el menú de arranque: si no hay una unidad así conectada, no cambia nada y te aparece el asistente de siempre.

Eso hace que Omarchy sea genial como imagen base para entornos de desarrollo descartables: creá una VM en Proxmox o con Packer, arrancala, escribí la contraseña del disco cuando se reinicie y entrá por SSH. La etiqueta `cidata` no la inventó Omarchy. Es la que usa cloud-init, la herramienta estándar para configurar máquinas en la nube, para sus unidades `NoCloud`, así que todas las herramientas de virtualización comunes ya saben cómo conectar una unidad así.

## Los archivos de configuración

Los archivos son exactamente los que escribe el propio asistente del instalador, así que la forma más fácil de conseguir un primer juego es hacer una instalación interactiva (en una máquina virtual, por ejemplo) y copiar lo que dejó en `/root`:

| Archivo | Requerido | Propósito |
|------|----------|---------|
| `user_configuration.json` | Sí | Disco, nombre del equipo, zona horaria, teclado |
| `user_credentials.json` | Sí | Nombre de usuario y hash de la contraseña, y la contraseña de cifrado del disco |
| `authorized_keys` | No | Claves públicas SSH, una por línea |
| `tailscale_authkey` | No | Clave de autenticación de Tailscale para sumarse a tu tailnet (tu red privada de Tailscale) en el primer arranque |

Algunos detalles para completarlos:

- Generá el hash de la contraseña para `user_credentials.json` con `openssl passwd -6 "yourpassword"`.
- La contraseña de cifrado del disco va en el nivel superior de `user_credentials.json` como `encryption_password`. El instalador la lee de ahí, no del bloque `disk_encryption` de `user_configuration.json`. Sin ella, salvo que la configuración se postergue, la instalación se frena antes de tocar un disco.
- El nombre y el mail de los commits de git no forman parte de la instalación. Configuralos cuando la máquina ya esté andando, por ejemplo por SSH, con `omarchy setup git --name "Jane Doe" --email jane@example.com`.

Como tiene la contraseña del disco, tratá la unidad cidata como el secreto que es.

### Instalar sin dueño todavía

También podés dejar un archivo vacío llamado `defer-provisioning` en lugar de `user_credentials.json`. Eso hace la misma [instalación para otro dueño](02-getting-started.md) que podés activar de forma interactiva: la máquina se instala sin datos personales, y quien la arranque primero elige su teclado y crea su usuario. Ese es el modo para los equipos que generan imágenes, donde la unidad no debería tener las credenciales de nadie.

## Acceso por SSH

Si está `authorized_keys`, la instalación pone esas claves como el `~/.ssh/authorized_keys` del usuario, activa `sshd` (el servicio que acepta conexiones SSH) y le abre el firewall. Una instalación base de Omarchy trae ese servicio apagado y el puerto cerrado, así que, si no, a una máquina desatendida no habría forma de llegar. La instalación solo agrega tus claves. No afloja ningún otro ajuste de autenticación del demonio SSH.

Si está `tailscale_authkey`, la máquina se suma a tu tailnet en el primer arranque: Tailscale se instala desde los paquetes que trae la ISO, el firewall permite la interfaz de la tailnet y una tarea en segundo plano hace el ingreso apenas la máquina tiene red, reintentando hasta lograrlo. Usá una clave reutilizable y preautorizada, así una misma imagen de la unidad sirve para muchas máquinas.

## Crear la unidad cidata

Sirve cualquier sistema de archivos con la etiqueta correcta. Una ISO chiquita es lo más fácil:

```bash
mkdir cidata
cp user_configuration.json user_credentials.json authorized_keys cidata/
genisoimage -output cidata.iso -volid cidata -joliet -rock cidata/
```

Después conectala a la máquina virtual junto con la ISO de Omarchy. Este es un ejemplo completo con Proxmox:

```bash
qm create 101 --name my-omarchy \
  --bios ovmf --machine q35 --cpu host --cores 4 --memory 8192 \
  --ostype l26 --scsihw virtio-scsi-single \
  --efidisk0 local-lvm:0,efitype=4m,pre-enrolled-keys=0 \
  --scsi0 local-lvm:40,discard=on,iothread=1 \
  --net0 virtio,bridge=vmbr0 --vga virtio --serial0 socket \
  --ide2 local:iso/omarchy.iso,media=cdrom \
  --ide3 local:iso/cidata.iso,media=cdrom \
  --boot order='scsi0;ide2'

qm start 101
```

El orden de arranque pone el disco primero a propósito: en el primer arranque, el disco vacío pasa la posta a la ISO, y de ahí en adelante el sistema instalado arranca siempre desde el disco.

## La contraseña del disco al arrancar

Todas las instalaciones son cifradas, así que las instalaciones desatendidas no son del todo desatendidas: alguien igual tiene que escribir la contraseña del disco en cada arranque.

- Una máquina que tiene que arrancar sin nadie delante puede activar el [inicio sin contraseña](49-security.md#passwordless-login) después de su primer arranque.
- Con `defer-provisioning`, el primer arranque se desbloquea solo para la configuración, y la contraseña que se elige ahí abre el disco de ahí en adelante.
