# Extracción de texto y dictado

### Extracción de texto

Apretá `Super + Ctrl + PrtScr` para marcar una zona de la pantalla de la que querés sacar el texto. El modelo OCR de código abierto tesseract convierte esa selección en texto en un toque y lo deja en el portapapeles. Después solo apretás `Super + V` para pegar.

Viene re bien para sacar direcciones del pie de una imagen o números de teléfono metidos en el encabezado de una web.

 ![text-extraction](images/text-extraction.webp)

### Dictado

En las instalaciones nuevas, [Superwhisper](https://superwhisper.com/) es el motor de dictado predeterminado: procesa en la nube, sin descargar modelos locales. Elegí entre Superwhisper, [Voxtype](https://voxtype.io/) y [Hex](https://anoma.ly/hex/) en _Configurar > Predeterminados > Dictado_ en el menú de Omarchy. Al elegir un motor, se instala si hace falta y queda como predeterminado para el dictado. Voxtype carga un modelo base en inglés que ocupa 150 MB; cambiá el modelo con `voxtype setup model` y el resto de los ajustes en `~/.config/voxtype/config.toml`. Superwhisper abre sus ajustes para que elijas procesamiento en la nube o local, y OPR mantiene la aplicación actualizada. Hex descarga su modelo de voz local durante la instalación y corre como el servicio de usuario `hex.service`; abrí su ventana desde el ícono de la bandeja en la barra o ejecutando `hex` para cambiar el modelo y otros ajustes.

Dictás manteniendo apretado `Right Alt`, o prendiéndolo y apagándolo con `Alt + Space`, y el texto dictado aparece en el campo que tenga el foco. Estos atajos usan el motor que elegiste. Right Alt también arranca el dictado cuando lo usás en una combinación con modificadores; para esas combinaciones usá Left Alt. En las distribuciones de teclado donde Right Alt es AltGr, también cuando es una a la que cambiás, mantenelo apretado solo un momento para dictar; AltGr junto con otra tecla sigue escribiendo su carácter. Las instalaciones anteriores a que `Alt + Space` pasara a ser el predeterminado conservan `F9` para dictar mientras lo mantenés apretado y `Super + Ctrl + X` para prenderlo y apagarlo, agregados en `~/.config/hypr/bindings.lua`, donde ese `Super + Ctrl + X` ocupa el lugar del panel de agentes; sacalos de ahí para devolverles esas teclas a las aplicaciones y al panel.

Los mismos atajos funcionan con todos los motores. Elegí el tuyo en Configurar > Predeterminados > Dictado. El instalador del motor lo configura y guarda tu elección. Ejecutá `omarchy default dictation` para ver cuál está elegido. La elección se guarda en `~/.config/omarchy/defaults/dictation`. Las instalaciones nuevas eligen Superwhisper automáticamente.

Omarchy carga solo la integración con el escritorio del motor elegido. No hace falta configurar nada de Superwhisper en `~/.config/hypr/`.

Los atajos y scripts propios pueden usar `omarchy dictation start`, `omarchy dictation stop` y `omarchy dictation toggle`. El motor elegido se encarga de grabar y transcribir. Al elegir Superwhisper se desactiva su atajo nativo de mantener apretado y su atajo nativo para prender y apagar queda en `Ctrl + Alt + Space`, separado de las teclas de grabación de Omarchy. Superwhisper necesita al menos un atajo nativo de grabación, y su atajo para cancelar sigue disponible.

Se pueden sumar otros motores sin tocar Omarchy. Poné en el PATH un ejecutable llamado `omarchy-dictation-<backend>` que acepte `start`, `stop` y `toggle` y responda rápido, con un código de salida distinto de cero si falla. Su instalador configura el proveedor y llama a `omarchy-dictation-use <backend>` cuando la configuración sale bien. Eso detiene el motor anterior y guarda la elección de forma atómica; `stop` tiene que funcionar aunque el proveedor esté inactivo o no esté disponible. Los nombres de motor usan minúsculas, dígitos y guiones. Incluí `omarchy-install-dictation-<backend>` para la instalación; `omarchy default dictation <backend>` lo ejecuta. Agregá una entrada al menú Predeterminados con una extensión del menú de Omarchy para llamar a ese selector. La integración opcional con el escritorio puede ir en `${XDG_CONFIG_HOME:-$HOME/.config}/<backend>/shortcuts.lua`.
