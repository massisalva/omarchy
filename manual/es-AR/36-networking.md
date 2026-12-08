# Redes

Para conectarte al Wi-Fi, hacé clic en el ícono de red de la [barra superior](09-the-top-bar.md) o apretá `Super + Ctrl + N`. Ese panel busca redes Wi-Fi, muestra la intensidad de la señal y se conecta. Ethernet no necesita absolutamente nada: enchufás el cable y anda.

Si preferís quedarte en la terminal, `nmtui` te da los mismos controles, y también hay un grupo de comandos `omarchy network`, que se explica [más abajo](#networking-from-the-terminal). Detrás de todo está NetworkManager, el servicio de red estándar de Linux.

## Iniciar sesión en el Wi-Fi de hoteles y aeropuertos

Los hoteles, aeropuertos y cafés muchas veces te dejan conectarte a su Wi-Fi pero bloquean internet hasta que inicies sesión o aceptes sus términos en una página web. Omarchy se da cuenta cuando una red hace eso.

1. Conectate a la red como siempre desde el panel de red (`Super + Ctrl + N`).
2. La red queda marcada con _Se requiere iniciar sesión_, y el panel muestra un botón _Iniciar sesión en la red_. Hacé clic.
3. La página de inicio de sesión de la red se abre en una ventanita flotante. Iniciá sesión o aceptá los términos.
4. La ventana se cierra sola cuando ya tenés internet.

Si usás un nodo de salida de [Tailscale](#tailscale), Omarchy lo pausa mientras iniciás sesión, porque la página de inicio de sesión no se puede alcanzar a través del túnel, y vuelve a prender el mismo nodo de salida cuando ya tenés internet. Una notificación te avisa cuando hace las dos cosas.

Si en cambio el panel dice _Acceso limitado a internet_, la red no tiene una página de inicio de sesión para ofrecer. Estás conectado, pero internet detrás de esa red no responde.

## Compartir tu Wi-Fi

En vez de dictar una contraseña larguísima, abrí _Configurar > Red > Código QR_ en el menú de Omarchy (`Super + Space`) mientras estás conectado al Wi-Fi. Eso muestra en pantalla un código QR que cualquier cámara de celular puede escanear para conectarse. Es una de esas cosas que, una vez que sabés que existen, usás más de lo que pensabas.

Si de verdad necesitás la contraseña en sí, `omarchy network password <interface>` la muestra.

## Wi-Fi del trabajo y de la facultad

Para eduroam o el Wi-Fi del trabajo, seguí las instrucciones de configuración para Linux de tu institución. Usá el perfil de conexión que te den, o configurá en NetworkManager el método de autenticación, el certificado de confianza y el nombre del servidor que indiquen.

El panel de red de Omarchy y su comando de Wi-Fi pueden crear un perfil PEAP/MSCHAPv2 a partir de un usuario y una contraseña. Los dos dejan vacíos los ajustes del certificado del servidor, así que tu computadora no puede comprobar que la red sea de tu institución.

## Redes ocultas

Una red que no anuncia su nombre no aparece en la lista, así que te conectás por nombre desde la terminal:

```
nmcli --ask device wifi connect "Basement" hidden yes
```

Si te lo pide, escribí la contraseña del Wi-Fi. NetworkManager guarda la conexión para la próxima.

## Una IP fija por Ethernet

Ethernet obtiene su dirección automáticamente. Si necesitás una fija, por ejemplo para un servidor o una red sin DHCP, configurala desde la terminal:

```
omarchy network ethernet static 192.168.1.50/24 --gateway 192.168.1.1 --dns 1.1.1.1
```

`omarchy network ethernet dhcp` vuelve a la dirección automática, y `omarchy network ethernet status` muestra la velocidad del enlace y la dirección actual. Si configurás el DNS con `--dns`, el perfil cableado conserva ese ajuste. Para volver al DNS automático en todo el sistema, elegí _Configurar > Red > DNS > DHCP_.

## La red desde la terminal

Todo lo que hace el panel de red tiene un comando, que es también lo que usa tu agente:

| Comando | Qué hace |
| --- | --- |
| `omarchy network wifi status` | Radio, conexión, señal, banda e IP |
| `omarchy network wifi list --rescan` | Redes cercanas (`--known` para las guardadas) |
| `omarchy network wifi connect <ssid>` | Conectarse a una red |
| `omarchy network wifi disconnect` | Desconectarse de la red actual |
| `omarchy network wifi forget <ssid>` | Borrar una red guardada |
| `omarchy network wifi on`, `off`, `toggle` | La radio Wi-Fi |
| `omarchy network ethernet status` | Interfaces cableadas, velocidad del enlace e IP |
| `omarchy network ethernet static`, `dhcp` | Dirección fija o automática |

Agregale `--json` a la mayoría para tener una salida que un script pueda leer.

## DNS

Omarchy usa el DNS que tu red entrega por DHCP. Lo podés cambiar para toda la máquina en _Configurar > Red > DNS_, donde Cloudflare y Google están a un clic. Elegí _Personalizado_ para escribir tus propios servidores.

Desde la terminal, `omarchy dns` muestra el proveedor actual y `omarchy dns Cloudflare` configura uno.

## Fijar la banda del Wi-Fi

Si tu router pone 2.4 GHz, 5 GHz y 6 GHz bajo el mismo nombre de red, a veces tu notebook se queda pegada a la más lenta. `omarchy network band` muestra en qué banda estás, y `omarchy network band 5` la fija. Usá `auto` para que vuelva a elegir sola.

Esto fija la banda, no un punto de acceso en particular, así que te seguís moviendo entre puntos de acceso con normalidad.

## ¿Qué tan rápida es?

_Acciones > Medir velocidad > Velocidad de red_ mide tu velocidad real de subida y de bajada con un par de indicadores. Desde la terminal es `omarchy network speedtest down` o `up`. Mide contra el servicio propio de Omarchy y cuenta solo sus transferencias de prueba, así que otras descargas que corran al mismo tiempo pueden bajar el resultado, pero no se suman a él. (En ese mismo menú, al lado, hay una prueba de velocidad de disco, por si estás midiendo el otro cuello de botella.)

## Cambiarle el nombre a tu computadora

El nombre de tu computadora es lo que ven las otras máquinas en la red y en Tailscale. Lo elegiste durante la configuración, y lo cambiás con _Configurar > Red > Nombre del equipo_ en el menú de Omarchy, o con `omarchy setup hostname workshop` en una terminal.

Un nombre puede usar letras, números y guiones, hasta 63 caracteres, y no puede empezar ni terminar con guion.

## El firewall

El firewall viene activado por defecto y bloquea todo el tráfico entrante, con una excepción: el puerto 53317, para que el envío de archivos de LocalSend (mirá [apps de escritorio](20-guis.md)) funcione de entrada.

SSH, para entrar a esta máquina de forma remota, está apagado hasta que lo activás con _Configurar > Seguridad > SSH > Permitir accesos_, que arranca el servicio, abre el puerto 22 con límite de conexiones contra ataques de fuerza bruta y autoriza una clave. Docker también está restringido, para que los contenedores no queden expuestos al mundo por accidente. Mirá [seguridad](49-security.md#the-firewall) para la historia completa.

## Tailscale

[Tailscale](https://tailscale.com/) es una VPN en malla que hace fácil y seguro llegar a todas tus computadoras y servidores por internet. Instalalo con _Instalar > Servicio > Tailscale_.

Eso te da un panel de Tailscale en la barra superior, que conecta y desconecta tu tailnet (el nombre que le da Tailscale a tu red privada de máquinas), cambia de cuenta y elige un nodo de salida. En esa lista aparecen tus propias máquinas y las regiones de Mullvad.

El panel también te deja recorrer tus máquinas, y ahí es donde vive Taildrop, el envío de archivos de Tailscale:

| Tecla | Sobre la máquina elegida |
| --- | --- |
| `s` | Mandarle archivos |
| `c` | Copiar su IP |
| `n` | Copiar su nombre |
| `d` | Copiar su nombre DNS completo |

El equivalente en la terminal es `omarchy tailscale send <machine> [file...]`. Los archivos que te manden llegan solos a `~/Downloads`, y la notificación que avisa que llegó algo se queda hasta que hacés clic para abrirlo o la descartás, así que un archivo que llegó mientras no estabas sigue ahí cuando volvés.

Al instalarlo también se agrega una web app para la consola de administración de Tailscale.

## Otras VPN

Tailscale y NordVPN tienen instaladores en _Instalar > Servicio_ (mirá [apps y servicios comerciales](22-commercial-apps-services.md)). Para una VPN que te da tu empleador o tu proveedor como archivo de configuración, usás NetworkManager directamente desde la terminal. El panel de red no lista las conexiones VPN, así que prenderlas y apagarlas también se hace ahí.

**WireGuard** no necesita instalar nada. Con el archivo `.conf` que te dieron:

```
nmcli connection import type wireguard file ~/Downloads/work.conf
nmcli connection up work
nmcli connection down work
```

La conexión toma el nombre del archivo. NetworkManager activa la conexión automática para el túnel importado. Si querés arrancarla a mano, ejecutá `nmcli connection modify work connection.autoconnect no`. Guardá el archivo de configuración original en privado, porque contiene tu clave privada.

**OpenVPN** necesita primero el plugin de NetworkManager, que no viene preinstalado:

```
omarchy pkg add networkmanager-openvpn
nmcli connection import type openvpn file ~/Downloads/work.ovpn
nmcli --ask connection up work
```

`--ask` te pide el usuario y la contraseña si la VPN los necesita. `nmtui` también puede prender y apagar cualquiera de las dos, en _Activate a connection_.

## Cuando deja de andar

Antes de reiniciar, probá reiniciar solo la parte que está fallando: _Actualizar > Hardware > Wi-Fi_ en el menú de Omarchy. Mirá [solución de problemas](50-troubleshooting.md#wi-fi-bluetooth-audio-or-the-trackpad-just-stopped-working).

Para comprobar si el hardware de Wi-Fi y Bluetooth funciona, ejecutá `omarchy rollcall`. Mirá [¿anda todo mi hardware?](50-troubleshooting.md#is-all-my-hardware-working).
