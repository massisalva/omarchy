# Ajustes comunes

Estos son los cambios chicos que la gente hace más seguido en el aspecto de Omarchy. Para saber dónde viven los archivos de configuración y cómo funcionan, mirá [archivos de configuración](44-dotfiles.md).

De vez en cuando, una actualización del sistema puede necesitar volver una configuración a su estado original. Si pasa, tus cambios no se pierden: quedan en un archivo `.bak.<timestamp>` al lado del original.

Si rompés algo, podés volver una configuración suelta a su estado original desde _Actualizar > Configuración_ en el menú de Omarchy (`Super + Space`). Si rompés _todo_ en serio, mirá [volver a los valores predeterminados](44-dotfiles.md#resetting-to-the-defaults).

### Mostrar siempre todos los íconos de la bandeja

Por defecto, los íconos de la bandeja, como Dropbox, 1Password o Steam, quedan escondidos detrás de la flechita de la bandeja en la barra superior, que los muestra cuando le pasás el cursor por encima. Si los querés tener siempre a la vista, hacé clic derecho en la flechita para abrir el administrador de íconos de la bandeja y fijá los que querés dejar visibles. También podés ocultar los que no querés ver nunca.

### Esquinas redondeadas en las ventanas

El diseño predeterminado de Omarchy usa esquinas rectas, pero si lo querés suavizar un poco, elegí _Apariencia > Ventanas > Esquinas > Esquinas redondas_ en el menú de Omarchy, o ejecutá `omarchy hyprland corners rounded`. _Esquinas del tema_ vuelve a lo que use el tema.

Para elegir tu propio radio, quedate en _Esquinas del tema_ (`omarchy hyprland corners theme`), porque Redondas y Rectas se cargan después de tu configuración y la pisan. Después sacale el comentario al redondeo en `~/.config/hypr/looknfeel.lua`:

```lua
hl.config({
  decoration = {
    -- Use round window corners.
    rounding = 8,
  },
})
```

### Sacar los espacios entre ventanas

En las pantallas de notebook, hay gente que prefiere no gastar ni un píxel en espacios entre ventanas (ni en una barra superior, que podés ocultar con `Super + Shift + Space`). Sacá todos los espacios y bordes con _Apariencia > Ventanas > Sin separación_ en el menú de Omarchy, o con `Super + Shift + Backspace`. Quedan así hasta que los vuelvas a activar.

### Hacer que las cosas se vean mejor

Omarchy tiene un puñado de ajustes para cuando la pantalla cuesta leerla o está demasiado cargada:

- **Agrandar toda la pantalla.** `Super + Ctrl + Z` hace zoom donde está el puntero, y la vista sigue al puntero cuando lo movés. Apretalo otra vez para más, y `Super + Ctrl + Alt + Z` para volver del todo.
- **Texto más grande en todos lados.** El panel de pantalla de la barra superior tiene un ajuste de tamaño de texto que agranda el texto de los menús y paneles de Omarchy, de las apps y de las terminales, sin agrandar todo lo demás. `omarchy display text size 16` lo hace desde una terminal, y `omarchy display text size reset` vuelve atrás.
- **Todo más grande.** `Super + /` sube la escala de la pantalla y `Super + Alt + /` la baja. Mirá [monitores](34-monitors.md).
- **Sin movimiento.** _Apariencia > Sin animaciones_ en el menú de Omarchy apaga las animaciones, el desenfoque y las sombras.
- **Ventanas sólidas.** _Apariencia > Ventanas > Opacidad > Opacas_ hace que no se vea nada a través de lo que estás leyendo.
- **Dictar en vez de escribir.** Mantené apretado `Right Alt` y hablá. Mirá [dictado](15-text-extraction-dictation.md).

Omarchy no trae lector de pantalla, teclado en pantalla ni teclas especiales (sticky keys).
