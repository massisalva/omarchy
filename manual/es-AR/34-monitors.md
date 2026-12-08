# Monitores

Casi todo lo de tus pantallas se configura en un solo lugar: el panel de pantalla de la barra superior, que abrís haciendo clic en el ícono de pantalla o apretando `Super + Ctrl + D`. Ahí fijás la escala, el brillo, la resolución, la frecuencia de actualización, la rotación y la posición de cada monitor, además del tamaño de texto de todo el escritorio. Este capítulo cubre el panel, los atajos que van con él y el archivo de configuración para las pocas cosas que el panel no alcanza.

![El panel de pantalla con un deslizador de tamaño de texto, botones de escala de 1x a 4x y la disposición de dos monitores](images/monitors-display-panel.webp)

### Escala

La escala es el tamaño con el que se dibuja todo. Omarchy deja que Hyprland elija una escala para cada monitor, así una pantalla de menor densidad no queda forzada a 2x. Si la elección no te convence, por ejemplo en un 4K de 27" o 32", cambiala:

- Elegí una escala en el panel de pantalla (`Super + Ctrl + D`), o
- Recorré las principales (1x, 1.25x, 1.6x, 2x, 3x, 4x) con `Super + /` para subir y `Super + Alt + /` para bajar.

De las dos formas, el cambio se aplica solo al monitor que tiene el foco, así que la pantalla de la notebook y un monitor externo pueden tener cada uno su escala.

Lo que elegís en el panel se guarda para cada monitor físico en `~/.local/state/omarchy/monitors/settings`, así que se mantiene después de reiniciar y sigue al monitor en cualquier puerto o dock donde lo enchufes después.

#### Cuando algunas apps se ven gigantes

Las apps GTK y X11 son la excepción a la escala por monitor. Comparten una sola escala para todas las pantallas, que fija una variable de entorno llamada `GDK_SCALE`, y arrancan dibujadas para una pantalla 2x hasta que elegís una escala en el panel de pantalla. Así que en una pantalla de 1080p o 1440p pueden verse enormes.

El arreglo es elegir 1x para ese monitor en el panel, y después cerrar y volver a abrir las apps gigantes, porque el cambio solo llega a las aplicaciones que se abren después. (¡Podés cerrar todas las ventanas de una con `Ctrl + Alt + Del`!)

Una vez que elegiste una escala, `GDK_SCALE` sigue al monitor con la escala más baja, así que con dos pantallas distintas estas apps se ven un poco chicas en la más densa, en vez de enormes en la otra.

### Agrandar o achicar el texto

La escala del monitor cambia el tamaño de todo. Si lo único que querés es agrandar o achicar el _texto_, usá el deslizador de tamaño de texto del panel de pantalla, o el comando que hay detrás:

```
omarchy display text size 14
```

Acepta un tamaño en píxeles entre 9 y 20, y cambia juntos la shell de Omarchy, las aplicaciones GTK y tu terminal, así todo el escritorio queda proporcionado. Ejecutalo sin argumento para ver el valor actual, y `omarchy display text size reset` para volver al predeterminado. Foot es el único que queda atrás: no tiene forma de recargar su configuración, así que las terminales abiertas mantienen el tamaño viejo hasta que abras una nueva.

### Controlar el brillo

El brillo del monitor se controla con las teclas de función para subir y bajar el brillo. Si mantenés apretado `Shift` mientras las apretás, vas al brillo máximo o mínimo. Las teclas controlan la pantalla que tiene el foco, así que los monitores externos que hablan DDC/CI (el estándar para controlar un monitor por su cable) se ajustan igual que la pantalla de la notebook.

### Extender y duplicar la pantalla de la notebook

Cuando conectás una pantalla externa a la notebook, el escritorio se extiende automáticamente. Podés pasar a duplicar la pantalla con _Extender_ | _Duplicar_ en el panel de pantalla, con _Acciones > Hardware_ en el menú de Omarchy o con `Super + Ctrl + Alt + Delete`. Viene especialmente bien si esa pantalla externa es un proyector y querés mostrar algo mientras trabajás.

Cuando estás extendiendo, al cerrar la tapa de la notebook se apaga sola la pantalla interna, y al abrir la tapa se vuelve a prender. También lo podés controlar a mano con _Acciones > Hardware_ en el menú de Omarchy o con `Super + Ctrl + Delete`.

Lo que pasa al cerrar la tapa depende de la alimentación y de las pantallas:

| Situación | Al cerrar la tapa |
| --- | --- |
| Enchufada, con pantalla externa conectada | La notebook sigue despierta, aunque la pantalla externa se desconecte un momento |
| Enchufada, sin pantalla externa | La notebook se bloquea, pero no se suspende |
| En batería | La notebook se suspende como siempre |

### Acomodar varias pantallas

El panel de pantalla dibuja tus pantallas donde están: arrastrá una contra el costado de otra para moverla ahí, y la disposición se guarda con el resto de los ajustes de cada monitor.

