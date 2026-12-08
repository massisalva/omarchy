# La barra superior

La franja de arriba de la pantalla es la barra superior. Muestra tus espacios de trabajo, el reloj y el estado del sonido, la red, la batería y lo demás, y cada ícono abre un panel donde cambiás esas cosas. Es la única parte del escritorio que está siempre en pantalla, así que vale la pena saber qué hacen todos esos glifitos.

La barra superior es parte de la shell de Omarchy, el único programa que también dibuja el menú, las notificaciones, los avisos de volumen y brillo y la pantalla de bloqueo. Por eso combina perfecto con todo lo demás y por eso un panel se abre al instante en vez de lanzar una aplicación nueva.

## Qué trae por defecto

La barra superior tiene tres secciones:

- **Izquierda:** el logo de Omarchy (que abre el menú de Omarchy) y los indicadores de espacios de trabajo.
- **Centro:** los [indicadores](#indicators) de estado, el reloj, Elsewhen (un reloj mundial), el clima y una insignia de actualización de Omarchy.
- **Derecha:** la bandeja del sistema (íconos de las apps abiertas), la distribución de teclado, agentes, bluetooth, audio, red, pantalla y energía.

![La izquierda de la barra superior: el logo de Omarchy y los números de los espacios de trabajo](images/top-bar-left.webp)
![El centro de la barra superior: indicadores de estado, el reloj, el reloj mundial y el clima](images/top-bar-center.webp)

![La derecha de la barra superior: la bandeja y después agentes, bluetooth, audio, pantalla, red y energía](images/top-bar-right.webp)

Algunos aparecen solo cuando tienen algo para decir:

- La distribución de teclado aparece solo si configuraste más de una distribución o método de entrada.
- La insignia de actualización aparece solo cuando hay una actualización de Omarchy esperando.
- Un widget de cámara aparece a la derecha mientras la webcam está en uso, con gamma, contraste y saturación para su imagen.
- Un widget del Shure MV7+ aparece a la derecha mientras ese micrófono está conectado.

## A hacer clic

Casi todos los widgets hacen algo con el clic izquierdo, el derecho y el del medio, y varios responden a la rueda del mouse. Esta es la parte que la gente se pierde: en los botones derecho y del medio se esconde mucho de lo bueno.

| Widget | Izquierdo | Derecho | Medio / rueda |
| --- | --- | --- | --- |
| Menú | Menú de Omarchy | Terminal nueva | — |
| Espacios de trabajo | Mostrar ese espacio de trabajo en este monitor | — | Rueda: espacio siguiente/anterior |
| Reloj | Calendario | Cambiar el formato de la etiqueta | Medio: elegir zona horaria |
| Reloj mundial | Panel del reloj mundial | Actualizar | Medio: actualizar |
| Clima | Pronóstico | Clima completo como notificación | Medio: actualizar |
| Audio | Panel de audio | Silenciar | Medio: panel · rueda: volumen |
| Micrófono | Silenciar el micrófono | — | Medio: panel de audio · rueda: volumen de entrada |
| Red | Panel de red | — | — |
| Bluetooth | Panel de Bluetooth | Prender/apagar la radio | — |
| Pantalla | Panel de pantalla | — | Rueda: brillo |
| Energía | Panel de energía | Mostrar/ocultar el porcentaje de batería | — |
| Multimedia | Reproducir/pausar | Portada del disco | Medio: siguiente · rueda: anterior/siguiente |
| Agentes | Panel de agentes | Abrir tu agente | Medio: actualizar el uso |
| Bandeja | Pasá el cursor para abrir el cajón | Derecho en la flechita para administrar | — |
| Actualización de Omarchy | Ejecutar la actualización | — | — |

No todo lo de esa tabla viene en la barra de entrada. El widget de multimedia (lo que está sonando, con el tema y el artista desplazándose) y el widget de micrófono vienen incluidos pero apagados por defecto. Agregalos si los querés, como se explica en [reacomodar la barra](#rearranging-the-bar).

## Los paneles

Al hacer clic en un ícono de la barra se abre un panel, que es una ventanita en serio, con deslizadores, listas y navegación con teclado, no un simple tooltip. Cada uno tiene además su atajo, así nunca tenés que apuntarle a un glifo de 16 píxeles:

| Atajo | Panel |
| --- | --- |
| `Super + Ctrl + A` | Audio |
| `Super + Ctrl + N` | Red |
| `Super + Ctrl + B` | Bluetooth |
| `Super + Ctrl + D` | Pantalla |
| `Super + Ctrl + P` | Energía |
| `Super + Ctrl + Alt + D` | Calendario |
| `Super + Ctrl + Alt + E` | Reloj mundial |
| `Super + Ctrl + X` | Agentes |
| `Super + Ctrl + 1-9` | Abrir/cerrar el panel número n de la sección derecha |

Los paneles no son solo para mirar. Ahí es donde hacés las cosas de verdad:

- **Audio** tiene un deslizador de volumen general, un selector de dispositivo de salida y un mezclador por aplicación, así podés bajarle el volumen a esa pestaña del navegador sin tocar todo lo demás.
- **Red** busca redes Wi-Fi, muestra la intensidad de la señal, se conecta y te deja elegir un proveedor de DNS.
- **Bluetooth** lista tus dispositivos con conectar/desconectar y nivel de batería. Cómo vincular uno nuevo se explica en [sonido y Bluetooth](#sound-and-bluetooth).
- **Energía** muestra la carga, la capacidad y la salud de la batería, y cuánta batería gastó la última suspensión. Grafica las últimas 24 horas de nivel de batería y tiempo enchufada (pasá el cursor por una hora para ver qué consumió) junto con el tiempo de pantalla prendida. También limita la carga para cuidar la batería (con una carga única al 100 % para cuando viajás) y cambia de perfil de energía (recuerda una elección distinta para batería y para enchufado).
- **Pantalla** muestra una pantalla por vez, con su brillo, tamaño de texto, escala, resolución y frecuencia de actualización. Con más de una pantalla, abajo hay un mapa que las muestra todas en sus tamaños relativos: arrastrá una al lado de otra para acomodarlas, hacé clic derecho en una para rotarla, o cambiá toda la configuración entre Extender y Duplicar. Mirá [monitores](34-monitors.md) para más.
- **Reloj** abre una grilla del mes con números de semana ISO y botones para cambiar de mes.
- **Reloj mundial** tiene una fila por ciudad, con su clima y cómo le va yendo el día. La búsqueda encuentra pueblos y ciudades además de zonas horarias, así que Fort Lauderdale es Fort Lauderdale y no Nueva York. Si la línea de arriba nombra la ciudad equivocada, hacé clic y decí dónde estás. Si elegís un lugar con otra zona horaria, el reloj del sistema también se mueve ahí, algo práctico cuando viajás. Pasá el mouse por una ciudad y hacé clic en el botón de persona para decir quién vive ahí: nombres comunes, o usuarios de GitHub con `@` para que aparezcan sus caras.

Todos los paneles se manejan tanto con el teclado como con el mouse: las flechas mueven, `Return` activa, `Tab` pasa al panel de al lado y `Esc` cierra.

`Super + Ctrl + 1-9` cuenta los paneles de izquierda a derecha en la sección derecha, salteando la bandeja porque no tiene panel propio. Así el número coincide con el ícono al que apuntarías.

### Tailscale y Dropbox

Hay dos widgets más que aparecen en la barra solo cuando instalás el servicio correspondiente desde _Instalar > Servicio_, y los dos hacen más que mostrar un estado. Los servicios en sí están en [apps y servicios comerciales](22-commercial-apps-services.md).

El panel de **Tailscale** conecta y desconecta la tailnet (la red privada que Tailscale arma con tus máquinas), cambia de cuenta y elige un nodo de salida, una máquina por la que sale tu tráfico de internet (en esa lista aparecen tanto tus máquinas como las regiones de Mullvad).

También te deja recorrer tus máquinas. Con una elegida, `s` le manda archivos por Taildrop, la transferencia de archivos de Tailscale, que es la forma más rápida de pasar un archivo a tu celular o a otra notebook. `c` copia la IP de la máquina, `n` su nombre y `d` su nombre DNS completo. Si preferís hacer clic, cada máquina tiene también un botón de enviar. Lo mismo desde la terminal es `omarchy tailscale send <machine> [file...]`. Mirá [redes](36-networking.md) para más.

El panel de **Dropbox** se encarga del inicio de sesión, muestra cuánto almacenamiento usaste y lista los archivos sincronizados hace poco.

Si desinstalás cualquiera de los dos servicios, su widget desaparece de la barra.

## Sonido y Bluetooth

Dos paneles cubren todo lo que escuchás y lo que te escucha: Audio con `Super + Ctrl + A` y Bluetooth con `Super + Ctrl + B`. Los dos se abren también desde sus íconos en la barra superior.

### Conectar auriculares, parlantes, mouse y teclados Bluetooth

1. Poné el dispositivo en modo de vinculación. Casi siempre es mantener apretado su botón de encendido o de Bluetooth hasta que titile una luz.
2. Abrí el panel de Bluetooth con `Super + Ctrl + B`. Empieza a buscar apenas se abre. Si el Bluetooth está apagado, primero prendelo en el panel.
3. Buscá el dispositivo en _DISPONIBLES_ y apretá _Vincular_.

Listo. El dispositivo sube a _CONECTADO_, y de ahí en adelante se vuelve a conectar solo cuando lo prendés cerca. Mientras no está, queda en el panel en _VINCULADOS_, donde podés _Conectar_ a mano, _Desconectar_ u _Olvidar_ para empezar de cero.

Si el sonido sigue saliendo por la notebook después de conectar los auriculares, elegilos como salida en el panel de Audio.

### Elegir por dónde sale y entra el sonido

El panel de Audio tiene tres partes:

- _SALIDA_ tiene el volumen y todos los lugares adonde puede ir el sonido: los parlantes de la notebook, unos auriculares, un monitor por HDMI, un parlante Bluetooth. Hacé clic en uno para mandar todo ahí, incluido lo que ya está sonando.
- _ENTRADA_ hace lo mismo con los micrófonos.
- _FUENTES_ lista cada app que está haciendo sonido en este momento, con su propio volumen, así podés bajar una pestaña del navegador o un juego sin tocar lo demás. Aparece solo mientras algo está sonando.

En el teclado, las teclas de volumen y de silencio hacen lo que esperás, y `Alt` con subir o bajar volumen se mueve en pasos más finos. `Shift + Mute` salta a la salida siguiente, que es la forma rápida de pasar de parlantes a auriculares. La tecla de silenciar el micrófono silencia el micrófono.

### Desde la terminal

| Comando | Qué hace |
| --- | --- |
| `omarchy bluetooth status` | Si el Bluetooth está prendido y qué hay conectado |
| `omarchy bluetooth on`, `off`, `toggle` | La radio Bluetooth, que se recuerda entre reinicios |
| `omarchy bluetooth scan` | Buscar dispositivos cercanos |
| `omarchy bluetooth pair "AirPods Pro"` | Vincular, marcar como confiable y conectar un dispositivo, por nombre o dirección |
| `omarchy bluetooth connect`, `disconnect`, `forget` | Lo mismo que los botones del panel |
| `omarchy audio output switch` | Saltar a la salida siguiente |
| `omarchy audio output volume raise`, `lower`, `mute-toggle` | El volumen, o `+1` y `-1` para pasos finos |
| `omarchy audio input mute` | Silenciar o activar el micrófono |

Si el sonido o el Bluetooth dejan de andar del todo, mirá [solución de problemas](50-troubleshooting.md).

## Indicadores

El grupito del centro es el widget de indicadores. Son glifos de estado para los modos que activaste: no molestar, luz nocturna, un [recordatorio](13-reminders.md) pendiente, una grabación de pantalla en curso y mantener activo, más avisos en rojo mientras está activado sudo sin contraseña o el [inicio sin contraseña](49-security.md#passwordless-login). Se prenden cuando el modo está activo y, si no, no molestan. Pasá el cursor justo al lado, donde irían los apagados, y aparecen atenuados, así podés hacer clic en uno para activarlo sin saber su atajo. Hacer clic en uno activo lo desactiva. Hay uno más que solo muestra estado: una sesión remota se prende en rojo mientras alguien está conectado a esta máquina por gliff. Los modos en sí se explican en [interruptores](16-toggles-idle-screensaver.md).

Si preferís que estén siempre visibles, poné `alwaysShow` en `true` en la entrada `omarchy.indicators` del [archivo de configuración](#the-config-file). Y si solo te interesan algunos, listá los que querés en `items`: `["Dnd", "Reminder", "NightLight"]`. Podés tener más de un widget de indicadores, así cada sección muestra un grupo distinto.

## Reacomodar la barra

No hace falta abrir ningún archivo de configuración para mover cosas. Se hace con el mouse:

- **Mover la barra.** Agarrá un pedazo vacío de la barra, cerca del centro, y arrastralo hacia otro borde de la pantalla: la barra se muda ahí. Izquierda, derecha, arriba o abajo, y cada widget se adapta (las barras verticales pasan a versiones compactas, solo con íconos). Hacer clic y mantener apretado arranca el mismo arrastre.
- **Cambiar el fondo.** Hacé doble clic izquierdo en ese mismo espacio vacío para que el fondo de la barra vaya de transparente a cristalino a opaco.
- **Mover un widget.** Arrastrá cualquier widget para reordenarlo o mandarlo a otra sección. Los demás widgets se corren para hacerle lugar donde va a caer.

El medio de la barra es una caja: lo que esté adentro queda centrado como un solo grupo, y los widgets de cada lado se cuelgan de sus bordes. Mientras arrastrás un widget, la caja se ve como un contorno, o como una línea a lo ancho de la barra cuando está vacía, y podés soltarlo adentro o al costado. Cuando el widget va a caer en la caja, la caja se agranda para recibirlo.

Un widget que querés tener a mano pero no siempre a la vista puede ir en el cajón de la bandeja: arrastralo sobre la bandeja y el cajón se abre para recibirlo. Queda ahí, después de los íconos de las aplicaciones, aparece cada vez que se abre el cajón y lo mantiene abierto mientras su panel esté abierto. Arrastralo de vuelta a la barra para devolverlo a su lugar.

Si preferís elegir desde un menú, _Apariencia > Barra de menú_ tiene la posición, y _Fondo de barra_ elige cómo se dibuja la barra: _Barra opaca_, _Barra cristalina_ (translúcida, con lo de atrás desenfocado) o _Barra transparente_.

Todo esto también tiene comandos, que es lo que te conviene para una configuración con [dotfiles](44-dotfiles.md):

```bash
omarchy bar position bottom
omarchy bar background glassy  # opaque, glassy, none, or cycle
omarchy bar move omarchy.weather --section centerBegin --index 0
omarchy bar move omarchy.bluetooth --section tray  # into the tray's drawer
omarchy bar set omarchy.clock format "HH:mm"
omarchy bar defaults          # back to the shipped layout
```

Para agregar o sacar un widget del todo, usá los comandos de plugins. `omarchy plugin list` muestra todos los widgets que conoce la shell con su id, y después:

```bash
omarchy plugin enable omarchy.media --section centerEnd
omarchy plugin disable omarchy.weather
```

## Ocultar la barra

`Super + Shift + Space` oculta la barra y la vuelve a mostrar. Los paneles y los atajos siguen andando, solo recuperás esos píxeles. También está en el menú, en _Apariencia > Barra de menú > Ocultar barra_.

## El archivo de configuración

Todo se guarda en `~/.config/omarchy/shell.json`, bajo la clave `bar`. Acá tenés una versión recortada:

```json
{
  "version": 1,
  "bar": {
    "position": "top",
    "background": "none",
    "layout": {
      "left": [{ "id": "omarchy.menu" }, { "id": "omarchy.workspaces" }],
      "centerBegin": [{ "id": "omarchy.indicators" }],
      "center": [{ "id": "omarchy.clock", "format": "HH:mm" }],
      "centerEnd": [{ "id": "omarchy.weather" }],
      "right": [{ "id": "omarchy.audio" }, { "id": "omarchy.power" }]
    }
  }
}
```

Cada widget es una entrada en uno de los cinco arreglos de `layout`, y sus ajustes van directamente en esa entrada. No hay un archivo de ajustes aparte ni un subobjeto `config`. El `format` del reloj, el `formatAlt` (al que cambia el clic derecho) y el `verticalFormat` están todos ahí mismo, en `{ "id": "omarchy.clock" }`.

`center` es la caja del medio de la barra: todo lo que tenga adentro queda centrado en la pantalla como un solo grupo. `centerBegin` y `centerEnd` se cuelgan a cada lado de la caja, y así el reloj queda clavado en el centro aunque el clima y la insignia de actualización aparezcan y desaparezcan. Si ponés más de un widget en `center`, se centran juntos; si lo dejás vacío, `centerBegin` y `centerEnd` se juntan en el medio de la barra.

Una regla que conviene tener clara: **una vez que tenés tu propio `shell.json`, ese es el que manda**. Hasta que personalices algo, la shell lee el archivo predeterminado de Omarchy. En cuanto arrastrás un widget, ejecutás `omarchy bar` o editás el archivo a mano, pasa a ser tuyo. Omarchy no mezcla sus valores predeterminados con tu archivo, así que los widgets predeterminados nuevos de futuras versiones de Omarchy no van a aparecer solos en tu barra. `omarchy bar defaults` vuelve a poner la distribución original cuando quieras empezar de cero.

El mismo archivo también guarda tus tiempos de inactividad en el nivel superior, fuera de la clave `bar`. Mirá [inactividad](16-toggles-idle-screensaver.md#idle).
