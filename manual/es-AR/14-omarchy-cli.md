# CLI de Omarchy

Omarchy normalmente se maneja con los atajos de teclado y el menú de Omarchy (`Super + Space`). Pero también lo podés controlar con la CLI `omarchy`. Viene especialmente bien cuando tenés un agente de IA ayudándote a personalizar o configurar.

La CLI tiene acceso a todas las herramientas internas que usa el menú y el resto del sistema. Para ver todo lo que hay, ejecutá `omarchy` en la terminal.

Se ve más o menos así:

```
~ ❯ omarchy
Omarchy command center

Usage:
  omarchy <command> [args...]
  omarchy commands [--all] [--json] [--check]
  omarchy <group> --help
  omarchy <group> <command> --help

Common commands:
  omarchy update              Update Omarchy and system packages
  omarchy theme list          List available themes
  omarchy theme set <name>    Apply a theme
  omarchy font list           List available fonts
  omarchy screenshot          Take a screenshot
  omarchy-debug               Print debugging information

Groups:
  agent          AI coding agents, their usage, and subscription accounts
  ascii          Text drawn as ASCII art
  audio          Audio input and output controls
  bar            Omarchy shell bar layout and settings
  battery        Battery status helpers
  bluetooth      Bluetooth device controls
  boot           Boot loader, boot images and snapshot boot entries
  branding       About and screensaver branding
  brightness     Display and keyboard brightness
  camera         Webcam relay and image tuning
  capture        Screenshots and screen recording
  channel        Omarchy release channel management
  cmd            Command and shortcut helpers
  crash          Crash notification controls
  ...
```

Para diagnósticos, ejecutá `omarchy-debug --no-sudo --print` directamente. Muestra los diagnósticos y escribe `/tmp/omarchy-debug.log` sin pedir sudo, también en instalaciones por paquete, donde `omarchy debug` puede fallar con "Unknown Omarchy command".

Y podés meterte en cada grupo:

```
~ ❯ omarchy capture
Capture commands — Screenshots and screen recording:
  omarchy capture color                                                                                                                                                                                                    Pick a color from the screen and copy it to the clipboard
  omarchy capture qr                                                                                                                                                                                                       Decode a QR code from a screenshot region
  omarchy capture screenrecording [--fullscreen] [--with-desktop-audio] [--with-microphone-audio] [--with-webcam] [--webcam-device=<device>] [--webcam-size=<small|medium|large>] [--resolution=<size>] [--stop-recording] [--status]  Start or stop screen recording
  omarchy capture screenrecording with webcam                                                                                                                                                                              Pick a webcam and start a screen recording with it
  omarchy capture screenshot [smart|region|windows|fullscreen|scroll] [copy|save]                                                                                                                                          Take a screenshot
  omarchy capture text                                                                                                                                                                                                     Extract text from a screenshot region with OCR
  omarchy capture webcam resize <smaller|larger|reset|small|medium|large>                                                                                                                                                  Resize the active webcam recording overlay
```

Todos los comandos aceptan además `--help`, ya sea que se lo pidas a un grupo entero (`omarchy capture --help`) o a un solo comando (`omarchy capture screenshot --help`).

### Abrir el menú desde la terminal

El menú de Omarchy también se puede manejar desde scripts, algo práctico para tus propios atajos. `omarchy menu` lo abre en la raíz, y podés saltar directo a cualquier punto del árbol nombrándolo: `omarchy menu summon appearance.theme` va directo al selector de temas, `omarchy menu toggle system` abre el menú del sistema y lo cierra si ya estaba abierto, y `omarchy menu close` lo oculta.
