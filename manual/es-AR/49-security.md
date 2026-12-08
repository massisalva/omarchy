# Seguridad

Omarchy se toma la seguridad muy en serio. La idea es que sea un sistema operativo con el que puedas hacer _Trabajo de Verdad_ en el _Mundo Real_. Donde perder una notebook no termine en una emergencia de seguridad. Así que esto es lo que hacemos:

1. *El cifrado de disco completo está siempre activado*: Es el paso más importante para proteger físicamente tus datos. Si perdés la computadora o te la roban, los datos están totalmente cifrados con LUKS (Linux Unified Key Setup), el estándar.
2. *El firewall viene activado por defecto*: Todo el tráfico entrante está bloqueado por defecto, con algunas excepciones: el puerto 53317 para [LocalSend](https://localsend.org/); las consultas DNS al resolvedor propio de la computadora en la dirección del puente de Docker (172.17.0.1), aceptadas desde los rangos de direcciones privadas que Docker les da a sus contenedores; y el DNS multicast (puerto 5353), que permite que las impresoras y otros dispositivos de tu red se encuentren entre sí y que además anuncia ahí el nombre de tu computadora. Además de esas, el firewall mantiene las excepciones estándar de UFW para el ping, para obtener una dirección de tu router (DHCP) y para el descubrimiento UPnP. Hasta ssh está apagado hasta que lo activás con _Configurar > Seguridad > SSHD_, que autoriza tu clave SSH, desactiva el inicio de sesión con contraseña y recién ahí abre el puerto 22 (con límite de conexiones contra ataques de fuerza bruta). Incluso restringimos el acceso de Docker con la configuración de [ufw-docker](https://github.com/chaifeng/ufw-docker), para que tus contenedores no queden expuestos al mundo por accidente.
3. *Arch siempre tiene las últimas actualizaciones*: Arch, la distro sobre la que está construido Omarchy, es una distribución rolling. Eso significa que cualquier vulnerabilidad de seguridad que se descubra y se parchee en cualquier paquete queda disponible enseguida para instalar con `omarchy-update`. Así siempre corrés las versiones más nuevas y más seguras de todo.
4. *Omarchy mantiene sus propios paquetes y su propio mirror*: Por defecto, Omarchy solo usa paquetes de los repositorios core/extra/multilib de Arch (los de Arch Linux ARM en máquinas ARM) y de su propio Repositorio de paquetes de Omarchy. Podés instalar software directamente desde el AUR, pero la instalación base no lo hace — solo unas pocas instalaciones opcionales, como los navegadores de terceros, bajan cosas del AUR.
5. *Cloudflare nos protege de los DDoS*: La infraestructura de distribución de Omarchy — las ISOs, los paquetes de Omarchy, el mirror de Arch — está protegida detrás del tremendo escudo anti-DDoS de Cloudflare y alojada en su CDN. Eso da una disponibilidad excelente.

## Cambiar tus contraseñas

En una instalación cifrada tenés dos contraseñas: la que desbloquea el disco al arrancar y la que usás para iniciar sesión y para `sudo`. La configuración inicial las deja iguales. _Actualizar > Contraseña_ en el menú de Omarchy cambia las dos a la vez, así siguen siendo iguales: te pide la contraseña actual del disco y después la nueva, cambia la del disco y después pone la misma como contraseña de inicio de sesión. Sin cifrado de disco, cambia solo la contraseña de inicio de sesión. Si un cambio se interrumpe, volvé a abrir _Actualizar > Contraseña_: te pide la contraseña que desbloquea el disco ahora, termina el cambio y pone esa como contraseña de inicio de sesión. Para cambiar la contraseña de otro disco cifrado, ejecutá `omarchy-drive-password` en una terminal.

## Pasarle a otro una máquina que ya usaste

Si le vas a dar tu máquina a otra persona, no hace falta reinstalarla. Abrí _Eliminar > Volver a fábrica_ en el menú de Omarchy, escribí `reset` para confirmar, poné la contraseña de cifrado del disco si te la pide y reiniciá. Eso borra todas las cuentas de usuario y todo lo que hay en `/home`, descarta todos los paquetes y cambios del sistema que hiciste desde la instalación y borra la identidad de la máquina — conexiones de red, claves del equipo y todo lo demás. Lo que vuelve a arrancar es el asistente de configuración del primer arranque, listo para que el nuevo dueño escriba su nombre y una contraseña, que también abre el disco si está cifrado.

Funciona restaurando la instantánea base que saca el instalador, así que solo está disponible en máquinas instaladas desde la ISO de Omarchy. Y en un disco instalado sin cifrado, como permitían los instaladores anteriores, restablecer es borrar, no borrar de forma segura, así que si los datos eran sensibles, mejor hacé una instalación nueva. Si activaste Secure Boot, [desactivalo](#turn-off-secure-boot) antes de restablecer. Una máquina que pasó a systemd-boot para usar Secure Boot vuelve a su gestor de arranque original, así el próximo dueño configura Secure Boot desde el principio.

## Sudo sin contraseña

A veces querés que `sudo` deje de preguntar, sobre todo cuando un agente de IA está haciendo un trabajo largo en el sistema por vos. _Configurar > Seguridad > Sudo sin clave_ te pregunta por cuánto tiempo permitir el acceso: **15 minutes**, **1 Hour**, **1 Day** o **Permanently**. Mientras el acceso está activo, aparece un ícono de advertencia rojo al lado de los otros indicadores de la barra de menú. Hacé clic en él o volvé a ejecutar el comando para cortar el acceso. También podés pasar tu propia cantidad de minutos (de 1 a 1440) con `omarchy-sudo-passwordless 30`, o usar `omarchy-sudo-passwordless permanent`.

El acceso por tiempo vence solo, incluso apenas volvés de una suspensión que pasó el límite. Reiniciar la computadora lo corta antes. El acceso permanente sobrevive a los reinicios y queda activado hasta que lo desactives.

Actualizar o desinstalar el paquete de ajustes de Omarchy corta cualquier permiso temporal antes de que cambie el soporte de vencimiento. Si el comando informa un error de autorización o de limpieza, resolvelo antes de intentar activar otro permiso; un error no significa que el acceso sin contraseña esté inactivo.

Tené esto bien claro: mientras está activado, cualquier cosa que corra con tu usuario puede hacer cualquier cosa como root sin que nadie le pregunte. Ese es justamente el objetivo, y también es justamente el riesgo.

## Inicio sin contraseña

Algunas máquinas tienen que arrancar sin nadie que escriba la contraseña del disco: una máquina remota, un servidor de la casa o una que le dejaste a un agente. _Configurar > Seguridad > Inicio sin clave_ pone una clave que desbloquea el disco dentro de la imagen de arranque, así la máquina arranca directo en tu escritorio, para el **próximo arranque**, los **próximos 3 arranques** o **siempre**. Al despertar de la suspensión tampoco te pide la contraseña. Volvé a ejecutarlo para desactivarlo, lo que saca la clave del disco.

Mientras está activado, el cifrado ya no protege la máquina de alguien que se la lleve: la clave viaja con ella. Activalo solo mientras lo necesites.

## Secure Boot

Secure Boot hace que tu computadora compruebe que el gestor de arranque y el kernel estén firmados antes de arrancarlos. Algunos juegos lo necesitan, como [Fortnite](26-gaming.md#fortnite). Funciona en la mayoría de las PC con Intel y AMD. No está disponible en máquinas ARM (notebooks RTX Spark, la DGX Spark, notebooks Snapdragon, la Raspberry Pi), en las Mac, en la Steam Deck ni en la HP ZBook Ultra G3a 16. La ZBook necesita un arreglo para la suspensión que choca con Secure Boot.

### Antes de empezar

- Si también usás Windows con BitLocker, [suspendé BitLocker](#windows-and-bitlocker) antes de cambiar nada en la configuración UEFI.
- Ejecutá `omarchy update` y reiniciá si te lo pide.
- En la configuración UEFI, activá **TPM 2.0** (que suele llamarse Intel PTT o AMD fTPM) y **IOMMU** (Intel VT-d o AMD-Vi).
- La configuración UEFI te tiene que dejar borrar las claves de Secure Boot. Algunas notebooks, como muchas Razer Blade, no lo permiten, y todavía no pueden usar Secure Boot.
- Lo más fácil es _Configurar > Seguridad > Arranque seguro_ en el menú de Omarchy (`Super + Space`), que te guía por todo lo de abajo y se vuelve a abrir después de cada reinicio. Si esa opción no aparece en el menú, Secure Boot no está disponible en esta instalación.
- Primero ejecutá `omarchy-boot-backend`. Si dice `limine`, tenés que usar el menú, porque primero pasa tu computadora a systemd-boot, el gestor de arranque que necesita Secure Boot. Eso lleva dos reinicios y no se puede deshacer. El cambio borra tus instantáneas viejas, y Windows puede desaparecer del menú de arranque, así que antes de empezar asegurate de que el menú de arranque propio de tu computadora pueda arrancar Windows.
- La hibernación no funciona mientras Secure Boot está activado, y algunas instantáneas viejas no se pueden restaurar.

### Activar Secure Boot

1. Comprobá si tu computadora está lista.

   ```bash
   sudo omarchy boot secure --check
   ```

   Si no muestra nada, está lista. Si informa un problema, arreglalo (mirá [Solución de problemas](#troubleshooting)) y volvé a ejecutar la comprobación.

2. Si ya configuraste el Secure Boot de Omarchy y guardaste sus claves, o manejás tus claves con `sbctl`, saltá al paso 3. Si dependés de otras claves propias de Secure Boot, frená acá y consultá con quien maneje esas claves. Borrarlas puede impedir que arranque otro sistema operativo. Si no, reiniciá en la configuración UEFI con `systemctl reboot --firmware-setup`, borrá todas las claves de Secure Boot como se muestra en la tabla de abajo, y guardá y salí.

3. De vuelta en Omarchy, activá Secure Boot y reiniciá:

   ```bash
   sudo omarchy boot secure enable
   ```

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
| **HP / OMEN** | _Security > Secure Boot Configuration_: **Clear All Secure Boot Keys**, y después confirmá al reiniciar. |
| **Framework** | _Security > Secure Boot > Erase all Secure Boot Settings_. Dejá **Enforce Secure Boot** activado. |

### Windows y BitLocker

Si también usás Windows con BitLocker, guardá tu clave de recuperación de 48 dígitos en algún lugar que no sea esta computadora. Antes de cambiar cualquier configuración UEFI, abrí una terminal como administrador en Windows y ejecutá:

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
| La comprobación menciona módulos DKMS | Secure Boot no puede cargar drivers que compiló tu propia computadora. Eliminá el paquete `-dkms` que nombra y la carpeta que dejó en `/var/lib/dkms`, o reemplazalo por la versión firmada de Omarchy, como `linux-omarchy-nvidia-open` para `nvidia-open-dkms`. Para los joysticks de Xbox, ejecutá `omarchy install gaming xbox-controllers`. Los drivers firmados necesitan que `linux-omarchy` sea tu único kernel y que no esté frenado en las actualizaciones. |
| Falta TPM 2.0 | Activá **TPM 2.0** (Intel PTT o AMD fTPM) en la configuración UEFI. Si hay una opción de banco de PCR, elegí **SHA-256**. |
| IOMMU no está disponible | Activá **Intel VT-d** o **AMD-Vi** en la configuración UEFI. |
| `iommu.passthrough=0 missing or overridden` | Ejecutá `sudo omarchy-boot-rebuild` y reiniciá. |
| Un error de clave `immutable` al inscribir las claves | Puede que el firmware haya borrado una sola clave. Si estás configurando con claves nuevas, usá la opción que borra **todas** las claves de Secure Boot. |
| `SecureBoot=0` después de reiniciar | Activá **Secure Boot** en la configuración UEFI. En las placas ASUS, poné además **OS Type** en **Windows UEFI Mode**. |
| Un error de `extra signature` | Otra herramienta, como `sbctl sign`, volvió a firmar los archivos de arranque de Omarchy. Ejecutá `sudo omarchy boot secure status` y usá `sudo sbctl remove-file <path>` para cada ruta de la línea `sbctl tracking`. Si el error nombra el kernel, reinstalalo con `sudo pacman -S linux-omarchy`. Si nombra el cargador, ejecutá `sudo pacman -S systemd-boot-omarchy-signed`. Después ejecutá `sudo omarchy-boot-rebuild`. No uses `sbctl sign` con los archivos de Omarchy. |
| Volver a fábrica o restaurar una instantánea no arranca | Primero [desactivá Secure Boot](#turn-off-secure-boot). |

## Claves de firma

La clave pública de todas las firmas de las ISOs y de los paquetes del repositorio de Omarchy es `40DFB630FF42BCFFB047046CF0134EE680CAC571` ([verificala en openpgp.org](https://keys.openpgp.org/search?q=pkgs%40omarchy.org)). El paquete `omarchy/omarchy-keyring` también la incluye y se va a usar para distribuir sin problemas cualquier actualización que haga falta.

Encontrás la firma de cualquier versión de la ISO agregando `.sig` a su URL, por ejemplo `https://iso.omarchy.org/omarchy-x.x.x-x86.iso.sig`, `https://iso.omarchy.org/omarchy-x.x.x-aarch64.iso.sig` o `https://iso.omarchy.org/omarchy-x.x.x-snapdragon.iso.sig`. Las ISO de la edición China empiezan con `omarchy-cn`, por ejemplo `https://iso.omarchy.cn/omarchy-cn-x.x.x-x86.iso.sig`.
