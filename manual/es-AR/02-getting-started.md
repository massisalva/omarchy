# Instalar Omarchy

En una Mac con Apple Silicon, en cambio, se instala desde macOS, sin ISO ni pendrive. Mirá [Omarchy para Apple Silicon](05-mac-support.md#omarchy-for-apple-silicon).

En las demás máquinas compatibles, Omarchy se instala desde un pendrive en menos de un minuto en las máquinas modernas más rápidas, y en no más de 5 minutos incluso en una computadora más vieja. La instalación queda siempre cifrada, y la de disco completo borra el disco elegido, ¡así que asegurate de hacer una copia de seguridad antes de usar uno que ya tengas!

1. [Descargá la ISO de Omarchy](https://omarchy.org/) para tu máquina (mirá [qué ISO](#which-iso) más abajo).
2. Pasala a un pendrive. Usá [Rufus](https://rufus.ie/) en Windows, [balenaEtcher](https://etcher.balena.io/) en Mac o [caligula](https://github.com/ifd3f/caligula) en Linux.
3. Desactivá **Secure Boot** en la configuración UEFI (la pantalla del firmware que en las PC más viejas se llama BIOS), pero dejá **TPM 2.0** activado. Omarchy es compatible con Secure Boot, pero el pendrive todavía no puede arrancar con Secure Boot activado, así que lo [configurás](49-security.md#secure-boot) una vez instalado Omarchy.
4. Arrancá desde el pendrive.
5. Respondé las preguntas de configuración y confirmalas así:

![La tabla del instalador que repasa tus respuestas, con Sí y "No, cambiarlo" abajo](images/install-config.webp)

6. Elegí un disco para la instalación, relajate y disfrutá el espectáculo.

![El instalador avisando que Omarchy se instaló en 2,51 segundos, con un botón Reiniciar ahora](images/install-done.webp)

¡Ya podés usar Omarchy!

¿Todavía no querés instalar? Apretá `Space` en la pantalla de bienvenida del instalador para probar el escritorio completo de Omarchy sin tocar tus discos. El hardware y los drivers de tu máquina se configuran para la sesión, así que podés probar de verdad el Wi-Fi, el sonido, los temas y las apps.

### Qué ISO

Hay tres ISO, así que elegí la de tu máquina:

- **x86** para PC con procesador Intel o AMD.
- **ARM** para la NVIDIA DGX Spark, las notebooks RTX Spark de ASUS y Dell, y la Raspberry Pi 4.
- **Snapdragon** para notebooks con procesador Qualcomm Snapdragon.

En China continental, bajá las ISO de la edición China desde [omarchy.cn](https://omarchy.cn/).

### Disco completo o arranque dual

El instalador ofrece dos tipos de instalación:

- Una **instalación de disco completo** ocupa todo el disco y lo borra.
- Una **instalación en espacio libre** pone Omarchy en el espacio sin asignar de un disco. Así es como hacés arranque dual junto a Windows u otro sistema operativo. Primero vas a tener que desactivar BitLocker en Windows. Mirá [instalación con arranque dual](04-dual-boot-install.md).

### ¡Usá un teclado con cable o de 2.4ghz!

Con el cifrado completo de disco no vas a poder escribir la contraseña desde un teclado Bluetooth al arrancar, así como tampoco podés usar un teclado Bluetooth para entrar al BIOS de una PC. Vas a necesitar un teclado con dongle de 2.4ghz o con cable (¡que igual es mucho mejor para la latencia!). ¡A mí personalmente me encanta el [Lofree Flow84](https://www.lofree.co/products/lofree-flow-the-smoothest-mechanical-keyboard)!

### Instalar para otro dueño

Si estás preparando una máquina para otra persona (un familiar, un empleado nuevo, un comprador), no deberías responder las preguntas personales por ella. Apretá `Ctrl + C` en la primerísima pantalla del instalador (la de elegir el teclado) y Omarchy te va a ofrecer preparar la máquina para otro dueño.

El sistema se instala enseguida, pero toda la configuración personal (distribución de teclado, nombre de usuario, contraseña) queda para cuando la máquina arranque por primera vez. El disco queda cifrado igual, y la contraseña que el nuevo dueño elija en ese primer arranque pasa a ser también la contraseña de cifrado.

Una máquina que ya venías usando también se puede entregar sin reinstalar. Mirá [restablecer la computadora](49-security.md).

### Instalaciones desatendidas

La ISO también puede instalarse completamente sola, sin teclado y sin asistente, cuando le pasás su configuración en un segundo disco. Esa es la forma de usar Omarchy como imagen base para VMs y para las máquinas de una flota. Mirá [instalaciones desatendidas](06-unattended-installs.md).

### Cifrado

No hay opción para instalar sin cifrado. Es la opción segura y responsable para cualquier computadora que se pueda perder o que te puedan robar. ¡No querés que cualquiera que agarre tu hardware pueda llevarse tus datos!

Para una máquina que tiene que arrancar sin nadie que escriba la contraseña del disco, como una máquina remota o una que le dejaste a un agente, activá en cambio el [inicio sin contraseña](49-security.md#passwordless-login).

### Idioma

Omarchy habla 51 idiomas (los 50 de omarchy.org más este español rioplatense), y el inglés es el predeterminado. Para cambiarlo, abrí el menú de Omarchy y andá a _Configurar > Región > Idioma_, o ejecutá `omarchy language <code>` en una terminal (`omarchy language list` muestra los códigos). El menú, el escritorio y las notificaciones de Omarchy cambian de idioma al instante, y también cada aplicación que abras después. Las apps que ya estaban abiertas cambian cuando las reiniciás.

![El menú de Omarchy cambiando entre inglés, catalán, griego, polaco y cingalés](images/language-menu.webp)

Para mantener el idioma pero escribir fechas, horas, números, plata, unidades y tamaños de papel como en otra región (inglés con fechas europeas y reloj de 24 horas, por ejemplo), elegí una región en _Configurar > Región > Formatos_, donde cada opción muestra un ejemplo, o ejecutá `omarchy region formats <code>` (`omarchy region formats list` muestra los códigos). _Igual que el idioma_ vuelve a los formatos propios del idioma. Igual que un cambio de idioma, llega a las apps que abras después.

Omarchy viene en dos ediciones. La edición China tiene los mirrors de Omarchy en China (los servidores de los que se bajan las actualizaciones) y, en lugar de las apps bloqueadas, apps que funcionan en China continental, con sus atajos. La edición global es todo lo demás. El instalador elige la edición China si la zona horaria es de China continental.

Para cambiarla, elegí _China_ o _Global_ en _Configurar > Región > Edición_, o ejecutá `omarchy region set cn` u `omarchy region set global`. Suma las apps y los atajos de la edición y actualiza el sistema desde sus mirrors en el momento; las herramientas de desarrollo como npm, pip y Go se pasan después del próximo reinicio.

### Ayuda si te trabás

Si te trabás, casi siempre vas a encontrar a alguien con ganas de ayudar en el canal _#omarchy-help_ del [Discord de la comunidad](https://omarchy.org/discord).
