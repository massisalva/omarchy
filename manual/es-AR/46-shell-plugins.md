# Plugins de la shell

Casi todo lo que ves en el escritorio de Omarchy es un plugin: la barra superior y cada widget que tiene, los paneles que se despliegan desde ella, las capas a pantalla completa como el selector de emojis y el administrador del portapapeles, el propio menú de Omarchy, la pantalla de bloqueo y los servicios en segundo plano que vigilan tu batería y te calientan la pantalla de noche. Todos corren dentro de un mismo programa siempre abierto llamado `omarchy-shell`, hecho sobre Quickshell.

Eso te importa porque significa que podés apagar partes del escritorio, cambiarlas por otras, sumar las que hizo otra gente o escribir las tuyas sin tocar una sola línea del código de Omarchy.

Hay dos tipos:

- **Los plugins integrados** vienen con Omarchy y viven en `$OMARCHY_PATH/shell/plugins/`. Sus ids empiezan todos con `omarchy.`, como `omarchy.clock`, `omarchy.network` y `omarchy.notifications`. Ese prefijo está reservado, así que el plugin de nadie más lo puede usar.
- **Los plugins de terceros** son todo lo que agregues vos, tus propios experimentos o algo que encontraste en internet. Viven en `~/.config/omarchy/plugins/`, y ven la shell de forma más limitada que los integrados.

## Ver lo que tenés

```
omarchy plugin list
```

Eso muestra cada plugin con su id, si está activado, si es integrado o de terceros, sus tipos y su nombre visible. Agregá `--json` si se lo vas a pasar a otra cosa.

## Prenderlos y apagarlos

Usá _Configurar > Plugins_ en el menú de Omarchy (`Super + Space`), que tiene Activar, Desactivar, Agregar, Clonar y Eliminar, cada uno con un selector que solo ofrece los plugins que tienen sentido para esa acción. O desde la terminal:

```
omarchy plugin enable omarchy.tailscale
omarchy plugin disable omarchy.weather
```

La barra misma es un plugin que no tiene estado apagado. Siempre hay exactamente una barra, así que la reemplazás activando otra. Cómo ubicar widgets en la barra se explica en [la barra superior](09-the-top-bar.md).

## Agregar un plugin que hizo otra persona

