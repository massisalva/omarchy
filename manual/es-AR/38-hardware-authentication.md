# Autenticación por hardware

No hace falta que escribas tu contraseña cada vez. Omarchy te puede autenticar con el lector de huellas de tu notebook o con una llave de seguridad FIDO2. Las dos se configuran desde el menú de Omarchy (`Super + Space`).

| | Huella digital | Llave FIDO2 |
| --- | --- | --- |
| Desbloquear desde la pantalla de bloqueo | Sí | No |
| `sudo` en la terminal | Sí | Sí |
| Pedidos de autorización del sistema | Sí | Sí |

### Autenticación con huella digital

Abrí _Configurar > Seguridad > Huella digital_ en el menú de Omarchy. Eso abre una huella en pantalla completa que se va llenando a medida que tocás el sensor. Por detrás, Omarchy instala el paquete de huellas, registra tu huella y la verifica.

A partir de ahí ya podés usar tu huella para desbloquear desde la pantalla de bloqueo (que activás con `Super + Ctrl + L`), entrar en modo sudo y autorizar pedidos del sistema.

Algunas cosas para saber:

- Cuando la pantalla de bloqueo apaga la pantalla, el lector descansa para ahorrar energía, así que despertá la pantalla con cualquier tecla o con el touchpad antes de tocarlo.
- Con la tapa de la notebook cerrada, el pedido de huella se saltea solo, así que vas directo al pedido de contraseña en vez de esperar a un lector al que no llegás.
- Si en otra situación necesitás trabajar con un teclado externo sin lector, apretá `Ctrl + C` cuando `sudo` te pida la huella.

Sacá la autenticación con huella en _Eliminar > Seguridad > Huella digital_.

### Autenticación con FIDO2

Si usás un dispositivo FIDO2, configuralo con _Configurar > Seguridad > Llave FIDO2_. Cubre `sudo` y los pedidos de autorización del sistema, pero no el desbloqueo de la computadora.

Sacala con _Eliminar > Seguridad > Llave FIDO2_.
