# Navegadores

Omarchy viene con [Google Chrome](https://www.google.com/chrome/) como navegador predeterminado. Lo abre `Super + Shift + Return` (o `Super + Shift + B`), y `Super + Shift + Alt + B` abre una ventana privada. Tiene un tema que combina con el resto del sistema, y es dentro de lo que corre cada [web app](19-web-apps.md).

![Google Chrome con el tema de Omarchy mostrando omarchy.org](images/browsers-chrome.webp)

Chrome se abre directo en una ventana del navegador: no hay pantalla de bienvenida ni pedido de inicio de sesión, no se le mandan a Google estadísticas de uso ni informes de fallos, y los avisos de privacidad de anuncios están desactivados. Igual podés iniciar sesión en tu cuenta de Google desde el botón de perfil cuando quieras sincronizar.

Si Chrome no te convence, no estás obligado a usarlo. En _Instalar > Navegador_, en el menú de Omarchy, vas a encontrar [Chromium](https://www.chromium.org/) (la versión simple de código abierto de la que sale Chrome), Edge, Brave, Brave Origin, Firefox, [Zen](https://zen-browser.app/) y [Ladybird](https://ladybird.org/) (Edge solo en máquinas x86). Elegí uno y Omarchy lo instala, lo configura con valores razonables y le aplica tu tema actual.

## Hacerlo predeterminado

Instalar un navegador no lo convierte en el predeterminado. Para cambiarlo, andá a _Configurar > Predeterminados > Navegador_ y elegí uno. El predeterminado actual está marcado con un tilde, y si elegís un navegador que todavía no tenés, primero se instala.

Desde la terminal es:

```bash
omarchy default browser firefox
```

Ejecutalo sin argumento y te dice cuál es el predeterminado. Esto define el predeterminado de todo el sistema, así que no son solo los atajos de Omarchy los que siguen el cambio. Cualquier cosa que abra un enlace, desde una app de chat hasta un comando de terminal, va al navegador que elegiste.

## Copiar URL y descargar video

Los navegadores de la familia Chromium (el propio Chromium, Chrome, Edge, Brave y Brave Origin) vienen con tres extensiones de Omarchy: dos que se salen del navegador y llegan al resto del sistema, y una que ordena WhatsApp.

**Copy URL** copia la dirección de la pestaña actual al portapapeles con `Alt + Shift + L`. Es más rápido que hacer clic en la barra de direcciones y copiar, y como pasa por el portapapeles del sistema y no por el del navegador, te llega una notificación de Omarchy que lo confirma y la URL queda disponible al instante en el [historial del portapapeles](11-unified-clipboard-history.md) y en todas las demás apps. También tiene un botón en la barra de herramientas, si preferís hacer clic.

**Download Video** baja el video que se está reproduciendo en la página que estás mirando con `Alt + Shift + D`. Le pasa la URL a [yt-dlp](https://github.com/yt-dlp/yt-dlp), así que funciona en mucho más que YouTube, y la descarga va a `~/Videos`. El progreso aparece en el mismo indicador en pantalla que usan el volumen y el brillo, que se actualiza ahí mismo en vez de apilar notificaciones. Definí `OMARCHY_YTDLP_DIR` si preferís que los archivos vayan a otro lado. Mirá las [preguntas frecuentes](51-faq.md) para saber dónde poner las variables de entorno.

Las dos extensiones hablan con Omarchy a través de un pequeño ayudante que se instala junto con el navegador. Esa es la pieza que hace que el video de una página web termine en tu carpeta personal y que una URL termine en tu historial del portapapeles, algo que una extensión común no puede hacer sola.

**WhatsApp Slim** hace que WhatsApp Web siga el tema del sistema y achica su lista de chats cuando la ventana es angosta.

Son solo para la familia Chromium. Firefox y Zen no las tienen.

## Firefox y Zen

Firefox y Zen son otra familia, así que reciben otro trato: Omarchy los configura con valores razonables y los pasa a modo Wayland nativo (Wayland es el sistema gráfico sobre el que corre Omarchy), que es lo que querés para el escalado fraccional y un desplazamiento suave con el touchpad.

No tienen las extensiones de Chromium de arriba, y Omarchy no les aplica el tema, así que esas partes de la experiencia las tenés que configurar vos.

## Ladybird

Ladybird es un navegador escrito desde cero, con su propio motor en vez del de Chromium o Firefox. Todavía está en alfa, así que contá con sitios que todavía no andan, y Omarchy lo instala tal como viene: sin extensiones, sin tema y sin políticas. Tampoco tiene ventana privada, así que `Super + Shift + Alt + B` lo abre con un perfil temporal que se borra cuando lo cerrás. Las [web apps](19-web-apps.md) siguen corriendo en Chrome o Chromium.

## Volver a sacarlo

Cualquiera de estos navegadores, Chrome incluido, se puede sacar en _Eliminar > Navegador_. Después, los enlaces se abren en Chrome o Chromium si el otro sigue instalado.
