# Temas

Un tema define los colores y el fondo de todo el sistema de una sola vez. Omarchy trae veintitrés temas hermosos. Podés elegir entre ellos en _Apariencia > Tema_ en el menú de Omarchy (`Super + Space`) o ir directo al selector de temas con `Super + Ctrl + T`.

Cada tema le da estilo al escritorio, la terminal, Neovim, el monitor de actividad (btop), tu navegador (Chrome, Chromium, Edge o Brave) y toda la shell de Omarchy: barra superior, menú, notificaciones, los avisos de volumen y brillo, y la pantalla de bloqueo. En Obsidian, tenés que elegir a mano el tema de Omarchy en _Apariencia > Temas_ dentro de la app.

Los temas traen un conjunto de fondos de pantalla que podés ir cambiando con `Super + Ctrl + W`. Mirá [fondos de pantalla](40-backgrounds.md) para agregar los tuyos.

Podés encontrar todavía más temas en [la página de temas extra](https://omarchy.org/themes/) o incluso [crear tu propio tema](43-making-your-own-theme.md).

### Íconos de las apps

Los íconos del lanzador de apps y del dock se dibujan con los colores de tu tema, así que cambian junto con él. Vienen de un conjunto de íconos, que elegís aparte del tema en _Apariencia > Íconos_, con una vista previa de cada conjunto, igual que cuando elegís un tema:

- _Papercraft_ es el predeterminado: todo lo que viene instalado, dibujado con un mismo estilo. Las apps que se reconocen por su logo, como Chrome, HEY o YouTube, mantienen la forma y toman los colores del tema.
- _Arcade_ dibuja las mismas apps en pixel art de 8 bits, como lo haría una consola de juegos vieja.
- _Original_ muestra cada app con el ícono que le dio quien la hizo.

#### Instalar y armar conjuntos de íconos

Podés instalar un conjunto de íconos que hizo otra persona con _Instalar > Estilo > Íconos_ (u `omarchy icons install <git url>`), y sacarlo de nuevo en _Eliminar > Íconos_. _Actualizar > Íconos extra_ trae la última versión de los conjuntos que tenés instalados.

Para armar el tuyo, poné tus íconos en `~/.config/omarchy/icons/<name>/`, un archivo por app, con el nombre de la línea `Icon=` del archivo `.desktop` de la app (su entrada en el lanzador):

- Un archivo que termina en `.svg` se muestra tal cual.
- Uno que termina en `.svg.tpl` se dibuja con los colores del tema: escribí `{{ icon_main }}`, `{{ icon_mark }}`, `{{ icon_paper }}`, `{{ icon_body }}`, `{{ icon_edge }}`, `{{ icon_ink }}`, `{{ icon_shadow }}`, `{{ icon_red }}` o `{{ icon_orange }}` donde va un color.
- Agregá un `preview.png` para mostrar tu conjunto en el selector. Si no lo tiene, Omarchy arma una vista previa con tus íconos.

El conjunto predeterminado, en `/usr/share/omarchy/icons/papercraft/`, es un buen punto de partida. Para cambiar un solo ícono del conjunto predeterminado, poné tu versión en `~/.config/omarchy/icons/papercraft/`.

### Arranque e inicio de sesión

La pantalla que te pide la contraseña del disco cuando arranca la computadora, y la de inicio de sesión, también siguen el tema. Cada vez que cambiás de tema, toman su fondo, su texto, su color de acento y su rojo, así que no hay un diseño de desbloqueo aparte para elegir. En las Mac con Apple Silicon, la pantalla de la contraseña del disco mantiene el aspecto predeterminado de Omarchy, sea cual sea el tema.

![La pantalla de la contraseña del disco en tres temas, cada una con el logo de Omarchy y el campo de contraseña en los colores de ese tema](images/themes-login.webp)

### Los temas

 ![tokyo-night](../themes/tokyo-night/preview.png)
_Tokyo Night_

 ![catppuccin](../themes/catppuccin/preview.png)
_Catppuccin_

 ![lumon](../themes/lumon/preview.png)
_Lumon_

 ![ethereal](../themes/ethereal/preview.png)
_Ethereal_

 ![everforest](../themes/everforest/preview.png)
_Everforest_

 ![gruvbox](../themes/gruvbox/preview.png)
_Gruvbox_

 ![miasma](../themes/miasma/preview.png)
_Miasma_

 ![hackerman](../themes/hackerman/preview.png)
_Hackerman_

 ![jade-horse](../themes/jade-horse/preview.png)
_Jade Horse_

 ![kanagawa](../themes/kanagawa/preview.png)
_Kanagawa_

 ![nord](../themes/nord/preview.png)
_Nord_

 ![matte-black](../themes/matte-black/preview.png)
_Matte Black_

 ![vantablack](../themes/vantablack/preview.png)
_Vantablack_

 ![ristretto](../themes/ristretto/preview.png)
_Ristretto_

 ![retro-82](../themes/retro-82/preview.png)
_Retro 82_

 ![flexoki-light](../themes/flexoki-light/preview.png)
_Flexoki Light_

 ![rose-pine](../themes/rose-pine/preview.png)
_Rose Pine_

 ![catppuccin-latte](../themes/catppuccin-latte/preview.png)
_Catppuccin Latte_

 ![white](../themes/white/preview.png)
_White_

 ![last-horizon](../themes/last-horizon/preview.png)
_Last Horizon_

 ![lupine](../themes/lupine/preview.png)
_Lupine_

 ![solitude](../themes/solitude/preview.png)
_Solitude_

 ![starship](../themes/starship/preview.png)
_Starship_
