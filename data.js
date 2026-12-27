// Datos de la guía. Senderos y servicios públicos reales (OpenStreetMap). Los negocios y guías se suman acá, solo reales.
window.GUIA = {
  cats: {
    rutas:     {name: 'Trekking',  color: '#ff7a3d'},
    ascensiones: {name: 'Ascensiones', color: '#f8f9fa'},
    esqui:     {name: 'Esquí',     color: '#74c0fc'},
    dormir:    {name: 'Dormir',    color: '#8ecae6'},
    comer:     {name: 'Comer',     color: '#ffc857'},
    servicios: {name: 'Servicios', color: '#9be08a'}
  },

  // Barra de abajo: cada zona es una vista [centro, zoom, inclinación, rumbo]. gira: da una vuelta despacio al llegar.
  zones: [
    {id: 'todo', name: 'Fitz y Torre'},
    {id: 'pueblo', name: 'El pueblo', c: [-72.8880, -49.3300], z: 15.1, p: 58, b: -62, gira: 1},
    {id: 'condores', name: 'Cóndores y Águilas', c: [-72.8800, -49.3415], z: 14.3, p: 66, b: -58},
    {id: 'tres', name: 'Laguna de los Tres', c: [-72.9900, -49.2800], z: 13.0, p: 70, b: -72},
    {id: 'torre', name: 'Laguna Torre', c: [-73.0250, -49.3200], z: 12.5, p: 71, b: -66},
    {id: 'pliegue', name: 'Pliegue Tumbado', c: [-72.9700, -49.3560], z: 13.0, p: 64, b: -45},
    {id: 'electrico', name: 'Río Eléctrico', c: [-73.0050, -49.2380], z: 12.7, p: 62, b: -120},
    {id: 'hielo', name: 'Hielo Continental', c: [-73.1150, -49.2920], z: 12.5, p: 66, b: 62},
    {id: 'huemul', name: 'Vuelta al Huemul', c: [-73.0200, -49.4400], z: 11.9, p: 60, b: -20},
    {id: 'desierto', name: 'Lago del Desierto', c: [-72.8650, -49.0550], z: 12.3, p: 62, b: 8}
  ],

  routes: {
    tres: {name: 'Laguna de los Tres', color: '#ff7a3d', kind: 'ida', dif: 'Media-alta', difN: 3, time: '8 a 10 h ida y vuelta', park: 10,
           photo: 'img/amanecer-tres-s.webp',
           desc: 'El clásico del Fitz Roy: bosque de lengas, Laguna Capri y el último kilómetro empinado hasta la laguna, al pie de la pared.',
           providers: []},
    torre: {name: 'Laguna Torre', color: '#3dd6b0', kind: 'ida', dif: 'Media', difN: 2, time: '6 a 8 h ida y vuelta', park: 9,
           photo: 'img/glaciar-s.webp',
           desc: 'Por el valle del río Fitz Roy hasta la laguna y el glaciar Grande, con el Cerro Torre de frente si el día lo permite.',
           providers: []},
    loma: {name: 'Loma del Pliegue Tumbado', color: '#f783ac', kind: 'ida', dif: 'Media-alta', difN: 3, time: '7 a 8 h ida y vuelta',
           photo: 'img/glaciar-agujas-s.webp', park: 10,
           desc: 'Desde el Centro de Visitantes, por estepa y bosque, hasta una cumbre redonda y ventosa. Es el mirador donde se ven el Fitz Roy y el Torre al mismo tiempo.',
           note: 'En el último tramo se siguen estacas amarillas. Conviene ir con cielo despejado y poco viento.', providers: []},
    maestri: {name: 'Mirador Maestri', color: '#63e6be', kind: 'ida', dif: 'Media', difN: 2, time: '1 h de ida desde la laguna', park: 2,
           desc: 'Sigue desde Laguna Torre por la morena, hasta quedar enfrente del glaciar Grande. Muy expuesto al viento.', note: 'La distancia se cuenta desde Laguna Torre.', providers: []},
    mfitz: {name: 'Mirador Fitz Roy', color: '#ffa94d', kind: 'variante', dif: 'Media', difN: 2, time: 'A 1 h 30 del pueblo',
           desc: 'La otra rama del sendero a Laguna de los Tres: en el desvío, en vez de ir por Laguna Capri, se pasa por este mirador. Muchos suben por una y bajan por la otra.', note: 'La distancia es solo la de este tramo, entre los dos desvíos.', providers: []},
    madre: {name: 'Lagunas Madre e Hija', color: '#a9e34b', kind: 'enlace', dif: 'Media', difN: 2, time: '2 h 30 de un sendero al otro', park: 7,
           desc: 'Une el sendero de Laguna Torre con el del Fitz Roy, bordeando las dos lagunas. Sirve para hacer los dos valles sin volver al pueblo.', note: 'La distancia es solo la del enlace: hay que sumar el camino desde el pueblo.', providers: []},
    pilar: {name: 'El Pilar y Piedras Blancas', color: '#ffe066', kind: 'enlace', dif: 'Media', difN: 2, time: '2 h hasta Poincenot',
           desc: 'La entrada por el norte: desde la hostería El Pilar, por bosque, con el mirador del glaciar Piedras Blancas en el camino. Llega a Poincenot, donde sigue la subida a Laguna de los Tres.', note: 'Hasta El Pilar se llega en transfer, por la ruta 41.', providers: []},
    chorrillo: {name: 'Chorrillo del Salto', color: '#3bc9db', kind: 'ida', dif: 'Baja', difN: 1, time: '40 min de ida', park: 3,
           desc: 'Cascada de 20 metros entre el bosque, casi sin desnivel. También se llega en auto por la ruta 41, y desde el estacionamiento son 10 minutos.', providers: []},
    condores: {name: 'Mirador de los Cóndores', color: '#ffc9c9', kind: 'ida', dif: 'Baja', difN: 1, time: '45 min de ida', park: 1,
           desc: 'La caminata más corta desde el pueblo: vista de El Chaltén, el río de las Vueltas y todo el cordón.', providers: []},
    aguilas: {name: 'Mirador de las Águilas', color: '#eebefa', kind: 'ida', dif: 'Baja', difN: 1, time: '1 h de ida', park: 2,
           desc: 'Sale del mismo sendero que el de los Cóndores y mira para el otro lado: la estepa y el lago Viedma.', providers: []},
    desierto: {name: 'Lago del Desierto', color: '#66d9e8', kind: 'enlace', dif: 'Media', difN: 2, time: '6 h hasta la punta norte',
           desc: 'Bordea el lago por el bosque, de la punta sur a la punta norte.', note: 'La punta sur está a 37 km del pueblo por la ruta 41. Consultá antes cómo volver.', providers: []},
    huemul: {name: 'Vuelta al Huemul', color: '#ffd166', kind: 'circuito', dif: 'Alta', difN: 4, time: '4 días',
           photo: 'img/huemul-s.webp',
           desc: 'Travesía de cuatro días: Laguna Toro, cruce del río Túnel con tirolesa, Paso del Viento frente al hielo continental, Paso Huemul y bajada al lago Viedma.',
           note: 'Registro obligatorio en el Centro de Visitantes del Parque antes de salir.',
           providers: []},
    cuadrado: {name: 'Paso del Cuadrado', color: '#c792ea', kind: 'ida', dif: 'Alta', difN: 4, time: '2 a 3 días (a confirmar)',
           photo: 'img/fitz-alba-s.webp',
           desc: 'Desde el río Eléctrico, por Piedra del Fraile hasta el Paso del Cuadrado, con la cara norte del Fitz Roy enfrente.',
           providers: []},
    hielo: {name: 'Vuelta al Hielo', color: '#ff5c8a', kind: 'circuito', dif: 'Experta', difN: 5, time: '7 a 10 días',
           photo: 'img/hielo-s.webp',
           note: 'Registro obligatorio en el Centro de Visitantes del Parque antes de salir.',
           desc: 'Expedición por el Campo de Hielo Patagónico Sur: Paso Marconi, el plateau y regreso por el Paso del Viento. Encordados, con guía UIAGM/IFMGA.',
           providers: []},

    // esquí de travesía (temporada de invierno y primavera)
    solo: {cat: 'esqui', name: 'Cerro Solo', color: '#74c0fc', kind: 'ida', dif: 'Alta · glaciar', difN: 4, time: '2 a 3 días',
           photo: 'img/cumbre-s.webp', season: 'Julio a octubre, según la nieve',
           desc: 'Por el sendero a Laguna Torre y después en esquís por el glaciar del Cerro Solo, con el Cerro Torre enfrente. Bajada larga hacia el valle del Fitz Roy.',
           note: 'El último tramo, desde Laguna Torre hasta la cumbre, está dibujado de forma aproximada.',
           providers: []},
    pliegue: {cat: 'esqui', name: 'Loma del Pliegue Tumbado', color: '#74c0fc', kind: 'ida', dif: 'Media', difN: 3, time: '1 día',
           photo: 'img/glaciar-agujas-s.webp', season: 'Julio a septiembre, según la nieve',
           desc: 'La salida de esquí más cercana al pueblo: se sale caminando desde el Centro de Visitantes y se esquía por las lomas con vista al Fitz Roy y al Torre.',
           providers: []}
  },

  // ascensiones a las agujas (vías y niveles orientativos)
  summits: [
    {id: 'fitz', name: 'Fitz Roy', alt: 3405, lon: -73.0432, lat: -49.2712, route: 'Franco-Argentina, por la Brecha de los Italianos',
     time: '3 a 5 días', level: 'Técnica alta · roca y hielo', approach: 'fitzapr', photo: 'img/alpinismo-s.webp',
     desc: 'La cumbre más alta del macizo. Se aproxima desde Río Blanco por Paso Superior hasta la Brecha de los Italianos, y desde ahí por roca.',
     providers: []},
    {id: 'torre', name: 'Cerro Torre', alt: 3128, lon: -73.0992, lat: -49.2919, route: 'Vía de los Ragni, cara oeste',
     time: '5 a 7 días', level: 'Experta · hielo y hongos de escarcha', photo: 'img/torre-s.webp',
     desc: 'Una de las cumbres más difíciles del mundo. La vía clásica sube por la cara oeste, entre hongos de hielo, con una aproximación larga por el glaciar.',
     providers: []},
    {id: 'poincenot', name: 'Poincenot', alt: 3002, lon: -73.0398, lat: -49.2805, route: 'Whillans-Cochrane',
     time: '2 a 3 días', level: 'Técnica · nieve, hielo y roca', photo: 'img/glaciar-agujas-s.webp',
     desc: 'La aguja vecina del Fitz Roy. La vía clásica combina una canaleta de nieve y hielo con largos de roca.',
     providers: []},
    {id: 'guillaumet', name: 'Guillaumet', alt: 2574, lon: -73.0330, lat: -49.2609, route: 'Comesaña-Fonrouge',
     time: '2 días', level: 'Técnica · roca', photo: 'img/alpinismo-s.webp',
     desc: 'La puerta de entrada al alpinismo en el macizo: la aguja más accesible del cordón del Fitz Roy, con vista al hielo continental.',
     providers: []},
    {id: 'saintex', name: 'Saint-Exupéry', alt: 2558, lon: -73.0388, lat: -49.2882, route: 'Chiaro di Luna',
     time: '2 a 3 días', level: 'Técnica alta · roca', photo: 'img/cumbre-s.webp',
     desc: 'Una de las líneas de roca más lindas de la zona, larga y sostenida, sobre el glaciar de la Laguna Sucia.',
     providers: []}
  ],

  // Guías y agencias: id: {name, type, blurb, web, wa, prices: {<ruta o cumbre>: 'USD 95'}}; después se suma el id en `providers` de la ruta
  providers: {},

  // Lugares del pueblo. generic: servicio público, sin botones de comercio. Ubicaciones de OpenStreetMap.
  // Un comercio lleva además: price, wa (solo números), web, photo.
  places: [
    {id: 'guardaparques', cat: 'servicios', kind: 'Guardaparques', name: 'Centro de Visitantes · Guardaparques', lon: -72.88136, lat: -49.33754,
     addr: 'Entrada del pueblo', hours: '9 a 17 h (confirmar en temporada baja)',
     desc: 'Estado de los senderos y registro de travesías.', generic: true},
    {id: 'terminal', cat: 'servicios', kind: 'Terminal de ómnibus', name: 'Terminal de ómnibus', lon: -72.88289, lat: -49.33360,
     addr: 'Entrada del pueblo', desc: 'Llegada y salida de los micros a El Calafate.', generic: true},
    {id: 'salud', cat: 'servicios', kind: 'Salud', name: 'Puesto sanitario', lon: -72.88585, lat: -49.33341,
     desc: 'Atención primaria. Emergencias en montaña: avisar también a guardaparques.', generic: true},
    {id: 'cajero', cat: 'servicios', kind: 'Cajero automático', name: 'Cajero del banco', lon: -72.88558, lat: -49.33190,
     desc: 'Puede quedarse sin efectivo en temporada alta: conviene llegar al pueblo con algo encima.', generic: true},
    {id: 'cajero-terminal', cat: 'servicios', kind: 'Cajero automático', name: 'Cajero de la terminal', lon: -72.88313, lat: -49.33371,
     addr: 'Terminal de ómnibus', desc: 'Puede quedarse sin efectivo en temporada alta.', generic: true},
    {id: 'nafta', cat: 'servicios', kind: 'Estación de servicio', name: 'Estación de servicio', lon: -72.87101, lat: -49.33930,
     addr: 'Ruta 23, entrada del pueblo', desc: 'Cargá antes de salir a Lago del Desierto.', generic: true},
    {id: 'policia', cat: 'servicios', kind: 'Policía', name: 'Comisaría', lon: -72.88873, lat: -49.32759, generic: true}
  ],

  // Álbum de figuritas: se ganan llegando al lugar con el GPS. Todos los puntos son lugares reales de OpenStreetMap.
  // r: a cuántos metros vale; ruta/cumbre: la ficha que explica cómo llegar; x: extra (no cuenta para completar);
  // t: de temporada [desde, hasta, texto]; mira: a qué cerro apunta el dibujo. Después de cambiar algo: python tools/album.py <carpeta>
  album: {
    secs: [
      {id: 'lagunas', name: 'Lagunas y cascadas'}, {id: 'miradores', name: 'Miradores'},
      {id: 'campamentos', name: 'Campamentos y refugios'}, {id: 'cumbres', name: 'Cumbres y pasos'}
    ],
    figs: [
      {id: 'lag-tres', s: 'lagunas', name: 'Laguna de los Tres', ll: [-72.98572, -49.27979], r: 350, ruta: 'tres', mira: [-73.0432, -49.2712]},
      {id: 'lag-capri', s: 'lagunas', name: 'Laguna Capri', ll: [-72.93130, -49.30330], r: 400, ruta: 'tres', mira: [-73.0432, -49.2712]},
      {id: 'lag-torre', s: 'lagunas', name: 'Laguna Torre', ll: [-72.98893, -49.33010], r: 350, ruta: 'torre', mira: [-73.0992, -49.2919]},
      {id: 'lag-madre', s: 'lagunas', name: 'Laguna Madre', ll: [-72.95230, -49.29548], r: 400, ruta: 'madre', mira: [-73.0432, -49.2712]},
      {id: 'lag-hija', s: 'lagunas', name: 'Laguna Hija', ll: [-72.95008, -49.30567], r: 350, ruta: 'madre'},
      {id: 'lag-desierto', s: 'lagunas', name: 'Lago del Desierto', ll: [-72.89094, -49.08284], r: 500, ruta: 'desierto'},
      {id: 'chorrillo', s: 'lagunas', tono: 'cascadas', name: 'Chorrillo del Salto', ll: [-72.90771, -49.29552], r: 150, ruta: 'chorrillo'},

      {id: 'condores', s: 'miradores', name: 'Mirador de los Cóndores', ll: [-72.88036, -49.33952], r: 150, ruta: 'condores', mira: [-73.0432, -49.2712]},
      {id: 'aguilas', s: 'miradores', name: 'Mirador de las Águilas', ll: [-72.87099, -49.35033], r: 150, ruta: 'aguilas'},
      {id: 'mir-vueltas', s: 'miradores', name: 'Mirador Río de las Vueltas', ll: [-72.89873, -49.31652], r: 150, ruta: 'tres'},
      {id: 'mir-fitz', s: 'miradores', name: 'Mirador Fitz Roy', ll: [-72.92007, -49.30023], r: 200, ruta: 'mfitz', mira: [-73.0432, -49.2712]},
      {id: 'margarita', s: 'miradores', name: 'Mirador Cascada Margarita', ll: [-72.90435, -49.33610], r: 150, ruta: 'torre'},
      {id: 'mir-torre', s: 'miradores', name: 'Mirador del Torre', ll: [-72.92710, -49.33278], r: 200, ruta: 'torre', mira: [-73.0992, -49.2919]},
      {id: 'maestri', s: 'miradores', name: 'Mirador Maestri', ll: [-73.00176, -49.31820], r: 200, ruta: 'maestri', mira: [-73.0992, -49.2919]},
      {id: 'piedras-blancas', s: 'miradores', name: 'Mirador Piedras Blancas', ll: [-72.94976, -49.26461], r: 200, ruta: 'pilar', mira: [-73.0076, -49.2624]},

      {id: 'poincenot', s: 'campamentos', name: 'Campamento Poincenot', ll: [-72.96091, -49.28123], r: 250, ruta: 'tres', mira: [-73.0432, -49.2712]},
      {id: 'agostini', s: 'campamentos', name: 'Campamento De Agostini', ll: [-72.98650, -49.32600], r: 250, ruta: 'torre', mira: [-73.0992, -49.2919]},
      {id: 'fraile', s: 'campamentos', name: 'Piedra del Fraile', ll: [-73.01365, -49.22744], r: 250, ruta: 'cuadrado'},

      {id: 'pliegue', s: 'cumbres', name: 'Loma del Pliegue Tumbado', ll: [-72.96752, -49.35944], alt: 1520, r: 200, ruta: 'loma', mira: [-73.0700, -49.2800]},

      {id: 'toro', s: 'campamentos', x: 1, name: 'Campamento Laguna Toro', ll: [-73.04050, -49.38517], r: 300, ruta: 'huemul'},
      {id: 'viento-camp', s: 'campamentos', x: 1, name: 'Refugio Paso del Viento', ll: [-73.10668, -49.42576], r: 250, ruta: 'huemul'},
      {id: 'temp', s: 'campamentos', x: 1, name: 'Bahía de los Témpanos', ll: [-72.98606, -49.48005], r: 350, ruta: 'huemul'},
      {id: 'paso-viento', s: 'cumbres', x: 1, name: 'Paso del Viento', ll: [-73.11361, -49.39618], alt: 1428, r: 200, ruta: 'huemul'},
      {id: 'paso-huemul', s: 'cumbres', x: 1, name: 'Paso Huemul', ll: [-73.01469, -49.48623], alt: 1012, r: 200, ruta: 'huemul'},
      {id: 'paso-cuadrado', s: 'cumbres', x: 1, name: 'Paso del Cuadrado', ll: [-73.03890, -49.24806], r: 200, ruta: 'cuadrado', mira: [-73.0432, -49.2712]},
      {id: 'paso-marconi', s: 'cumbres', x: 1, name: 'Paso Marconi', ll: [-73.14414, -49.18585], alt: 1517, r: 300, ruta: 'hielo'},
      {id: 'cer-solo', s: 'cumbres', x: 1, name: 'Cerro Solo', ll: [-73.02771, -49.34291], alt: 2121, r: 200, ruta: 'solo', mira: [-73.0992, -49.2919]},
      {id: 'cer-fitz', s: 'cumbres', x: 1, name: 'Fitz Roy', ll: [-73.0432, -49.2712], alt: 3405, r: 150, cumbre: 'fitz'},
      {id: 'cer-torre', s: 'cumbres', x: 1, name: 'Cerro Torre', ll: [-73.0992, -49.2919], alt: 3128, r: 150, cumbre: 'torre'},
      {id: 'cer-poincenot', s: 'cumbres', x: 1, name: 'Poincenot', ll: [-73.0398, -49.2805], alt: 3002, r: 150, cumbre: 'poincenot'},
      {id: 'cer-guillaumet', s: 'cumbres', x: 1, name: 'Guillaumet', ll: [-73.0330, -49.2609], alt: 2574, r: 150, cumbre: 'guillaumet'},
      {id: 'cer-saintex', s: 'cumbres', x: 1, name: 'Saint-Exupéry', ll: [-73.0388, -49.2882], alt: 2558, r: 150, cumbre: 'saintex'},

      {id: 'lengas', s: 'miradores', tono: 'otono', x: 1, name: 'Las lengas en otoño', ll: [-72.96091, -49.28123], r: 2500, ruta: 'tres', mira: [-73.0432, -49.2712], t: ['03-25', '04-30', 'de fines de marzo a fines de abril']}
    ]
  },

  // Descuentos acordados con cada comercio o guía: id: {pct: 10, es: 'en la estadía', en: 'off your stay'}
  deals: {}
};
