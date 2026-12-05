# Omarchy en...

### Mac con Apple Silicon

Omarchy para Apple Silicon funciona en Mac con M1, M2 y M3 y en la MacBook Neo, y se instala al lado de macOS. Mirá [Omarchy para Apple Silicon](44-mac-support.md#omarchy-for-apple-silicon) en el capítulo de soporte para Mac.

### Probar Omarchy en una Mac

[Try Omarchy](https://github.com/omacom/try-omarchy) corre Omarchy en una máquina virtual en cualquier Mac con Apple Silicon y macOS 15 o más nuevo, sin particionar ni instalar nada al lado de macOS.

### Notebooks NVIDIA RTX Spark

La ASUS ProArt P14 y la Dell XPS 16 Creator Edition son totalmente compatibles. Instalá con la ISO ARM, como en [Primeros pasos](02-getting-started.md). Primero actualizá el firmware de la notebook: con el firmware previo al lanzamiento, la GPU NVIDIA no puede arrancar y el escritorio lo dibuja el procesador.

### NVIDIA DGX Spark

La DGX Spark corre el escritorio completo de Omarchy, así que puede ser tu computadora de todos los días además de una máquina para [modelos locales](17-ai.md#local-models). Instalá con la ISO ARM.

### Notebooks Snapdragon

Instalá con la ISO Snapdragon. Las ASUS Zenbook A14 y Zenbook A16 son las mejor soportadas, con la Lenovo Yoga Slim 7x muy cerca. También funcionan: las ASUS Zenbook 14, Vivobook S 15 y S 16, y ProArt PZ13; las Lenovo IdeaPad Slim 5x e IdeaCentre Mini; las Microsoft Surface Laptop 7, Surface Laptop 8 y Surface Pro 11; las HP OmniBook X 14 y OmniBook 3; la Acer Aspire 16 AI; la Samsung Galaxy Book4 Edge 14; y la Anduril BlueChip. Mirá [Are We ARM Yet?](https://arewearmyet.com/) para más.

Omarchy instala el firmware de sonido, batería y gráficos de tu modelo, así que funciona incluso en una máquina que nunca tuvo Windows.

### Raspberry Pi 4

La Raspberry Pi 4 Model B corre Omarchy desde la ISO ARM, con Bluetooth y pantallas de hasta 1440p.

### VirtualBox

VirtualBox es un programa de máquinas virtuales muy popular. [También podés correr Omarchy adentro](https://github.com/omacom/omarchy/discussions/176). Pero seguramente el rendimiento no sea el mejor.

### VMware Workstation en Windows 11

Otro programa de máquinas virtuales popular para Windows. [Omarchy también se configuró adentro de él](https://github.com/omacom/omarchy/discussions/572).

### Steam Deck

La Steam Deck corre Arch, lo que significa que podés usar Omarchy en tu Steam Deck. Altynbek Orumbayev tiene [un script de configuración completo y una explicación de cómo hacerlo](https://github.com/aorumbayev/deckarchy). ¡Qué genial!

### NixOS

Omarchy en realidad es Arch + Hyprland, pero Henry Sipp [llevó la esencia de la configuración a NixOS](https://github.com/henrysipp/omarchy-nix). Así que si ya te convenció Nix, es un buen punto de partida. Puede que esté al día con los últimos cambios de Omarchy o puede que no, ¡pero igual está buenísimo!

### ¡Otra cosa!

Si estás tratando de hacer andar Omarchy en una configuración que no es la predeterminada, sumate al canal #omarchy-on-other en [el Discord de la comunidad](https://discord.gg/tXFUdasqhY).
