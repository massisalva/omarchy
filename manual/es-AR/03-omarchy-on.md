# Hardware compatible y máquinas virtuales

En una PC con procesador Intel o AMD, Omarchy se instala con la ISO x86, como se explica en [Instalar Omarchy](02-getting-started.md). Este capítulo cubre todo lo demás: las máquinas ARM y las Mac que Omarchy soporta, cómo probarlo en una máquina virtual y los proyectos de la comunidad que lo llevan más lejos.

## Máquinas compatibles

| Máquina | Cómo se instala | Notas |
| --- | --- | --- |
| Mac con Apple Silicon (M1, M2, M3 y la MacBook Neo) | Desde macOS, al lado de macOS | Mirá [Omarchy para Apple Silicon](05-mac-support.md#omarchy-for-apple-silicon) |
| Mac con Intel | ISO x86 | Reemplaza a macOS. Mirá [Mac con Intel](05-mac-support.md#intel-macs) |
| Notebooks NVIDIA RTX Spark | ISO ARM | Mirá [más abajo](#nvidia-rtx-spark-laptops) |
| NVIDIA DGX Spark | ISO ARM | Mirá [más abajo](#nvidia-dgx-spark) |
| Notebooks Snapdragon | ISO Snapdragon | Mirá [más abajo](#snapdragon-laptops) |
| Raspberry Pi 4 Model B | ISO ARM | Bluetooth y pantallas de hasta 1440p |

### Notebooks NVIDIA RTX Spark

La ASUS ProArt P14 y la Dell XPS 16 Creator Edition son totalmente compatibles. Instalá con la ISO ARM, como en [Instalar Omarchy](02-getting-started.md).

Primero actualizá el firmware de la notebook: con el firmware previo al lanzamiento, la GPU NVIDIA no puede arrancar y el escritorio lo dibuja el procesador.

### NVIDIA DGX Spark

La DGX Spark corre el escritorio completo de Omarchy, así que puede ser tu computadora de todos los días además de una máquina para [modelos locales](32-ai.md#local-models). Instalá con la ISO ARM. La suspensión y la hibernación están desactivadas en esta máquina; mirá [energía, suspensión e hibernación](37-system-sleep.md#nvidia-dgx-spark-and-other-gb10-machines).

### Notebooks Snapdragon

Instalá con la ISO Snapdragon. Omarchy instala el firmware de sonido, batería y gráficos de tu modelo, así que funciona incluso en una máquina que nunca tuvo Windows.

| Qué tan bien | Modelos |
| --- | --- |
| Las mejor soportadas | ASUS Zenbook A14 y Zenbook A16 |
| Muy cerca | Lenovo Yoga Slim 7x |
| También funcionan | ASUS Zenbook 14, Vivobook S 15 y S 16, y ProArt PZ13; Lenovo IdeaPad Slim 5x e IdeaCentre Mini; Microsoft Surface Laptop 7, Surface Laptop 8 y Surface Pro 11; HP OmniBook X 14 y OmniBook 3; Acer Aspire 16 AI; Samsung Galaxy Book4 Edge 14; Anduril BlueChip |

Mirá [Are We ARM Yet?](https://arewearmyet.com/) para más.

### Raspberry Pi 4

La Raspberry Pi 4 Model B corre Omarchy desde la ISO ARM, con Bluetooth y pantallas de hasta 1440p.

## Máquinas virtuales

Una máquina virtual (VM) te deja probar Omarchy adentro del sistema operativo que ya usás, sin instalar nada en tu disco.

| Dónde | Cómo |
| --- | --- |
| Mac con Apple Silicon | [Try Omarchy](https://github.com/omacom/try-omarchy) corre Omarchy en una máquina virtual en cualquier Mac con Apple Silicon y macOS 15 o más nuevo, sin particionar ni instalar nada al lado de macOS |
| VirtualBox | [También podés correr Omarchy adentro](https://github.com/omacom/omarchy/discussions/176), pero seguramente el rendimiento no sea el mejor |
| VMware Workstation en Windows 11 | [Omarchy también se configuró adentro de él](https://github.com/omacom/omarchy/discussions/572) |

También podés probar Omarchy en una PC de verdad sin instalarlo: apretá `Space` en la pantalla de bienvenida del instalador, como se explica en [Instalar Omarchy](02-getting-started.md).

## Proyectos de la comunidad

Estos los hacen miembros de la comunidad, no Omarchy.

### Steam Deck

La Steam Deck corre Arch, lo que significa que podés usar Omarchy en tu Steam Deck. Altynbek Orumbayev tiene [un script de configuración completo y una explicación de cómo hacerlo](https://github.com/aorumbayev/deckarchy). ¡Qué genial!

### NixOS

Omarchy en realidad es Arch + Hyprland, pero Henry Sipp [llevó la esencia de la configuración a NixOS](https://github.com/henrysipp/omarchy-nix). Así que si ya te convenció Nix, es un buen punto de partida. Puede que esté al día con los últimos cambios de Omarchy o puede que no, ¡pero igual está buenísimo!

## ¡Otra cosa!

Si estás tratando de hacer andar Omarchy en una configuración que no está cubierta acá, sumate al canal #omarchy-on-other en [el Discord de la comunidad](https://discord.gg/tXFUdasqhY).
