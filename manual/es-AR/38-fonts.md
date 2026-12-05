# Fuentes

Omarchy usa JetBrainsMono Nerd Font como fuente de la terminal y del sistema por defecto, salvo en una instalación en chino simplificado, que arranca con Maple Mono CN (mirá más abajo).

 ![fonts-jetbrainsmono](images/fonts-jetbrainsmono.webp)

La podés cambiar desde _Apariencia > Fuente_ en el menú de Omarchy (`Super + Space`). Eso define la fuente monoespaciada en todos lados: la terminal, la barra y cualquier otra cosa que la pida.

Podés instalar otras fuentes populares para programar desde _Instalar > Estilo > Fuente_ en el menú de Omarchy: Cascadia Mono, Meslo LG Mono, Fira Code, Victor Code, Bitstream Vera Mono, Iosevka y Maple Mono CN están a un clic, en sus versiones Nerd Font para que los glifos de la barra y de la terminal sigan andando. Instalar una también pasa todo el sistema a esa fuente, y podés volver atrás cuando quieras en _Apariencia > Fuente_.

## Chino, japonés y coreano

El chino, el japonés y el coreano comparten muchos caracteres pero dibujan algunos de forma distinta, así que el mismo carácter se ve bien para un lector y raro para otro. Elegir uno de estos idiomas en _Configurar > Región > Idioma_, o su método de entrada, configura las formas que corresponden. Para elegirlas vos, ejecutá `omarchy font cjk jp`, `kr`, `sc`, `tc` (Taiwán) o `hk` (Hong Kong) desde una terminal; `omarchy font cjk default` vuelve a la elección del sistema, que son las formas japonesas. El texto que una página web o un documento marca con su propio idioma, y todo el escritorio mientras esté en uno de estos idiomas, mantienen las formas de ese idioma.

Para una terminal que muestra chino, Maple Mono CN dibuja ella misma los caracteres Han, cada uno de exactamente dos celdas de ancho, con el mismo estilo que sus letras latinas y sus íconos. Omarchy instalado en chino simplificado arranca con ella; cambiar de idioma después no cambia la fuente. Como dibuja los Han ella misma, con las formas de China continental, el ajuste de formas de arriba y el idioma con que una página o un documento marca su texto solo llegan a las fuentes de respaldo: donde Maple Mono es la fuente monoespaciada, los Han del texto monoespaciado se dibujan a su manera.
