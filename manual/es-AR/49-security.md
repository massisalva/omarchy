# Seguridad

Omarchy se toma la seguridad muy en serio. La idea es que sea un sistema operativo con el que puedas hacer _Trabajo de Verdad_ en el _Mundo Real_, donde perder una notebook no termine en una emergencia de seguridad. De entrada, sin que tengas que configurar nada:

- **La ISO actual de Omarchy cifra tu sistema y tus archivos.** Usa LUKS, el cifrado de disco estándar de Linux. La contraseña del disco protege tus archivos si perdés la computadora o te la roban. Las instalaciones viejas pueden haberse hecho sin cifrado.
- **El firewall está activado.** Todo el tráfico entrante está bloqueado salvo lo poco que necesita una red hogareña. Mirá [el firewall](#the-firewall).
- **Los arreglos de seguridad llegan rápido.** Arch, la distribución sobre la que está construido Omarchy, es una distribución rolling, así que el arreglo de cualquier vulnerabilidad está disponible apenas se empaqueta. Ejecutá `omarchy update` y ya lo tenés.
- **Tu software viene de una lista corta de fuentes.** Mirá [de dónde viene tu software](#where-your-software-comes-from).

El resto de este capítulo es lo que podés cambiar: tus contraseñas, cuándo te las pide la máquina, cómo pasarle una máquina a otra persona y Secure Boot. Para iniciar sesión con huella o FIDO2, mirá [autenticación por hardware](38-hardware-authentication.md).

## Cambiar tus contraseñas

En una instalación cifrada tenés dos contraseñas: una desbloquea el disco al arrancar y la otra es para iniciar sesión y para `sudo`. La configuración inicial las deja iguales, y _Actualizar > Contraseña_ en el menú de Omarchy (`Super + Space`) cambia las dos a la vez, así siguen siendo iguales. Te pide la contraseña actual del disco y después la nueva, cambia la del disco y después pone la misma como contraseña de inicio de sesión.

- En una máquina sin cifrado de disco, cambia solo la contraseña de inicio de sesión.
- Si un cambio se interrumpe, volvé a abrir _Actualizar > Contraseña_. Te pide la contraseña que desbloquea el disco ahora, termina el cambio y pone esa como contraseña de inicio de sesión.
- Para cambiar la contraseña de otro disco cifrado, ejecutá `omarchy drive password` en una terminal.

## Sudo sin contraseña

A veces querés que `sudo` deje de preguntar, sobre todo cuando un agente de IA está haciendo un trabajo largo en el sistema por vos. _Configurar > Seguridad > Sudo sin clave_ te pregunta por cuánto tiempo permitir el acceso: **15 minutes**, **1 Hour**, **1 Day** o **Permanently**. Mientras el acceso está activo, aparece un ícono de advertencia rojo al lado de los otros indicadores de la barra superior. Hacé clic en él o volvé a ejecutar el comando para cortar el acceso. También podés pasar tu propia cantidad de minutos (de 1 a 1440) con `omarchy security passwordless sudo 30`, o usar `omarchy security passwordless sudo permanent`.

El acceso por tiempo vence solo, incluso apenas volvés de una suspensión que pasó el límite. Reiniciar la computadora lo corta antes. El acceso permanente sobrevive a los reinicios y queda activado hasta que lo desactives.

Una actualización de Omarchy puede cortar antes de tiempo un acceso temporal. Y si el comando informa un error de autorización o de limpieza, resolvelo antes de volver a intentar: un error no significa que el acceso sin contraseña esté apagado.

Tené esto bien claro: mientras está activado, cualquier cosa que corra con tu usuario puede hacer cualquier cosa como root sin que nadie le pregunte. Ese es justamente el objetivo, y también es justamente el riesgo.

## Inicio sin contraseña

Algunas máquinas tienen que arrancar sin nadie que escriba la contraseña del disco: una máquina remota, un servidor de la casa o una que le dejaste a un agente. _Configurar > Seguridad > Inicio sin clave_ pone una clave que desbloquea el disco dentro de la imagen de arranque, así la máquina arranca directo en tu escritorio, para el **próximo arranque**, los **próximos 3 arranques** o **siempre**. Al despertar de la suspensión tampoco te pide la contraseña. Volvé a ejecutarlo para desactivarlo, lo que saca la clave del disco.

Mientras está activado, el cifrado ya no protege la máquina de alguien que se la lleve: la clave viaja con ella. Activalo solo mientras lo necesites. (Para instalar esas máquinas sin intervención, mirá [instalaciones desatendidas](06-unattended-installs.md).)

## Claves SSH

Cada computadora con TPM, el chip de seguridad que traen la mayoría de las notebooks desde 2016, puede tener su propia clave SSH, atada a ese chip. Nunca se copia nada secreto entre tus computadoras, y perder una notebook significa quitar una clave. Ejecutá `omarchy security ssh key` para ver la clave pública de esta computadora. La primera vez, la crea.

La clave funciona sin frase de contraseña ni pedidos, y su archivo no sirve en ninguna otra máquina, así que no se puede copiar y usar en otro lado. Un programa que corra con tu usuario en esta computadora igual la puede usar mientras corre. Las claves de TPM son ECDSA, no Ed25519, y GitHub y OpenSSH aceptan las dos.

Una computadora sin TPM, como una Mac con Apple Silicon, no recibe clave de Omarchy. Usá la tuya, con frase de contraseña.

Para usar la clave entre tus computadoras, iniciá sesión con `gh auth login` para que aparezcan Subir y Quitar en el menú de SSH.

1. Elegí _Configurar > Seguridad > SSH > Subir a GitHub_ en cada computadora, o ejecutá `omarchy security ssh publish`. Crea la clave si todavía no hay una, la copia y abre la página de GitHub para agregarla. Ponele de título el nombre de la computadora, así las distinguís. Eso también es lo que te deja hacer `git push` por SSH.
2. En una computadora a la que querés entrar, elegí _Configurar > Seguridad > SSH > Permitir accesos_ y elegí traer tus claves de GitHub.
3. Cuando sumás o retirás una computadora, elegí _Configurar > Seguridad > SSH > Traer de GitHub_ (o ejecutá `omarchy security ssh sync`) en las computadoras a las que entrás. Agrega las claves publicadas desde la última vez y saca las que borraste de GitHub. Las claves que agregaste a mano no se tocan. Cada cuenta queda fijada al ID de su cuenta de GitHub, así que si alguna vez otra persona se queda con tu nombre de usuario, la sincronización se niega en vez de dejar entrar sus claves. Después de cambiarle el nombre a tu cuenta, sincronizá el nombre nuevo.

Para retirar una computadora, o cortarle el acceso a una que perdiste, elegí _Configurar > Seguridad > SSH > Quitar de GitHub_ (o ejecutá `omarchy security ssh revoke`). Abre la página de GitHub con tus claves y muestra la huella de esta computadora, para que borres la que corresponde, y después sincronizá como en el paso 3. Si borrás la última clave de tu cuenta de GitHub, la sincronización se niega en vez de dejarte afuera, así que sacá a mano su línea `github:` de `~/.ssh/authorized_keys`.

Si todas las claves de una cuenta sincronizada ya tienen restricciones SSH locales, la sincronización guarda el ID de su cuenta de GitHub en un comentario `# omarchy-ssh-sync` en `~/.ssh/authorized_keys`. Sacá ese comentario para dejar de sincronizar y conservar tus claves restringidas.

GitHub borra las claves que no se usaron con GitHub durante un año. Una computadora que solo entra a tus otras computadoras va a desaparecer así, y la próxima sincronización le saca el acceso.

## Agente SSH

En una computadora con TPM, Omarchy corre un agente SSH de entrada: el agente TPM, que tiene la clave de esta computadora. Las otras claves que agregues con `ssh-add` pasan al agente propio de OpenSSH que está detrás, así que un solo agente atiende a las dos, y escribís la frase de contraseña de una clave una vez por inicio de sesión.

Si antes configuraste el agente gcr, más viejo, Omarchy no lo tocó. Elegí _Configurar > Seguridad > SSH > Pasar SSH al TPM_ para cambiarte, y después cerrá sesión y volvé a entrar. Crea la clave de esta computadora y, si `~/.ssh/config` manda ssh a gcr, apunta esa línea al agente TPM y guarda el archivo viejo como `~/.ssh/config.bak`. Ejecutá `ssh-add path/to/private-key` después de cada inicio de sesión para desbloquear una clave que gcr desbloqueaba desde tu llavero.

Si usás 1Password para SSH, su línea `IdentityAgent` en `~/.ssh/config` hace que ssh pase de largo la clave de esta computadora, y `omarchy security ssh key` te lo dice. Sacá esa línea para usar la clave de TPM, o quedate con las dos: `~/.config/systemd/user/ssh-tpm-agent.service.d/10-omarchy.conf` muestra cómo dejar que el agente TPM también llegue a las claves de 1Password.

## El firewall

El firewall viene activado por defecto y bloquea todo el tráfico entrante, con algunas excepciones:

| Se permite | Por qué |
| --- | --- |
| Puerto 53317 | El envío de archivos de [LocalSend](https://localsend.org/) |
| DNS multicast (puerto 5353) | Permite que las impresoras y otros dispositivos de tu red se encuentren entre sí. También anuncia ahí el nombre de tu computadora. |
| Ping, DHCP y descubrimiento UPnP | Las excepciones estándar de UFW, incluida obtener una dirección de tu router |
| Consultas DNS desde contenedores de Docker | Aceptadas solo en la dirección del puente de Docker (172.17.0.1), el resolvedor propio de la computadora, desde los rangos de direcciones privadas que Docker les da a sus contenedores |

Hay dos cosas más restringidas que capaz esperabas que estuvieran abiertas:

- **SSH está apagado** hasta que lo activás con _Configurar > Seguridad > SSH > Permitir accesos_, que autoriza tu clave SSH, desactiva el inicio de sesión con contraseña y recién ahí abre el puerto 22 (con límite de conexiones contra ataques de fuerza bruta). _Cortar accesos_, en el mismo menú, lo vuelve a apagar.
- **Docker no puede abrir puertos al mundo por accidente.** Omarchy usa la configuración de [ufw-docker](https://github.com/chaifeng/ufw-docker) para que tus contenedores no queden expuestos.

## De dónde viene tu software

Por defecto, Omarchy solo usa paquetes de los repositorios core/extra/multilib de Arch (los de Arch Linux ARM en máquinas ARM) y de su propio Repositorio de paquetes de Omarchy. Podés instalar software desde el AUR, pero la instalación base no lo hace. Solo unas pocas instalaciones opcionales, como los navegadores de terceros, bajan cosas del AUR.

La infraestructura de distribución de Omarchy (las ISOs, los paquetes de Omarchy, el mirror de Arch) está alojada en la CDN de Cloudflare, detrás de su protección anti-DDoS, que la mantiene disponible. Todo está firmado, mirá [claves de firma](#signing-keys).

## Pasarle a otro una máquina que ya usaste

Si le vas a dar tu máquina a otra persona, no hace falta reinstalarla. Abrí _Eliminar > Volver a fábrica_ en el menú de Omarchy, escribí `reset` para confirmar, poné la contraseña de cifrado del disco si te la pide y reiniciá.

Eso borra todas las cuentas de usuario y todo lo que hay en `/home`, descarta todos los paquetes y cambios del sistema que hiciste desde la instalación y borra la identidad de la máquina: conexiones de red, claves del equipo y todo lo demás. Lo que vuelve a arrancar es el asistente de configuración del primer arranque, listo para que el nuevo dueño escriba su nombre y una contraseña, que también abre el disco si está cifrado.

Tres cosas para saber antes:

- Funciona restaurando la [instantánea](48-system-snapshots.md) base que saca el instalador, así que solo está disponible en máquinas instaladas desde la ISO de Omarchy.
- Volver a fábrica no es un borrado seguro. En un disco sin cifrar borra tus archivos, y en uno cifrado cambia la contraseña sin volver a cifrar lo que había. Si los datos eran sensibles, usá el procedimiento de borrado seguro del fabricante del disco antes de reinstalar y entregar la máquina.
- Si activaste Secure Boot, [desactivalo](#turn-off-secure-boot) antes de restablecer. Una máquina que pasó a systemd-boot para usar Secure Boot vuelve a su gestor de arranque original, así el próximo dueño configura Secure Boot desde el principio.

## Claves de firma

Cada ISO y cada paquete de Omarchy están firmados, así que podés comprobar que lo que bajaste es lo que publicó Omarchy. La clave pública de todas las firmas de las ISOs y de los paquetes del repositorio de Omarchy es `40DFB630FF42BCFFB047046CF0134EE680CAC571` ([verificala en openpgp.org](https://keys.openpgp.org/search?q=pkgs%40omarchy.org)). El paquete `omarchy/omarchy-keyring` también la incluye, y es por donde cualquier cambio futuro de clave llega a tu máquina.

Encontrás la firma de cualquier versión de la ISO agregando `.sig` a su URL, por ejemplo `https://iso.omarchy.org/omarchy-x.x.x-x86.iso.sig`, `https://iso.omarchy.org/omarchy-x.x.x-aarch64.iso.sig` o `https://iso.omarchy.org/omarchy-x.x.x-snapdragon.iso.sig`. Las ISO de la edición China empiezan con `omarchy-cn`, por ejemplo `https://iso.omarchy.cn/omarchy-cn-x.x.x-x86.iso.sig`.

## Secure Boot

Secure Boot hace que tu computadora compruebe que el gestor de arranque (el programita que arranca Omarchy) y el kernel estén firmados antes de arrancarlos, así nada adulterado puede cargarse al arrancar. No lo necesitás para el uso diario, pero algunos juegos sí, como [Fortnite](23-gaming.md#fortnite).

Funciona en la mayoría de las PC con Intel y AMD, y en máquinas ARM64 con UEFI que tengan TPM 2.0, ARM SMMU y el kernel ARM64 firmado (`linux-omarchy-efi-signed`, como las notebooks Snapdragon soportadas). No está disponible en las Mac, la Raspberry Pi, la Steam Deck, la HP ZBook Ultra G3a 16 ni en máquinas ARM sin TPM 2.0 o sin administración de claves de Secure Boot en UEFI. La ZBook necesita un arreglo para la suspensión que choca con Secure Boot.

Lo más fácil es configurarlo con _Configurar > Seguridad > Arranque seguro_ en el menú de Omarchy (`Super + Space`), que te guía por todo lo de abajo y se vuelve a abrir después de cada reinicio. Si esa opción no aparece en el menú, Secure Boot no está disponible en esta instalación. Los pasos de abajo son lo mismo, hecho a mano.

Varios pasos se hacen en la configuración UEFI, la pantalla de configuración del firmware que antes se llamaba BIOS. `systemctl reboot --firmware-setup` reinicia directo ahí.

### Antes de empezar

Sabé a qué renunciás:

- La hibernación no funciona mientras Secure Boot está activado.
- Algunas instantáneas viejas no se pueden restaurar.

Después revisá cada una de estas cosas:

- **¿Windows con BitLocker?** [Suspendé BitLocker](#windows-and-bitlocker) antes de cambiar nada en la configuración UEFI.
- **¿Al día?** Ejecutá `omarchy update` y reiniciá si te lo pide.
- **¿TPM 2.0 e IOMMU activados?** En la configuración UEFI, activá **TPM 2.0**, el chip de seguridad de tu computadora (que suele llamarse Intel PTT o AMD fTPM), e **IOMMU**, que limita a qué parte de la memoria pueden llegar los dispositivos (Intel VT-d o AMD-Vi).
- **¿Podés borrar las claves de Secure Boot?** La configuración UEFI te lo tiene que permitir. Algunas notebooks, como muchas Razer Blade, no lo permiten, y todavía no pueden usar Secure Boot.
- **¿Seguís en Limine con un disco MBR?** Antes de que Omarchy pueda pasar a systemd-boot para Secure Boot, el disco que tiene tu partición de sistema EFI tiene que usar GPT. El cambio se frena antes de tocar nada si encuentra MBR (`dos`).
- **¿Qué gestor de arranque?** Ejecutá `omarchy boot backend`. Si dice `limine`, tenés que usar el menú en vez de los pasos de abajo, porque primero pasa tu computadora a systemd-boot, el gestor de arranque que necesita Secure Boot. Eso lleva dos reinicios y no se puede deshacer. El cambio borra tus instantáneas viejas, y Windows puede desaparecer del menú de arranque, así que antes de empezar asegurate de que el menú de arranque propio de tu computadora pueda arrancar Windows.

### Activar Secure Boot

1. Comprobá si tu computadora está lista.

   ```bash
   sudo omarchy boot secure --check
   ```

   Si no muestra nada, está lista. Si informa un problema, arreglalo (mirá [Solución de problemas](#troubleshooting)) y volvé a ejecutar la comprobación.

2. Si ya configuraste el Secure Boot de Omarchy y guardaste sus claves, o manejás tus claves con `sbctl`, saltá al paso 3. Si dependés de otras claves propias de Secure Boot, frená acá y consultá con quien maneje esas claves. Borrarlas puede impedir que arranque otro sistema operativo. Si no, reiniciá en la configuración UEFI con `systemctl reboot --firmware-setup`, borrá todas las claves de Secure Boot como se muestra en la tabla de abajo, y guardá y salí.

3. De vuelta en Omarchy, registrá las claves de Secure Boot:

   ```bash
   sudo omarchy boot secure enable
   ```

   En la HP OmniBook Ultra 14 con Snapdragon X2, reiniciá directo a la configuración UEFI con `systemctl reboot --firmware-setup` y poné **Secure Boot** en **Enabled** antes de arrancar Omarchy. En el primer arranque justo después de **Clear All Secure Boot Keys**, el firmware de HP puede borrar una vez las claves recién registradas (incluso si entrás directo a UEFI); si UEFI sigue mostrando **Platform Key: Not Enrolled**, salí sin guardar, registralas una vez más y después activá **Secure Boot** en UEFI. En los otros modelos, reiniciá normalmente.

4. La mayoría de las computadoras activan Secure Boot solas después de esto. Si la tuya no, activalo en la configuración UEFI. En las placas ASUS, poné además **OS Type** en **Windows UEFI Mode**.

5. Comprobá que funcione. Todas las líneas tienen que decir `PASS`:

   ```bash
   sudo omarchy boot secure status
   ```

6. Si suspendiste BitLocker, arrancá Windows y [volvé a activarlo](#windows-and-bitlocker).

### Borrar las claves de Secure Boot

Elegí la opción que borra **todas** las claves. No elijas **Restore Factory Keys**, **Reset All Keys** ni **Reset BIOS Defaults**. Los nombres de los menús cambian según el modelo, así que si no lo encontrás, mirá el manual de tu computadora.

| Marca | Dónde está |
|---|---|
| **Dell / Alienware** | _Boot Configuration > Secure Boot > Expert Key Management_: activá **Custom Mode** y después **Delete All Keys**. Dejá Custom Mode activado. Si después la pantalla queda negra al arrancar en una PC de escritorio con placa de video, conectá el monitor a la placa madre. |
| **Lenovo / ThinkPad** | _Security > Secure Boot_: **Clear All Secure Boot Keys**. En algunos modelos, **Reset to Setup Mode** no las borra todas. |
| **ASUS** | _Boot > Secure Boot_: poné **Secure Boot Mode** en **Custom** y después _Key Management > Clear Secure Boot Keys_. |
| **MSI** | _Settings > Security > Secure Boot_: poné **Secure Boot Mode** en **Custom**, desactivá **Provision Factory Default Keys** y después _Key Management > Delete All Secure Boot Variables_. |
| **Gigabyte / AORUS** | _Boot > Secure Boot_: poné **Secure Boot Mode** en **Custom** y después _Key Management > Reset to Setup Mode_. Si te ofrece **Reset without saving**, respondé que no. |
| **ASRock** | _Security > Secure Boot_: poné **Secure Boot Mode** en **Custom** y después _Key Management > Clear Secure Boot Keys_. |
| **HP / OMEN** | _Security > Secure Boot Configuration_ (o _Boot Options_ en las OmniBook): **Clear All Secure Boot Keys**, y después confirmá al reiniciar. |
| **Framework** | _Security > Secure Boot > Erase all Secure Boot Settings_. Dejá **Enforce Secure Boot** activado. |

### Windows y BitLocker

BitLocker es el cifrado de disco de Windows, y puede pedir su clave de recuperación cuando cambia la configuración de arranque. Así que si también usás Windows con BitLocker, suspendelo mientras configurás Secure Boot. (Acá alcanza con suspenderlo. Instalar Omarchy al lado de Windows es distinto: para eso, BitLocker tiene que estar [desactivado del todo](04-dual-boot-install.md#bitlocker).)

Primero, guardá tu clave de recuperación de 48 dígitos en algún lugar que no sea esta computadora. Después, antes de cambiar cualquier configuración UEFI, abrí una terminal como administrador en Windows y ejecutá:

```powershell
manage-bde -protectors -disable C: -RebootCount 0
```

Cuando quieras volver a activar BitLocker, arrancá Windows desde el menú de arranque propio de tu computadora y ejecutá esto en una terminal de administrador.

```powershell
manage-bde -protectors -enable C:
```

### Desactivar Secure Boot

1. Si usás Windows con BitLocker, primero [suspendelo](#windows-and-bitlocker).
2. Reiniciá en la configuración UEFI con `systemctl reboot --firmware-setup` y poné **Secure Boot** en **Disabled**.
3. De vuelta en Omarchy, ejecutá:

   ```bash
   sudo omarchy boot secure disable
   ```

4. Si suspendiste BitLocker, arrancá Windows y [volvé a activarlo](#windows-and-bitlocker).

### Solución de problemas

| Problema | Solución |
|---|---|
| La comprobación menciona módulos DKMS | Los módulos DKMS son drivers que compiló tu propia computadora, y Secure Boot no los puede cargar. Eliminá el paquete `-dkms` que nombra y la carpeta que dejó en `/var/lib/dkms`, o reemplazalo por la versión firmada de Omarchy, como `linux-omarchy-nvidia-open` para `nvidia-open-dkms`. Para los joysticks de Xbox, ejecutá `omarchy install gaming xbox-controllers`. Los drivers firmados necesitan que `linux-omarchy` sea tu único kernel y que no esté frenado en las actualizaciones. |
| Falta TPM 2.0 | Activá **TPM 2.0** (Intel PTT o AMD fTPM) en la configuración UEFI. Si hay una opción de banco de PCR, elegí **SHA-256**. |
| IOMMU no está disponible | Activá **Intel VT-d** o **AMD-Vi** en la configuración UEFI. |
| `iommu.passthrough=0 missing or overridden` | Ejecutá `sudo omarchy boot rebuild` y reiniciá. |
| Un error de clave `immutable` al inscribir las claves | Puede que el firmware haya borrado una sola clave. Si estás configurando con claves nuevas, usá la opción que borra **todas** las claves de Secure Boot. |
| `SecureBoot=0` después de reiniciar | Activá **Secure Boot** en la configuración UEFI. En las placas ASUS, poné además **OS Type** en **Windows UEFI Mode**. |
| Un error de `extra signature` | Otra herramienta, como `sbctl sign`, volvió a firmar los archivos de arranque de Omarchy. Ejecutá `sudo omarchy boot secure status` y usá `sudo sbctl remove-file <path>` para cada ruta de la línea `sbctl tracking`. Si el error nombra el kernel, reinstalalo con `sudo pacman -S linux-omarchy`. Si nombra el cargador, ejecutá `sudo pacman -S systemd-boot-omarchy-signed`. Después ejecutá `sudo omarchy boot rebuild`. No uses `sbctl sign` con los archivos de Omarchy. |
| Volver a fábrica o restaurar una instantánea no arranca | Primero [desactivá Secure Boot](#turn-off-secure-boot). |
