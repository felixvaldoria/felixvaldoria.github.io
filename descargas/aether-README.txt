# AETHER CORE — código fuente

Juego de PSP (PSPSDK, C, 480×272) de **Arlen** (autor único).
Paquete preparado el 2026-12-20 para investigar/compartir el proyecto.
Estado: código local más reciente, con las puertas de tubo grueso
(extremo de tubo ancho en la pared + lente de energía) ya integradas;
la versión publicada en la web sigue siendo la 1.31.

## Estructura del ZIP

- `main.c` — todo el motor y el juego en un solo archivo (~13.800 líneas).
- `Makefile` — compila con PSPSDK (`OBJS = main.o`, genera `EBOOT.PBP`).
- `*.h` (22 archivos) — assets incrustados como arrays C: fuentes,
  Warped Caves, Sector 2, Nasgar, Acorazado, cápsula/interfaz, brazos,
  cámara T.A.C.-04, dron de Arlen, larva, puertas, audio, cinemática
  e historieta. **Los gráficos y el audio van incrustados en estos .h**,
  por eso el juego compila sin leer archivos externos.
- `ICON0.PNG`, `PIC1.PNG` — icono y fondo del EBOOT.
- `graficos/warped-caves/` — PNG fuente del pack Warped Caves
  (ansimuz, CC0): entorno, props (incluye `gate-01.png`, el tubo
  grueso de las puertas del Sector 1), sprites y FX.
- `graficos/super-grotto-escape/` — pack Super Grotto Escape
  (ansimuz, CC0), Sector 2 y arena: capas, tilesets, `pipes.png`,
  force-field.
- `graficos/puertas/` — atlas actual de puertas de tubo grueso,
  su generador y el informe de esa pasada.
- `generadores/` — scripts Python que convierten los gráficos/audio
  fuente en los `.h` incrustados.
- `HISTORIA.md`, `MAPA-JUEGO-COMPLETO.md` — historia y plan del juego.

No van en el ZIP: binarios (EBOOT/ELF/PBP), copias `.bak`, capturas
de entregas ni los packs no usados del proyecto (varios GB).

## Cómo compilar (PSP / PSPSDK)

Con PSPSDK instalado y `psp-config` en el PATH:

```
make            # genera EBOOT.PBP
make TEST=1     # build de autopruebas (TEST_MODE)
```

El resultado se copia a `PSP/GAME/AetherCore/EBOOT.PBP` en la PSP
o se abre en PPSSPP.

## Sistema de colisiones (en main.c)

Todo es colisión por tiles de 16×16 sobre la sala cargada
(66×23 tiles = 1056×368 px):

- `cur1[]` / `cur2[]` (línea ~930): capas de tiles de la sala actual;
  `gid_at(tx,ty)` devuelve el tile en una celda.
- `gid_solid(g)` (~938): un tile es sólido si su GID está en la lista
  `wc_solid[]` (49 GIDs, en `warped_assets.h`), con caché. Es la
  colisión exacta del demo Phaser de Warped Caves; los bordes
  decorativos de masa no colisionan a propósito.
- `gid_oneway(g)` (~967): repisas de un sentido (se aterriza encima,
  se atraviesan desde abajo y con ABAJO+X).
- `solid_at(px,py)` (~995): punto en píxeles → sólido o no. Añade
  límites del mundo, bloques rompibles (`breakable_solid_at`) y el
  hueco del túnel secreto de la arena.
- `box_solid(x,y,w,h)` (~1007): caja contra tiles mirando esquinas
  y centro; `box_solid_full` (~3852) barre todos los tiles que toca
  la caja (enemigos, auto-escalón).
- Movimiento del jugador (~3500-3650): se mueve por ejes separados
  probando `box_solid` antes de aceptar cada eje, con coyote time,
  salto variable, auto-escalón de 1 tile, wall jump y morfobola.
- Puertas: `DOOR_SIDES[11]` (~2693) define cada lado de puerta
  (sala, centro, dirección; cuerpo 40×64 incrustado en la pared) y
  `doors_block_player()` (~2739) para al jugador pegado a la boca
  mientras la puerta no está abierta del todo. La puerta solo es
  pasable abierta (`door_is_passable`, ~1363): verde se abre a
  disparos y se cierra detrás; la de misiles tiene escudo de 5 HP
  y al romperse queda verde básica; la del jefe es sellada de evento.
- `transCool` (~932): anti-bucle tras cruzar una puerta, para que la
  transición contraria no se redispara al instante.

## Sistema de carga de habitaciones (en main.c)

No hay archivos de mapa externos: cada sala se construye en código
al entrar, sobre las capas `cur1/cur2`:

- `load_room(int r)` (~1961): carga la sala `r` (0-6), marca
  `visitedMask`, puebla enemigos/items y limpia tiros y drops.
  - Sala 0 (superficie/nave) y salas 2-6: se tallan como cueva con
    una rejilla de caracteres `cave[]` (`#` roca, `.` aire, `v` panza,
    `=` one-way) usando `cave_fill`, `carve_ellipse`, `carve_rrect`,
    `carve_tunnel`, `rock_island`, `teeth_up/down`, `rock_pillar`
    (~1790-1845), y `autotile_cave()` (~1845) convierte la rejilla en
    tiles del pack según los vecinos (tapas, techos, laterales,
    panzas). `decorate_room(r)` (~1885) añade la decoración.
  - Sala 1: es el mapa original de muestra de Warped Caves tal cual,
    copiado de `wc_layer1/wc_layer2` (en `warped_assets.h`, desde el
    `map.json` del demo), con ajustes de ruta y puertas.
- Transiciones (~3700-3830): al cruzar la boca de una puerta abierta
  (o el túnel de morfobola, o el elevador sala 0↔1) se llama a
  `load_room(destino)`, se coloca al jugador en la boca contraria y
  se arma `transCool = 30`.
- `map_snapshot()` (~2447): recorre las salas cargándolas una a una
  para guardar su geometría real y alimentar mapa y minimapa
  (con la máscara de visitadas), restaurando la sala actual al final.
- Guardado (~2500-2630): se guarda sala, posición, mejoras, máscaras
  de puertas/visitadas/escaneos y estado del jefe; al cargar se entra
  directo en el punto de guardado con `load_room`.

## Créditos de packs

- Warped Caves y Super Grotto Escape: ansimuz, CC0.
- Acorazado, larva, dron, cámara T.A.C.-04 e interfaz: diseño propio
  del proyecto (Arlen/Felix), no son packs.
- Autor del juego: **Arlen**.


## Versión ligera para revisión de puertas

Este ZIP ligero contiene solo: `main.c`, `Makefile`, este README,
`puerta_burbuja_assets.h`, `warped_assets.h`, `sector2_assets.h` y
`puertas/` (atlas, generador e informe de la puerta de tubo grueso).
Faltan a propósito los demás .h de assets incrustados (fuentes, Nasgar,
Acorazado, cápsula, brazos, cámara, dron, larva, audio, cinemática e
historieta) y las carpetas de gráficos completas, para que pese mucho
menos que el ZIP completo de 11,5 MB. Por eso este ZIP ligero sirve
para revisar código, colisiones, carga de habitaciones y puertas,
pero NO compila solo: para compilar hace falta el ZIP completo
`aether-core-codigo.zip` de la misma carpeta de descargas.