Empezá por [plugins.omarchy.org](https://plugins.omarchy.org), el mercado de plugins de la shell de Omarchy. Un plugin de terceros es simplemente un repositorio git con un `manifest.json` en la raíz, así que lo agregás con su URL, desde _Configurar > Plugins > Agregar plugin_ o desde la terminal:

```
omarchy plugin add https://github.com/acme/omarchy-weather.git --enable
```

Antes de hacer nada, te muestra la URL y te pide que confirmes. Tomalo en serio: un plugin es código sin sandbox que corre dentro de tu escritorio, con todo lo que tu cuenta de usuario puede alcanzar. Omarchy deja sus servicios de autenticación fuera del alcance de un plugin de terceros, pero esa es la única barrera. Agregá solo repositorios que estés dispuesto a ejecutar, y leelos antes de activarlos.

Agregar un plugin solo copia archivos. Baja el repositorio, comprueba que sea un plugin válido, lo rechaza si otro plugin ya usa ese id y lo mueve a `~/.config/omarchy/plugins/<id>/`. Nunca ejecuta nada del plugin, nunca corre un hook de instalación y nunca pide sudo. Sin `--enable` te pregunta si lo querés activar ya, y podés decir que no e ir a leer el código primero.

Para indicar dónde va un widget de la barra, dale una ubicación: `--section tray`, `--index 2`, o `--before`/`--after` otro widget. Eso lo activa ahí mismo, sin preguntar.

### Actualizar

```
omarchy plugin update acme.weather
omarchy plugin update
```

Sin id, actualiza todos los plugins que agregaste desde git. Te muestra el diff antes de aplicarlo, no actualiza si tenés cambios locales que impiden el avance rápido y vuelve atrás si la versión nueva no pasa la validación.

### Eliminar

```
omarchy plugin remove acme.weather
```

Al eliminarlo, primero se desactiva el plugin y después se borra si vino de git (el repositorio sigue en internet) o se quita el enlace si es un enlace simbólico. Una carpeta de plugin hecha a mano, sin repositorio git, se mueve a una copia de seguridad con fecha y hora dentro de la carpeta de plugins en vez de borrarse así nomás.

## Clonar un integrado para modificarlo

Esta es mi parte favorita. Si querés cambiar cómo funciona un widget integrado, no edites los archivos de `$OMARCHY_PATH`. Son del paquete y la próxima actualización los va a pisar. Mejor clonalo:

```
omarchy plugin clone omarchy.clock
```

Eso copia todo el plugin a `~/.config/omarchy/plugins/dhh.clock` (con tu nombre de usuario, no el mío), lo renombra a "My Clock", lo activa y hace que la shell use tu copia en lugar del integrado, conservando la posición y los ajustes si era un widget de la barra. Agregá `--edit` para abrir la carpeta nueva en tu `$EDITOR` en el momento, que es lo que hace por vos _Configurar > Plugins > Clonar plugin_ en el menú.

El prefijo con tu nombre de usuario hace que el id de tu clon sea tuyo, así que si lo compartís no choca con el de nadie. Todo lo que hacía referencia a `omarchy.clock` va a tu clon, así que no hace falta cambiar nada más. Y si la embarrás, `omarchy plugin remove dhh.clock` vuelve a poner el integrado.

Si guardás un archivo en cualquier lugar dentro de `~/.config/omarchy/plugins/`, el plugin se recarga solo, así que podés dejar el editor abierto y ver tus cambios a medida que los hacés.

## Escribir los tuyos

Un plugin es una carpeta con un `manifest.json` y algo de QML, el lenguaje en el que se escriben las interfaces de Quickshell. El manifiesto declara `schemaVersion: 1`, un `id`, `name`, `version`, uno o más `kinds` y un objeto `entryPoints` que apunta al archivo QML de cada tipo:

| Tipo | Qué es |
|------|------------|
| `bar-widget` | Un componente que la barra activa puede poner en una sección |
| `panel` | Una ventana flotante fija o que aparece a pedido |
| `overlay` | Una capa a pantalla completa |
| `menu` | Un menú que aparece a pedido |
| `service` | Un singleton sin interfaz visible |
| `bar` | Una barra completa que reemplaza a la integrada |

Un plugin puede declarar varios tipos a la vez: el plugin multimedia es un `service` y un `bar-widget` al mismo tiempo. Los widgets de la barra llevan además un bloque `barWidget` con un nombre visible, una categoría, un `defaultSection` opcional y `allowMultiple`, que indica si tiene sentido tener más de uno en la barra. La mayoría de los widgets lo ponen en `false`; los separadores y los indicadores, en `true`.

Antes de publicar nada, revisalo:

```
omarchy plugin validate ./my-plugin
```

Eso corre las mismas comprobaciones que hace la shell al cargarlo: la versión del esquema, los campos obligatorios, un id que no esté reservado, puntos de entrada que sean rutas relativas seguras y que existan de verdad, un punto de entrada para cada tipo que declaraste, y ningún enlace simbólico en ninguna parte de la carpeta.

Para desarrollar plugins, mirá la [referencia de la shell](https://github.com/omacom/omarchy/blob/quattro/docs/omarchy-shell.md) y el [catálogo de plugins oficiales](https://github.com/omacom/omarchy/blob/quattro/shell/plugins/README.md).

### Qué pueden y qué no pueden hacer los plugins de terceros

- Un plugin de terceros recibe una interfaz limitada a su propio servicio y ciclo de vida, sin acceso directo a los servicios de autenticación. Igual, los plugins visuales comparten la escena QML de la shell, y todo el código de los plugins corre con todo lo que tu cuenta de usuario puede alcanzar.
- Un clon de un integrado conserva solo la configuración y las llamadas de interfaz que necesitaba el original.
- Una barra de reemplazo puede mostrar los widgets instalados, pero un widget de terceros que depende de su propio servicio en segundo plano puede funcionar a medias ahí, porque la barra no tiene permitido pedir el servicio activo de otro plugin. Volvé a la `omarchy.bar` integrada si un widget así necesita su servicio compañero.

### Cómo se guarda el estado de activado

El estado de activado se guarda en `~/.config/omarchy/shell.json`. Un plugin de terceros está activado justo cuando su id aparece en algún lado de ese archivo: como entrada de la distribución de la barra, como entrada en `plugins[]` o como `bar.id`. Los plugins integrados que no son widgets de la barra funcionan al revés: vienen prendidos y solo se apagan si están en `disabledPlugins[]`.

## Compartir los tuyos con el mundo

Cuando tengas algo que te guste, subilo a un repositorio git público. Ese es todo el mecanismo de distribución: cualquiera puede correr `omarchy plugin add` con tu URL y tenerlo andando en segundos.

Para que la gente lo encuentre de verdad, publicalo en [plugins.omarchy.org](https://plugins.omarchy.org). También es el primer lugar donde buscar cuando te preguntás si alguien ya hizo el widget que estás por escribir. ¡Pegale una mirada antes de arrancar!
