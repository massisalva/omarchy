# Juegos

Omarchy no es solo para la _pRoDUcTiViDaD_, también es para divertirse, ¿y qué hay más divertido que jugar? Omarchy trae un montón de opciones para jugar: Steam y RetroArch para juegos nativos y retro, Epic Games Launcher, Battle.net, Lutris y Heroic para tiendas que no son Steam, Moonlight para jugar por streaming desde una PC, Xbox Cloud Gaming + NVIDIA GeForce NOW para la nube, y el infaltable Minecraft.

Gracias al trabajo increíble de Valve con [la capa de compatibilidad Proton](https://en.wikipedia.org/wiki/Proton_(software)), hoy hay decenas de miles de juegos modernos que se pueden jugar en Linux. Ah, ¿sabías que la [Steam Deck](https://store.steampowered.com/steamdeck/) en realidad corre Arch?

Todos los instaladores de juegos están en _Instalar > Juegos_ en el menú de Omarchy (`Super + Space`). Si alguna vez querés deshacer alguno, usá _Eliminar > Juegos_. Epic Games, Minecraft, NVIDIA GeForce NOW, Battle.net, Lutris y Heroic se ofrecen solo en máquinas x86.

Mientras un juego tiene el foco, el puntero del mouse no molesta: se esconde después de un par de segundos quieto y vuelve cuando movés el mouse. Viene bien cuando jugás con joystick.

## Steam

Instalá [Steam](https://store.steampowered.com/) eligiendo _Instalar > Juegos > Steam_ en el menú de Omarchy (`Super + Space`).

Una vez instalado, vas a poder abrir Steam con `Super + Space`.

Tené en cuenta que Steam puede tardar 10-20 segundos en arrancar, y no da ninguna señal visual de que está cargando.

 ![gaming-steam](images/gaming-steam.webp)

## Epic Games

Instalá el [Epic Games Launcher](https://launcher.epicgames.com/) eligiendo _Instalar > Juegos > Epic Games_ en el menú de Omarchy (`Super + Space`).

### Fortnite

Fortnite corre en Omarchy con la beta para Linux de Epic, en PC con Intel o AMD y Secure Boot configurado:

1. Configurá [Secure Boot](48-security.md#secure-boot).
2. Instalá el Epic Games Launcher, iniciá sesión e instalá Fortnite.
3. Abrí Fortnite y seguí lo que te pida Easy Anti-Cheat.

Los torneos todavía no están disponibles en la beta para Linux. Mirá [las preguntas frecuentes de la beta para Linux de Epic](https://onlineservices.epicgames.com/news/eac-linux-v2-brings-fortnite-to-linux-in-beta).

## RetroArch

Instalá [RetroArch](https://www.retroarch.com/) eligiendo _Instalar > Juegos > RetroArch_ en el menú de Omarchy (`Super + Space`). Viene con el conjunto completo de núcleos libretro, así que todas las consolas clásicas están cubiertas.

RetroArch viene totalmente preconfigurado con el hermoso shader CRT Royale para ese look retro perfecto. Su menú es un atardecer en pixel art sobre una grilla de neón, dibujado con los colores de tu tema actual, con la carátula al lado de cada juego una vez que escaneaste tus ROM. Si cambiás de tema, el menú lo sigue la próxima vez que abrís RetroArch.

Para arrancar:

1. Poné tus archivos de BIOS en `~/Games/bios` y tus ROMs en `~/Games/roms`.
2. Abrí RetroArch con `Super + Space` escribiendo `retro`.
3. Escaneá la carpeta `~/Games/roms` y listo para jugar.

También podés darle a un juego favorito su propia entrada en el lanzador de aplicaciones con _Instalar > Juegos > Lanzador RetroArch_, que te deja elegir un núcleo y una ROM y saltar directo al juego desde `Super + Space`.

 ![gaming-retroarch](images/gaming-retroarch.webp)

## Xbox Cloud Gaming

Instalá la web app de Xbox Cloud Gaming eligiendo _Instalar > Juegos > Xbox Cloud Gaming_ en el menú de Omarchy (`Super + Space`). Es «solo» una web app del servicio, pero arranca rápido y anda bárbaro a 1080p.

Donde el servicio está disponible, Fortnite se juega gratis por streaming con una cuenta de Microsoft, y los planes de Game Pass con juego en la nube habilitan el resto del catálogo.

 ![gaming-xbox-cloud](images/gaming-xbox-cloud.webp)

## NVIDIA GeForce Now

Instalá el servicio de juegos en la nube [NVIDIA GeForce NOW](https://www.nvidia.com/en-us/geforce-now/) eligiendo _Instalar > Juegos > NVIDIA GeForce NOW_ en el menú de Omarchy (`Super + Space`). Otra gran forma de jugar títulos que no existen de forma nativa en Linux.

 ![gaming-geforce-now](images/gaming-geforce-now.webp)

## Minecraft

Instalá Minecraft eligiendo _Instalar > Juegos > Minecraft_ en el menú de Omarchy (`Super + Space`).

Igual que con Steam, tené en cuenta que después de iniciar sesión o de arrancar puede tardar un rato en aparecer la siguiente pantalla, y no vas a ver ninguna señal mientras esperás.

 ![gaming-minecraft](images/gaming-minecraft.webp)

## Joysticks de Xbox

Los joysticks de Xbox funcionan de entrada. Conectá uno con un cable USB o emparejalo por Bluetooth (`Super + Ctrl + B`).

Si un joystick inalámbrico sigue titilando después de emparejarlo, elegí _Instalar > Juegos > Controles de Xbox_ en el menú de Omarchy (`Super + Space`) si aparece, y después olvidá el joystick y emparejalo de nuevo. Puede que otros dispositivos Bluetooth también haya que emparejarlos de nuevo.

Si instalaste otro kernel o frenaste las actualizaciones del kernel de Omarchy, _Instalar > Juegos > Controles de Xbox_ agrega el soporte Bluetooth para usar con Secure Boot desactivado. Para pasar al driver firmado, volvé a quedarte solo con el kernel de Omarchy, dejá que se actualice y después ejecutá `omarchy install gaming xbox-controllers`.

## Herramientas para juegos

Instalá MangoHud, Gamescope y GameMode de una sola vez eligiendo _Instalar > Juegos > Herramientas_ en el menú de Omarchy (`Super + Space`). Usalos desde las opciones de lanzamiento de un juego en Steam o en otro lanzador: `MANGOHUD=1 %command%` muestra una capa con los FPS y los tiempos de cuadro, `gamemoderun %command%` le da prioridad de CPU al juego, y `gamescope -f -- %command%` lo corre en su propio microcompositor. Después de instalarlos, cerrá sesión y volvé a entrar para que GameMode pueda aplicar sus mejoras de prioridad.

## Moonlight (jugar por streaming desde una PC)

Instalá el [cliente Moonlight](https://github.com/moonlight-stream/moonlight-qt) eligiendo _Instalar > Juegos > Moonlight_ en el menú de Omarchy (`Super + Space`), y vas a poder jugar por streaming desde una PC con Windows que tenga [Sunshine](https://app.lizardbyte.dev/Sunshine/).

Si las dos máquinas están conectadas por cable, el streaming se siente local. Poné la resolución nativa, 120Hz y la tasa de bits al máximo, y podés jugar desde tu escritorio de Omarchy juegos que son solo para Windows, como Valorant o Call of Duty.

También podés convertir una máquina con Omarchy en el host ejecutando `omarchy install service sunshine`, que instala Sunshine y abre los puertos de streaming de Moonlight para tu red local y Tailscale.

## Battle.net

Instalá [Battle.net](https://eu.shop.battle.net/en-us) eligiendo _Instalar > Juegos > Battle.net_ en el menú de Omarchy (`Super + Space`). Eso te da títulos como Diablo, Starcraft y World of Warcraft como una instalación independiente que corre con GE-Proton: no hace falta Steam, Lutris ni Heroic.

 ![gaming-starcraft](images/gaming-starcraft.webp)

## Lutris (juegos de Windows)

Instalá [Lutris](https://lutris.net/) eligiendo _Instalar > Juegos > Lutris_ en el menú de Omarchy (`Super + Space`). Lutris es la forma de jugar juegos de Windows de tiendas como EA y Ubisoft Connect que no tienen su propio instalador más arriba.

La instalación es medio tosca y a veces parece que no pasa nada: tené paciencia, está trabajando en segundo plano.

## Heroic Launcher

Instalá el [Heroic Launcher](https://heroicgameslauncher.com/) eligiendo _Instalar > Juegos > Heroic Launcher_ en el menú de Omarchy (`Super + Space`). Heroic es un lanzador de código abierto para juegos de GOG y Amazon Prime Gaming, y también puede correr tu biblioteca de Epic Games.

Igual que Lutris, puede sentirse lento y tosco al instalar juegos. Dale tiempo.
