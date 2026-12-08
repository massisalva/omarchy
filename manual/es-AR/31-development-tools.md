# Herramientas de desarrollo

Omarchy está hecho para programar. Este capítulo cubre los editores, los entornos de lenguajes, Docker y las herramientas de Git que ya vienen instalados o están a un clic en el menú de Omarchy.

## Editores alternativos

Omarchy viene con [Plain](20-guis.md#plain) como editor predeterminado en las instalaciones nuevas y con [Neovim](30-neovim.md) preinstalado, pero si preferís algo más común y conocido, abrí el menú de Omarchy (`Super + Space`) y mirá las opciones en _Instalar > Editor_: VSCode, Grok Build (antes Cursor), Zed, Sublime Text, Helix, Vim y Emacs.

Si no encontrás lo que buscás, fijate en _Instalar > Paquete_ si hay un paquete de Arch, y si no, probá _Instalar > AUR_ para buscar en el AUR, el Arch User Repository de paquetes hechos por la comunidad. Mirá [instalar y quitar software](17-other-packages.md).

El editor `vi` original también viene incluido. Ejecutá `vi filename` para editar un archivo en la terminal.

`VSCode`, `Grok Build`, `VSCodium` y `Helix` pueden seguir el tema del sistema.

Podés definir el editor predeterminado de todo el sistema en _Configurar > Predeterminados > Editor_.

## Entorno

Omarchy te deja configurar un montón de entornos de desarrollo desde la sección _Instalar > Desarrollo_ del menú de Omarchy (`Super + Space`). Obviamente vas a encontrar _Ruby on Rails_, pero también los tres runtimes principales de JavaScript (Node.js, Bun, Deno) y frameworks populares de PHP como Laravel y Symfony. Ah, y también hay Go, Rust, Python, Java, Elixir (con Phoenix), .NET, OCaml, Zig, Clojure y Scala. ¡Es una selección muy amplia!

La mayoría de estos entornos los maneja [Mise](https://mise.jdx.dev/). Es una herramienta que te deja instalar y correr varias versiones de un lenguaje de programación en la misma máquina. Es como rbenv o rvm para Ruby, o virtualenv para Python, pero sirve para un montón de entornos distintos.

Para instalar vos, por ejemplo, Ruby, ejecutarías `mise use -g ruby`, que instala Ruby y además lo deja como predeterminado global. O, si tu proyecto tiene un archivo `.ruby-version`, alcanza con ejecutar `mise i` en la raíz del proyecto.

Mise solo maneja los entornos que configurás desde _Instalar > Desarrollo_ o vos con `mise use`; Omarchy no instala nada por su cuenta con él. `omarchy update` los actualiza junto con el resto de Omarchy, y el alias `mup` actualiza solo las herramientas que maneja Mise.

## Herramientas CLI preinstaladas

`uv`, Node.js y `playwright-cli` (para que los agentes manejen un navegador, usando el Chrome instalado) vienen instalados como paquetes, y `omarchy update` los mantiene al día con el resto del sistema. [Hunk](https://github.com/modem-dev/hunk) y las CLI de GitHub, Basecamp, Cloudflare y HEY están a un clic en _Instalar > CLI_, y los [agentes de programación](32-ai.md), en _Instalar > IA > CLI_.

## Docker

[Docker](https://www.docker.com/) casi no necesita presentación. Te deja correr contenedores aislados, y Omarchy instala todo lo necesario para que funcione bien, incluidos Docker y [Docker Compose](https://docs.docker.com/compose/).

En la línea de comandos usás Docker con `sudo`: `sudo docker ps`, `sudo docker compose up`. Las herramientas gráficas que hablan con Docker, como la [máquina virtual de Windows](24-windows-vm.md), piden autorización cuando la necesitan.

Es porque, por defecto, tu usuario *no* está en el grupo `docker`. Ese grupo equivale en la práctica a root sin contraseña: cualquier cosa que esté en él puede hacer `docker run -v /:/host` y adueñarse de la máquina, así que un solo script o dependencia maliciosa corriendo con tu usuario quedaría a un comando de ser root.

Si querés la comodidad de usar Docker sin `sudo` y entendés lo que eso implica, activalo desde _Configurar > Seguridad > Docker sin sudo_ (o ejecutá `omarchy security sudoless docker`), que te agrega al grupo `docker` después de una advertencia. A partir de ahí, `docker` a secas y el alias `d` funcionan sin `sudo`.

Podés configurar las bases de datos más comunes para desarrollo local en Docker con _Instalar > Desarrollo > Docker DB_ en el menú de Omarchy.

## GitHub CLI

[GitHub CLI](https://cli.github.com/) es `gh`, para trabajar con repositorios, issues y pull requests desde la terminal. _Configurar > Git_ la instala cuando elegís iniciar sesión en GitHub ahí: abre la página de token nuevo de GitHub con el nombre de tu computadora y los permisos justos ya completados, así que solo generás el token y lo pegás. O instalala sola desde _Instalar > CLI > GitHub_. Después, `gh repo clone org/repo` clona un repositorio; ejecutá `gh --help` para ver sus comandos.

[Lazygit](29-tuis.md#lazygit) viene preinstalado para trabajar con Git en sí.
