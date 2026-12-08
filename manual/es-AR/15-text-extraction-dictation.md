# Extracción de texto y dictado

Dos formas de conseguir texto sin escribirlo: sacarlo de cualquier cosa que esté en pantalla, o dictarlo.

### Extracción de texto

Apretá `Super + Ctrl + Print Screen` para marcar una zona de la pantalla de la que querés sacar el texto. Tesseract, un motor de OCR (reconocimiento de texto) de código abierto, convierte esa selección en texto en un toque y lo deja en el portapapeles. Después solo apretás `Super + V` para pegar. También está en _Acciones > Capturar_ en el menú de Omarchy, con el resto de las [herramientas de captura](14-screenshots-recording.md).

Viene re bien para sacar direcciones del pie de una imagen o números de teléfono metidos en el encabezado de una web.

![Una notificación que confirma que el texto de la selección se copió al portapapeles](images/text-extraction.webp)

### Dictado

Mantené apretado `Right Alt` y hablá, y el texto dictado aparece en el campo con foco cuando lo soltás. O apretá `Alt + Space` para empezar a dictar y otra vez para terminar.

Hay tres motores de dictado (los programas que hacen la transcripción), y los mismos atajos funcionan con todos. Elegí uno en _Configurar > Predeterminados > Dictado_ en el menú de Omarchy. Al elegir un motor, se instala si hace falta y queda como predeterminado para el dictado.

| Motor | Cómo funciona | Ajustes |
| --- | --- | --- |
| [Superwhisper](https://superwhisper.com/) | El predeterminado en las instalaciones nuevas: procesa en la nube, sin descargar modelos locales | Su propia ventana de ajustes, donde elegís procesamiento en la nube o local. Lo mantiene actualizado `omarchy update` |
| [Voxtype](https://voxtype.io/) | Corre en tu máquina. Carga un modelo base en inglés que ocupa 150 MB | Cambiá el modelo con `voxtype setup model`, y el resto de los ajustes en `~/.config/voxtype/config.toml` |
| [Hex](https://anoma.ly/hex/) | Corre en tu máquina. Descarga su modelo de voz durante la instalación y corre como el servicio de usuario `hex.service` | Abrí su ventana desde el ícono de la bandeja en la barra superior o ejecutando `hex` para cambiar el modelo y otros ajustes |

Ejecutá `omarchy default dictation` para ver cuál está elegido.

Algunas cosas para saber sobre las teclas:

- `Right Alt` también arranca el dictado cuando lo usás junto con otro modificador, así que para los atajos que necesitan Alt usá `Left Alt`.
- En las distribuciones de teclado donde `Right Alt` es AltGr, también cuando es una a la que cambiás, mantenelo apretado solo un momento para dictar. AltGr junto con otra tecla sigue escribiendo su carácter.
- Al elegir Superwhisper se desactiva su atajo nativo de mantener apretado y su atajo nativo para prender y apagar queda en `Ctrl + Alt + Space`, separado de las teclas de grabación de Omarchy. Superwhisper necesita al menos un atajo de grabación propio, y su atajo para cancelar sigue disponible. No hace falta configurar nada de Superwhisper en `~/.config/hypr/`.
- Si configuraste el dictado antes de que `Alt + Space` pasara a ser el predeterminado, puede que todavía tengas `F9` para dictar mientras lo mantenés apretado o `Super + Ctrl + X` para prenderlo y apagarlo. El panel de agentes también usa `Super + Ctrl + X`. Para devolverles esas teclas a las aplicaciones y al panel, sacá los atajos viejos de dictado en _Configurar > Teclado > Atajos de teclado_.

Para tus propios atajos y scripts, usá `omarchy dictation start`, `omarchy dictation stop` y `omarchy dictation toggle`. El motor elegido se encarga de grabar y transcribir.

### Agregar otro motor

Se pueden sumar otros motores sin tocar Omarchy:

- Poné en el `PATH` un ejecutable llamado `omarchy-dictation-<backend>` que acepte `start`, `stop` y `toggle` y responda rápido, con un código de salida distinto de cero si falla. `stop` tiene que funcionar aunque el proveedor esté inactivo o no esté disponible.
- Incluí `omarchy-install-dictation-<backend>` para la instalación; `omarchy default dictation <backend>` lo ejecuta. Configura el proveedor y llama a `omarchy-dictation-use <backend>` cuando la configuración sale bien, lo que detiene el motor anterior y guarda la elección.
- Los nombres de motor usan minúsculas, dígitos y guiones.
- Agregá una entrada al menú Predeterminados con una extensión del menú de Omarchy para llamar a ese selector.
- La integración opcional con el escritorio puede ir en `${XDG_CONFIG_HOME:-$HOME/.config}/<backend>/shortcuts.lua`.
