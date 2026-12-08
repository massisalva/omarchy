# Juegos

Omarchy no es solo para la _pRoDUcTiViDaD_, también es para divertirse, ¿y qué hay más divertido que jugar? Gracias al trabajo increíble de Valve con [la capa de compatibilidad Proton](https://en.wikipedia.org/wiki/Proton_(software)), que permite correr juegos de Windows en Linux, hoy hay decenas de miles de juegos modernos que se pueden jugar acá. Ah, ¿sabías que la [Steam Deck](https://store.steampowered.com/steamdeck/) en realidad corre Arch?

Todos los instaladores de juegos están en _Instalar > Juegos_ en el menú de Omarchy (`Super + Space`), y _Eliminar > Juegos_ deshace cualquiera de ellos. Una vez instalado, cada uno se abre escribiendo su nombre ahí, como cualquier otra app.

| Instalador | Para qué sirve | Máquinas |
| --- | --- | --- |
| [Steam](#steam) | Tu biblioteca de Steam, con los juegos de Windows corriendo con Proton | Todas |
| [Epic Games](#epic-games) | El Epic Games Launcher, Fortnite incluido | Solo x86 |
| [Battle.net](#battlenet) | Diablo, Starcraft, World of Warcraft | Solo x86 |
| [Lutris](#lutris-windows-games) | Juegos de Windows de tiendas como EA y Ubisoft Connect | Solo x86 |
| [Heroic Launcher](#heroic-launcher) | GOG, Amazon Prime Gaming y tu biblioteca de Epic | Solo x86 |
| [RetroArch](#retroarch) | Emulación de las consolas clásicas | Todas |
| [Minecraft](#minecraft) | Minecraft | Solo x86 |
| [Xbox Cloud Gaming](#xbox-cloud-gaming) | Juego en la nube de Microsoft | Todas |
| [NVIDIA GeForce NOW](#nvidia-geforce-now) | Juego en la nube de NVIDIA | Solo x86 |
| [Moonlight](#moonlight-game-streaming-from-a-pc) | Streaming desde tu propia PC gamer | Todas |
| [Herramientas para juegos](#gaming-tools) | MangoHud, Gamescope y GameMode | Todas |
| [Controles de Xbox](#xbox-controllers) | Un arreglo para joysticks inalámbricos que no se emparejan | Todas |

Mientras un juego tiene el foco, el puntero del mouse no molesta: se esconde después de un par de segundos quieto y vuelve cuando movés el mouse. Viene bien cuando jugás con joystick.

## Steam

Instalá [Steam](https://store.steampowered.com/) con _Instalar > Juegos > Steam_.

Tené en cuenta que Steam puede tardar 10-20 segundos en arrancar, y no da ninguna señal visual de que está cargando.

![La tienda de Steam corriendo en Omarchy](images/gaming-steam.webp)

## Epic Games

Instalá el [Epic Games Launcher](https://launcher.epicgames.com/) con _Instalar > Juegos > Epic Games_.

### Fortnite

Fortnite corre en Omarchy con la beta para Linux de Epic, en PC con Intel o AMD y Secure Boot configurado:

1. Configurá [Secure Boot](49-security.md#secure-boot).
2. Instalá el Epic Games Launcher, iniciá sesión e instalá Fortnite.
3. Abrí Fortnite y seguí lo que te pida Easy Anti-Cheat.

Los torneos todavía no están disponibles en la beta para Linux. Mirá [las preguntas frecuentes de la beta para Linux de Epic](https://onlineservices.epicgames.com/news/eac-linux-v2-brings-fortnite-to-linux-in-beta).

## Battle.net

Instalá [Battle.net](https://eu.shop.battle.net/en-us) con _Instalar > Juegos > Battle.net_. Eso te da títulos como Diablo, Starcraft y World of Warcraft como una instalación independiente que corre con GE-Proton (una versión de Proton hecha por la comunidad), así que no hace falta Steam, Lutris ni Heroic.

![StarCraft corriendo con Battle.net](images/gaming-starcraft.webp)

## Lutris (juegos de Windows)

Instalá [Lutris](https://lutris.net/) con _Instalar > Juegos > Lutris_. Lutris es la forma de jugar juegos de Windows de tiendas como EA y Ubisoft Connect que no tienen su propio instalador acá.

La instalación es medio tosca y a veces parece que no pasa nada. Tené paciencia, está trabajando en segundo plano.

## Heroic Launcher

Instalá el [Heroic Launcher](https://heroicgameslauncher.com/) con _Instalar > Juegos > Heroic Launcher_. Heroic es un lanzador de código abierto para juegos de GOG y Amazon Prime Gaming, y también puede correr tu biblioteca de Epic Games.

Igual que Lutris, puede sentirse lento y tosco al instalar juegos. Dale tiempo.

## RetroArch

Instalá [RetroArch](https://www.retroarch.com/) con _Instalar > Juegos > RetroArch_. Viene con el conjunto completo de núcleos libretro (los emuladores en sí), así que todas las consolas clásicas están cubiertas.

RetroArch viene totalmente preconfigurado con el hermoso shader CRT Royale para ese look retro perfecto. Su menú es un atardecer en pixel art sobre una grilla de neón, dibujado con los colores de tu tema actual, con la carátula al lado de cada juego una vez que escaneaste tus ROM. Si cambiás de tema, el menú lo sigue la próxima vez que abrís RetroArch.

Para arrancar:

1. Poné tus archivos de BIOS en `~/Games/bios` y tus ROMs en `~/Games/roms`.
2. Abrí RetroArch apretando `Super + Space` y escribiendo `retro`.
3. Escaneá la carpeta `~/Games/roms` y listo para jugar.

También podés darle a un juego favorito su propia entrada en el menú de Omarchy con _Instalar > Juegos > Lanzador RetroArch_, que te deja elegir un núcleo y una ROM y saltar directo al juego desde `Super + Space`.

![Un juego arcade corriendo en RetroArch con un filtro de pantalla CRT](images/gaming-retroarch.webp)

## Minecraft

Instalá Minecraft con _Instalar > Juegos > Minecraft_.

Igual que con Steam, después de iniciar sesión o de arrancar puede tardar un rato en aparecer la siguiente pantalla, y no vas a ver ninguna señal mientras esperás.

![El lanzador de Minecraft](images/gaming-minecraft.webp)

## Xbox Cloud Gaming

Instalá la web app de Xbox Cloud Gaming con _Instalar > Juegos > Xbox Cloud Gaming_. Es "solo" una web app del servicio, pero arranca rápido y anda bárbaro a 1080p.

Donde el servicio está disponible, Fortnite se juega gratis por streaming con una cuenta de Microsoft, y los planes de Game Pass con juego en la nube habilitan el resto del catálogo.

![La biblioteca de Xbox Cloud Gaming](images/gaming-xbox-cloud.webp)

## NVIDIA GeForce NOW

Instalá el servicio de juegos en la nube [NVIDIA GeForce NOW](https://www.nvidia.com/en-us/geforce-now/) con _Instalar > Juegos > NVIDIA GeForce NOW_. Otra gran forma de jugar títulos que no existen de forma nativa en Linux.

![La biblioteca de juegos de NVIDIA GeForce NOW](images/gaming-geforce-now.webp)

## Moonlight (jugar por streaming desde una PC)

Instalá el [cliente Moonlight](https://github.com/moonlight-stream/moonlight-qt) con _Instalar > Juegos > Moonlight_, y vas a poder jugar por streaming desde una PC con Windows que tenga [Sunshine](https://app.lizardbyte.dev/Sunshine/).

Si las dos máquinas están conectadas por cable, el streaming se siente local. Poné la resolución nativa, 120Hz y la tasa de bits al máximo, y podés jugar desde tu escritorio de Omarchy juegos que son solo para Windows, como Valorant o Call of Duty.

También podés convertir una máquina con Omarchy en el host ejecutando `omarchy install service sunshine`, que instala Sunshine y abre los puertos de streaming de Moonlight para tu red local y Tailscale.

## Herramientas para juegos

Instalá MangoHud, Gamescope y GameMode de una sola vez con _Instalar > Juegos > Herramientas_. Se usan desde las opciones de lanzamiento de un juego en Steam o en otro lanzador:

| Opción de lanzamiento | Qué hace |
| --- | --- |
| `MANGOHUD=1 %command%` | Muestra una capa con los FPS y los tiempos de cuadro |
| `gamemoderun %command%` | Le da prioridad de CPU al juego |
| `gamescope -f -- %command%` | Corre el juego a pantalla completa en su propio microcompositor, aislado del escritorio |

Después de instalarlos, cerrá sesión y volvé a entrar para que GameMode pueda aplicar sus mejoras de prioridad.

## Notebooks con dos GPU

Algunas notebooks gamer, como la ASUS ROG Zephyrus G14, tienen una GPU integrada que gasta poco y otra dedicada para juegos. En esas, el menú de Omarchy tiene un interruptor en _Acciones > Hardware_ (`Super + Ctrl + H`):

- _Pasar a iGPU_ usa solo la GPU integrada y deja apagada la dedicada. Es la opción para que dure la batería.
- _Pasar a dGPU_ vuelve al modo híbrido, donde la GPU dedicada queda disponible para los juegos.

Solo se muestra la del modo en el que no estás. Al elegirla te pide confirmar y después reinicia, porque el cambio se aplica recién en un arranque nuevo. La primera vez también instala `supergfxctl`, la herramienta que hace el cambio.

Desde una terminal, `omarchy device gpu hybrid` hace lo mismo. En una máquina con una sola GPU, la opción directamente no está en el menú.

## Controles de Xbox

Los joysticks de Xbox funcionan de entrada. Conectá uno con un cable USB o emparejalo por Bluetooth (`Super + Ctrl + B`).

Si un joystick inalámbrico sigue titilando después de emparejarlo, elegí _Instalar > Juegos > Controles de Xbox_ si aparece, y después olvidá el joystick y emparejalo de nuevo. Puede que otros dispositivos Bluetooth también haya que emparejarlos de nuevo.

Si instalaste otro kernel o frenaste las actualizaciones del kernel de Omarchy, _Instalar > Juegos > Controles de Xbox_ agrega un soporte Bluetooth que solo funciona con [Secure Boot](49-security.md#secure-boot) desactivado. Para pasar al driver firmado, volvé a quedarte solo con el kernel de Omarchy, dejá que se actualice y después ejecutá `omarchy install gaming xbox-controllers`.
