# Web apps

Una web app es un sitio web en su propia ventana sin bordes, con su propia entrada en el menú de Omarchy y en la grilla de aplicaciones y, si querés, su propio atajo. Se siente como una app, pero abajo es tu navegador. Omarchy trae varias de fábrica, y podés agregar cualquier sitio.

## Agregar las tuyas

Agregá una web app con _Instalar > Web app_ en el menú de Omarchy (`Super + Space`). Te va a pedir el nombre de la app, su URL y la URL del ícono, si no lo puede sacar del propio sitio. Hay íconos PNG buenísimos para muchas web apps populares en [Dashboard Icons](https://dashboardicons.com).

Después vas a encontrarla en el menú de Omarchy (`Super + Space`). Para darle un atajo, o cambiar uno de los que ya están, andá a _Configurar > Teclado > Atajos de teclado_.

Si querés sacar una web app, andá a _Eliminar > Web app_ en el menú de Omarchy.

Dos cosas para saber:

- Conviene que inicies sesión en todas tus cuentas con un navegador común antes de usar las web apps. La ventana sin bordes no se lleva bien con 1Password, así que es más fácil haber iniciado sesión antes.
- Cuando estás en una web app, podés copiar la URL actual al portapapeles con `Alt + Shift + L`.

## Las web apps que vienen instaladas

| Web app | Atajo | Qué es |
| --- | --- | --- |
| [HEY](https://www.hey.com/) Email | `Super + Shift + E` (`Super + Shift + Alt + E` para un mail nuevo) | Un servicio de mail que es una gran alternativa para la gente cansada de Gmail, Outlook o Apple Mail. Lo hace [37signals](https://37signals.com/), donde nació Omarchy |
| HEY Calendar | `Super + Shift + C` | El calendario que viene con HEY |
| [Basecamp](https://basecamp.com/) | Menú de Omarchy | Un servicio de gestión de proyectos que ayuda a los equipos chicos a moverse más rápido, con todo en un solo lugar en vez de una mezcla de Trello, Slack, Asana, Notion o lo que sea. También lo hace 37signals |
| [ChatGPT](https://chatgpt.com) | `Super + Shift + A` | El chatbot de IA más popular del mundo |
| [Grok](https://grok.com) | `Super + Shift + Alt + A` | El chatbot de xAI |
| [WhatsApp](https://www.whatsapp.com/) | `Super + Shift + Alt + G` | Uno de los servicios de mensajería más populares del mundo. Se abre con la extensión WhatsApp Slim de Omarchy, que hace que siga tu tema y achica la lista de chats cuando la ventana es angosta |
| Google Messages | `Super + Shift + Ctrl + G` | |
| Google Photos | `Super + Shift + P` | |
| Google Maps | `Super + Shift + S` | |
| Google Contacts | Menú de Omarchy | |
| X | `Super + Shift + X` (`Super + Shift + Alt + X` para un posteo nuevo) | Donde salen primero las noticias |
| [YouTube](https://youtube.com/) | `Super + Shift + Y` | La plataforma de video más popular del mundo |
| [Netflix](https://www.netflix.com/) | Menú de Omarchy | Viene en las instalaciones nuevas |
| [Zoom](https://zoom.us/) | Menú de Omarchy | El sistema de videollamadas más usado en Estados Unidos. Omarchy envuelve el cliente web de Zoom, y los enlaces a reuniones de Zoom se abren directo ahí. Se pueden hacer reuniones de 40 minutos sin cuenta paga |
| [Discord](https://discord.com/) | Menú de Omarchy | Donde se junta la mayoría de las comunidades de videojuegos y de código abierto, incluida [la de Omarchy](https://discord.gg/tXFUdasqhY) |

[Spotify](22-commercial-apps-services.md#spotify) también es una web app, con `Super + Shift + M`. La edición China cambia los servicios que no andan en China continental por otros locales; mirá [abrir aplicaciones](10-hotkeys.md#launching-apps).

## Apps de Microsoft

Elegí _Instalar > Servicio > Microsoft_ para agregar Outlook, Word, Excel, PowerPoint, Teams y OneDrive como web apps. Cada app tiene su propio lanzador y se abre directamente, con las URLs comerciales de Microsoft 365 y el perfil de navegador que ya tenés. Se abren en las mismas ventanas sin bordes que las demás web apps de Omarchy; no instalan el cliente aparte de Teams para Linux.

Sacá el paquete completo con _Eliminar > Servicios > Microsoft_, o apps sueltas con _Eliminar > Web app_. También podés instalar solo las apps que quieras con _Instalar > Web app_.

### Otras nubes de Microsoft y perfiles de trabajo

Para una nube gubernamental o soberana, editá la URL en la línea `Exec=` del lanzador que corresponda en `~/.local/share/applications/`, como `Microsoft Teams.desktop`, con la URL que te dé tu organización. Escribí cualquier `%` literal de esa línea como `%%`. Los cambios se aplican la próxima vez que la abras. Si volvés a ejecutar el instalador del paquete, sus lanzadores vuelven a las URLs predeterminadas.

Para mantener separados los inicios de sesión del trabajo, agregá una carpeta de datos del navegador a la línea `Exec=` de cada lanzador:

```ini
Exec=omarchy-launch-webapp "https://teams.cloud.microsoft/" --user-data-dir=/absolute/path/to/work-browser-profile
```

Reemplazá la carpeta de ejemplo por una ruta absoluta que elijas y usá la misma ruta en los seis lanzadores para que compartan los inicios de sesión del trabajo. Las web apps usan el navegador compatible que tengas elegido en Omarchy, y si el navegador predeterminado no es compatible, usan Chrome y, si no, Chromium.
