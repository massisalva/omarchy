# Fuentes

Omarchy usa una sola fuente monoespaciada para todo: la terminal, la barra superior y cualquier otra cosa que la pida. De entrada es JetBrainsMono Nerd Font, salvo en una instalación en chino simplificado, que arranca con Maple Mono CN (mirá más abajo).

![Neovim mostrando código Ruby en JetBrainsMono Nerd Font](images/fonts-jetbrainsmono.webp)

Cambiala en _Apariencia > Fuente_ en el menú de Omarchy (`Super + Space`).

Instalá otras fuentes populares para programar desde _Instalar > Estilo > Fuente_: Cascadia Mono, Meslo LG Mono, Fira Code, Victor Code, Bitstream Vera Mono, Iosevka y Maple Mono CN están a un clic. Vienen en sus versiones Nerd Font, que agregan los glifos de íconos de los que dependen la barra superior y la terminal. Instalar una también pasa todo el sistema a esa fuente, y podés volver atrás cuando quieras en _Apariencia > Fuente_.

## Chino, japonés y coreano

El chino, el japonés y el coreano comparten muchos caracteres pero dibujan algunos de forma distinta, así que el mismo carácter se ve bien para un lector y raro para otro. Elegir uno de estos idiomas en _Configurar > Región > Idioma_, o su método de entrada, configura las formas que corresponden.

Para elegirlas vos, ejecutá `omarchy font cjk` en una terminal con uno de estos:

| Argumento | Formas |
| --- | --- |
| `jp` | Japonesas |
| `kr` | Coreanas |
| `sc` | Chino simplificado |
| `tc` | Chino tradicional (Taiwán) |
| `hk` | Chino tradicional (Hong Kong) |
| `default` | La elección del sistema, que son las formas japonesas |

Hay dos cosas que mantienen sus propias formas, pongas lo que pongas: el texto que una página web o un documento marca con su propio idioma, y todo el escritorio mientras su idioma sea uno de estos tres.

Para una terminal que muestra chino, usá Maple Mono CN. Dibuja ella misma los caracteres Han, cada uno de exactamente dos celdas de ancho, con el mismo estilo que sus letras latinas y sus íconos. Omarchy instalado en chino simplificado arranca con ella, y cambiar de idioma después no cambia la fuente.

Maple Mono CN siempre dibuja los caracteres Han con las formas de China continental. Así que donde sea tu fuente monoespaciada, el texto Han monoespaciado se ve a su manera, y ni el ajuste de formas de arriba ni la etiqueta de idioma de una página cambian eso. Esos solo llegan a las otras fuentes.
