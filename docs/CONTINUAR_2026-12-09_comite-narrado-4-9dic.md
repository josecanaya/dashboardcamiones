# Continuar · Comité de Logística 4–9/12 (versión narrada) · 09/12 tarde

## Dónde está cada cosa

- **Deck publicado:** https://claude.ai/artifact/1fS5kFkj2cNeLaCJzH3Eh2 (17 láminas). La última versión es `1796845333-5c60`, del 09/12 a las 16:42.
  El artifact es la verdad: si el usuario edita en el visor, leer la lámina antes de pisarla.
- **Corte de los datos:** viernes 4 desde las 0 h (día operativo desde el 3/12 a las 22 h) hasta el **miércoles 9 a las 12 h**.
  Cada lámina por día lleva la nota «* el miércoles 9, hasta las 12 h.».
- **Carpeta de la semana en la VM** (no tocar el servicio en vivo):
  `/mnt/comite-work/reportes/logistica/2026-12-04_2026-12-09/comite-logistica/`
  - `calculo/`: todos los json de entrada, el generador `gen2.py`, `deck-ant/` y `deck2/project/`.
    - `deck-ant/` tiene `deck.css`, la portada y los separadores que se copian.
    - `deck2/project/` es la salida, idéntica a lo publicado.
  - `CONTINUAR.md` tiene la historia del día.
- **Scripts en el repo** (`scripts/estado-planta/comite-narrado/`, copiados también a `/mnt/comite-work/scripts/estado-planta/`):

  | Script | Qué hace |
  |---|---|
  | `deck-narrado.py` | Números base: transile, cargas, puerto abierto por el bruto del SGC, calada y puerto por grupo. |
  | `deck-narrado-extra.py` | Lo mismo más turnos, reparto de viajes por camión, puerta a puerta por turno, transile por día, ritmo de carga por hora (Celda 16 contra el resto), calada del transile por calle, fila por hora y volcables por día. |
  | `vuelta-origen.py` | **Nuevo:** la vuelta del transile separada en **Celda 16** y **silos** (Kepler 1 y Chief 4). |
  | `gen_deck_narrado.py` | El generador de las 17 láminas (es el `gen2.py` del cálculo). |

## Cómo se regenera

En la VM, dentro de `comite-tmp`. `/w` es `/mnt/comite-work`, y `C=reportes/logistica/2026-12-04_2026-12-09/comite-logistica/calculo`:

```bash
sudo -n docker exec -e PYTHONIOENCODING=utf-8 -e VICENTIN_ROOT=/w -e D0=2026-12-03T22:00 comite-tmp sh -c \
 "cd /w && python3 scripts/estado-planta/deck-narrado-extra.py $C 2026-12-09T12:00 $C/deck-narrado2.json"   # -> deck-narrado2.json y deck-narrado2-extra.json
sudo -n docker exec -e PYTHONIOENCODING=utf-8 -e VICENTIN_ROOT=/w -e D0=2026-12-03T22:00 comite-tmp sh -c \
 "cd /w/$C && python3 vuelta-origen.py . 2026-12-09T12:00 vuelta-origen.json"
sudo -n docker exec -e PYTHONIOENCODING=utf-8 comite-tmp sh -c "cd /w/$C && python3 gen2.py"   # -> deck2/project
```

- **Publicar:** traer `deck2/project/slides/<lámina>.html` y publicarla con `publish_files` en modo patch, **solo las láminas que cambian**.
- **Revisar antes de publicar:** renderizar en local con Edge headless agregando `.entra{animation:none!important;opacity:1!important}`; sin eso, la animación de entrada deja filas en blanco.
- **Comprobado:** la salida de la VM y la de la PC son iguales, salvo los finales de línea.

## Cambios del 09/12 tarde (pedidos del usuario, ya publicados)

1. **Lámina 2 (circuitos):** debajo de los viajes del transile, «70 % Celda 16 · 30 % Silos».
   - Son 930 contra 399 cargas, por la hora del peso bruto de Ricardone.
2. **Vuelta del transile:** Celda 16 y silos por separado, en la misma escala.
   - Título: «La Celda 16 espera 22 minutos más que los silos».
   - Celda 16: 4 h 26 de vuelta, con 1 h 55 de espera para cargar.
   - Silos: 4 h 01 de vuelta, con 1 h 33 de espera para cargar.
   - En los silos, la carga se mide desde la cámara «Volcable Silo Keppler» hasta la balanza de egreso, así que incluye ir a pesar. La espera incluye la fila en Playa 3.
   - Las medias salen de 189 y 94 viajes completos.
3. **Carga por hora:** línea punteada roja con el promedio de la semana, 10 cargas por hora.
   - Son todas las cargas dividido 132 h.
4. **Viajes por camión:**
   - Solo porcentaje: se sacó la cantidad.
   - El máximo de cada día va en verde oscuro con letra blanca.
   - La cantidad de camiones del día va debajo del nombre del día.
   - El promedio va como entero en un círculo; el del martes, relleno.
5. **Viaje de las descargas:** la semana pasada va fina y apagada (35 %); esta semana, alta y a color, con el total grande.

## Ojo al seguir

- **Textos con cifras fijas en el generador.** Si cambia la ventana (por ejemplo, para sumar el jueves 10), revisar en el `gen2.py` estos textos y la lista `DIAS`/`LLENOS`:
  - semana pasada 1.125 viajes, 4 h 46 y 4 h 20;
  - «14 hicieron 7 u 8»;
  - «305 viajes»;
  - «212 y 210»;
  - los días más lentos;
  - `nota_mie`.
- **`div-transile`** tiene un cambio del visor (`data-fit="shrink"`). Ya está copiado en `deck-ant/`, así que el generador no lo pisa.
- **Turnos (`turnos-jornada.json`):** el criterio es por camión y turno (día 7–19, noche 19–7), distinto del de la semana pasada. La mayoría de los camiones hace los dos turnos.
- **Calada del transile:** cuenta solo los 758 viajes con lectura en la calada, de 1.325.
- **Para el comité que viene:** la semana anterior de referencia es esta, con R7 de 3 h 50 y transile de 4 h 26 (Celda 16).

## Pendientes

- **Jueves 10 completo**, si el usuario lo pide: reconocer el día, re-correr los 3 pasos con D1 = `2026-12-10T22:00` y ajustar los textos fijos.
- **Receta lenta** (el usuario se quejó): usar el reconocido nocturno del servicio en lugar de re-reconocer, y sacar el ETL del camino.
- **Scripts y este documento sin commit** en la rama `seguridad-comite`. `data/` y `runs/` no se suben.
