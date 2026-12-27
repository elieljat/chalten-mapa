# El Chaltén · prototipo

Maqueta de la web de excursiones y del mapa-guía del pueblo.

- `excursiones.html`: web de excursiones con el mapa 3D que acompaña el scroll.
- `index.html`: la portada, el mapa-guía con zonas, listas y capas. `guia.html` es la misma página, para los links ya compartidos.
- `muestra.html`: arma un link privado para mostrarle a un comercio cómo se vería su ficha.
- `validar.html`: donde el comercio valida los cupones.

Los negocios se cargan en `places`, `providers` y `deals`, en `data.js`: solo reales. La capa (Dormir, Comer) aparece sola cuando tiene al menos uno. Los de prueba se sacaron el 27/12/2026 (están en el commit `041ff6f`).

Se arma con `python build.py` a partir de `template.html` y `guia-template.html`.

Créditos: imágenes satelitales © Esri, Maxar, Earthstar Geographics · relieve Mapterhorn (Copernicus GLO-30) · senderos y cumbres © colaboradores de OpenStreetMap (ODbL).

## Recorridos y álbum

- `python tools/rutas.py <carpeta de trabajo>` rearma los recorridos con los senderos de OpenStreetMap y sus trazas GPS públicas, y mide qué parte queda a menos de 25 m de GPS real (`gps`). La ficha de cada sendero lo dice.
- No se copian tracks de Wikiloc: solo autoriza el uso personal. Para usar uno, pedir el GPX y el permiso al autor, o grabarlo.
- Las figuritas están en `album`, en `data.js`. Después de tocarlas: `python tools/album.py <carpeta de trabajo>` (dibuja el horizonte real de cada una).
- Al terminar, siempre: `python build.py`.
- Figuritas y fotos quedan en el celular de cada persona. El "Modo prueba" del álbum sirve para mostrarlo sin estar en El Chaltén.

## Zonas

- La barra de abajo sale de `zones`, en `data.js` (inglés en `data-en.js`): centro, zoom, inclinación y rumbo. "Recorrer" pasa por todas en ese orden. Es la misma navegación del mapa de la Comarca.
