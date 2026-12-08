# Instalar y quitar software

Omarchy se basa en Arch, que tiene una riqueza increíble de software empaquetado y listo para instalar. Hay dos fuentes: los repositorios oficiales de Arch y el Arch User Repository (AUR), donde la comunidad empaqueta casi todo lo demás.

Todo pasa por el menú de Omarchy (`Super + Space`):

| Querés | Menú | Terminal |
| --- | --- | --- |
| Instalar un paquete oficial | _Instalar > Paquete_ | `omarchy pkg add [package]` |
| Instalar del AUR | _Instalar > AUR_ | |
| Quitar un paquete | _Eliminar > Paquete_ | `omarchy pkg drop [package]` |

Cada opción del menú abre una lista de paquetes que se filtra con búsqueda difusa mientras escribís. Para quitar una app que ves en la grilla de aplicaciones hay una forma más rápida: mirá [desinstalar una app](#uninstalling-an-app). Al quitar un paquete también se borran los archivos de configuración del sistema que instaló y las dependencias instaladas automáticamente que ningún otro paquete necesita. Tu propia configuración de esa app, en tu carpeta personal, queda.

Acordate de que el equipo de Arch no revisa el AUR. Es como RubyGems o npm. Cualquiera puede subir cosas.

El menú _Instalar_ también tiene instaladores de un clic para las opciones más comunes, configuradas para Omarchy: mirá [navegadores](18-browsers.md), [herramientas de desarrollo](31-development-tools.md), [IA](32-ai.md), [apps y servicios comerciales](22-commercial-apps-services.md), [web apps](19-web-apps.md) y [juegos](23-gaming.md). Para sacar el software que vino con Omarchy, mirá [las preguntas frecuentes](51-faq.md#how-do-i-get-rid-of-all-the-extra-software).

## Flatpak

Omarchy no configura Flatpak de entrada, porque casi todo ya es un paquete de Arch o del AUR, y esos se mantienen al día con la misma actualización que el resto del sistema. Pero algunas apps solo vienen como Flatpak, y agregarlo es un comando:

```
omarchy install flatpak
```

Después de eso, `flatpak install` funciona como en cualquier otro lado, y las apps aparecen en el menú de Omarchy y en la grilla de aplicaciones junto a todo lo demás. Las actualizaciones de Omarchy no las tocan, así que corré `flatpak update` vos cada tanto. NVIDIA GeForce NOW, en _Instalar > Juegos_, viene como Flatpak y configura esto por vos.

## AppImages

Una AppImage es un solo archivo que es la app entera. No hay nada que instalar: hacelo ejecutable y correlo.

```
chmod +x ~/Downloads/Something.AppImage
~/Downloads/Something.AppImage
```

Si se queja de FUSE, correlo agregando `--appimage-extract-and-run`, o instalá la parte que le falta con `omarchy pkg add fuse2`.

No va a aparecer en el menú de Omarchy ni en la grilla de aplicaciones, y se actualiza sola o no se actualiza. Si la misma app está en el AUR, casi siempre es mejor ese camino.

## Desinstalar una app

La forma más rápida de quitar una app es desde la grilla de aplicaciones (`Super + Alt + Space`): hacé clic derecho en la app, o elegila y apretá `Delete`. Funciona tanto si vino de un paquete o de un Flatpak como si es una de tus [web apps](19-web-apps.md).

Casi todo lo que instalás desde el menú _Instalar_ tiene su opción en _Eliminar_, y _Eliminar > Paquete_ se encarga de lo demás.
