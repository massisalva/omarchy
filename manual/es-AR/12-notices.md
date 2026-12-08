# Notificaciones y avisos

Las notificaciones de las apps y del propio Omarchy aparecen en la esquina superior derecha de la pantalla con foco. Los avisos son notificaciones que pedís con un atajo: la fecha y la hora, el estado de la batería y el clima actual.

## Notificaciones

Las notificaciones de una misma app o sitio se apilan en un mazo, así un canal de Slack charlatán no te saca de la pantalla el aviso de que falló tu build. Pasá el mouse por un mazo para desplegarlo; mientras leés, no aparece nada nuevo debajo del puntero. Hacé clic en una tarjeta para ir a donde se originó. Descartala con clic derecho, clic del medio o la ✕.

Las tarjetas ofrecen lo que traen: _Copiar código_ para los códigos de verificación (que quedan fuera del [historial del portapapeles](11-unified-clipboard-history.md) y se borran al minuto), más los botones que agregue la app. Los links en el texto de una notificación se abren con un clic.

### Atajos de las notificaciones

| Atajo | Función |
| --- | --- |
| `Super + ,` | Descartar la notificación más nueva, o abrir lo que señala cuando lo ofrece |
| `Super + Alt + ,` | Descartar solo la última |
| `Super + Shift + ,` | Descartarlas todas |
| `Super + Shift + Alt + ,` | Abrir el historial |
| `Super + Ctrl + ,` | Manejar las notificaciones con el teclado |
| `Super + Ctrl + Alt + ,` | Silenciar las notificaciones, o dejar de silenciarlas |

`Super + Ctrl + ,` te deja usar las notificaciones sin el mouse. Se selecciona la notificación más nueva y sus botones se numeran: apretá un número para usar uno, `Return` para hacer clic en la notificación, `↑` y `↓` para moverte entre notificaciones, `Delete` para descartar una y `Esc` para devolver el teclado. También lo suelta sola después de unos segundos sin actividad.

### Silenciar las notificaciones

`Super + Ctrl + Alt + ,` silencia las notificaciones (no molestar). Mientras está activado no aparece nada, y el indicador de la campana tachada queda en la barra superior para recordarte por qué el escritorio está tan callado. También está en _Acciones > Alternar_ en el menú de Omarchy, con los demás [interruptores](16-toggles-idle-screensaver.md).

Igual pasan tres tipos de mensaje: las confirmaciones del propio Omarchy por algo que acabás de hacer ("Tema cambiado", "Captura guardada"), las alertas críticas mandadas desde la línea de comandos y los códigos de verificación. Las apps de chat que marcan todo como crítico para meterse adelante tuyo no cuentan.

Mientras una ventana está en pantalla completa en esa pantalla, las notificaciones se retienen igual, así no se interrumpe un juego o un video.

Igual no se pierde nada. Volvé a mostrar las últimas, retenidas o no, con `Super + Shift + Alt + ,`. El historial se guarda por un día.

## Avisos con atajo

### Fecha y hora

`Super + Ctrl + Alt + T`

![Un aviso con el día, la hora, la fecha y el número de semana](images/notice-datetime.webp)

### Clima

`Super + Ctrl + Alt + W`

![Un aviso del clima con la temperatura actual, el viento, la humedad y el pronóstico de tres días](images/notice-weather.webp)

La ubicación se detecta a partir de tu dirección IP, que suele ser bastante precisa, aunque no siempre. Podés fijarla con `omarchy weather location --set Malibu`, o ser exacto agregando coordenadas: `omarchy weather location --set Malibu 34.0259,-118.7798`. Ejecutá `omarchy weather location` solo para ver dónde cree que estás, y `--clear` para volver a la detección automática.

Las unidades (°C o °F) siguen el país del lugar fijado, si hay uno guardado, y al elegir una sugerencia de la búsqueda se guarda su país. Desde la terminal, pasá un código de país de dos letras: `omarchy weather location --set Melbourne -37.8136,144.9631 --country AU` deja Melbourne en °C aunque el idioma del sistema sea inglés de EE. UU. Sin un país guardado, las unidades siguen el país que informa el servicio del clima y, si no, el idioma y los formatos del sistema.

### Batería

`Super + Ctrl + Alt + B`

![Un aviso con el porcentaje de batería, el tiempo hasta la carga completa y el consumo](images/notice-battery.webp)