Para lo que el panel no cubre, agregá entradas `hl.monitor` en `~/.config/hypr/monitors.lua`. El archivo trae ejemplos comentados para mantener un monitor apagado, modos que el panel no ofrece, color de 10 bits y frecuencia de actualización variable, y [la documentación de monitores de Hyprland](https://wiki.hypr.land/Configuring/Basics/Monitors/) tiene el resto. Si querés una TUI que te ayude a ubicar varias pantallas, también podés probar [Hyprmon](https://github.com/erans/hyprmon/).

Omarchy nunca edita `monitors.lua`, y lo que elegís en el panel tiene prioridad sobre cualquier regla para el mismo monitor en ese archivo. Si preferís configurar tus monitores solo en ese archivo, agregale `omarchy_monitor_panel_settings = false`, y los cambios del panel van a durar solo hasta que Hyprland se recargue.

### Moverse entre pantallas

Las flechas funcionan entre monitores que comparten un borde en tu distribución. Las pantallas que solo se tocan en una esquina, o que tienen un espacio entre ellas, no son vecinas, así que para pasar de una a otra usá `Ctrl + Alt + Tab`.

| Atajo | Entre monitores |
| --- | --- |
| `Super + Arrow` | Pasa el foco al monitor de ese lado cuando ya no quedan ventanas en esa dirección |
| `Super + Shift + Arrow` | Intercambia con una ventana del monitor de ese lado |
| `Super + Alt + Arrow` | Mete la ventana en un grupo del monitor de ese lado |
| `Super + Shift + Ctrl + Arrow` | Manda la ventana al monitor de ese lado, al espacio de trabajo que está mostrando |
| `Super + Shift + Alt + Arrow` | Manda el espacio de trabajo al monitor de ese lado, conservando su número si está libre |
| `Ctrl + Alt + Tab` / `Ctrl + Alt + Shift + Tab` | Pasa el foco al monitor siguiente o anterior, sin importar la distribución |
| `Super + 1-0`, `Super + Tab`, `Super + Scroll Wheel` | Se quedan en el monitor donde estás |

### Espacios de trabajo en cada monitor

Cada monitor tiene sus propios espacios de trabajo del 1 al 10, así que `Super + 1` siempre es el primer espacio de trabajo del monitor donde estás.

El resto solo lo necesitás si escribís [reglas de espacios de trabajo](https://wiki.hypr.land/Configuring/Basics/Workspace-Rules/) o reglas de ventanas de Hyprland para un monitor en particular. Por detrás, Hyprland sigue numerando los espacios de trabajo entre todos los monitores: la pantalla de la notebook (o el primer monitor) tiene del 1 al 10, el siguiente monitor del 11 al 20, y así, y cada monitor conserva su bloque cada vez que lo enchufás. Usá esos números en tus reglas: el espacio de trabajo 12 es el segundo de tu segundo monitor. `~/.local/state/omarchy/monitors/workspaces` lista qué bloque tiene cada monitor.

### Pantallas de Apple

Si usás una pantalla de Apple, las teclas de brillo comunes del teclado también funcionan solas cuando el foco está en esa pantalla. Eso se hace con el comando `asdcontrol`.

En las máquinas Intel, conectá las pantallas de Apple con un cable Thunderbolt común. En otras máquinas sin Thunderbolt, en general vas a tener que usar un [cable DP + USB-A -> USB-C](https://www.amazon.com/dp/B0BNX7MS6N) para que funcione. Ese cable también es lo que hace que los parlantes y la cámara de un Studio Display anden bien.

Si usás una pantalla Apple 6K XDR, puede que veas una pantalla fantasma en la lista de `hyprctl monitors`. La podés apagar con algo como `hl.monitor({ output = "DP-2", disabled = true })` en `~/.config/hypr/monitors.lua`.

### Qué monitor comprar

Omarchy luce mejor en una pantalla tipo retina, apta para 2x. Es lo que necesitás para tener esas fuentes de programador lindas y nítidas, y es para lo que están optimizadas casi todas las notebooks premium nuevas con pantallas de alta resolución. En el escritorio, eso quiere decir un [Apple Studio Display](https://www.apple.com/studio-display/)/[ProArt PA27JCV](https://www.asus.com/us/displays-desktops/monitors/proart/proart-display-5k-pa27jcv/)/[Samsung S9](https://www.samsung.com/us/computing/monitors/5k/27-viewfinity-s9-5k-monitor-with-thunderbolt-4-matte-display-and-smart-features-ls27c900panxza/)/[Kuycon G27P](https://kuycon.us/monitors/G27P/) de 27" 5K o un [Apple XDR](https://www.apple.com/pro-display-xdr/)/[ProArt PA32QCV](https://www.asus.com/displays-desktops/monitors/proart/proart-display-6k-pa32qcv/)/[Kuycon G32P](https://kuycon.us/monitors/G32P/) de 32" 6K.
