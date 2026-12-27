// English text for the guide. Only what changes from data.js; place and route names stay in Spanish
// (that is how they appear on trail signs and maps), except the circuits, which English guides name.
window.GUIA_EN = {
  zones: [{id: 'todo', name: 'Fitz & Torre'}, {id: 'pueblo', name: 'The town'}, {id: 'condores', name: 'Cóndores & Águilas'}, {id: 'electrico', name: 'Eléctrico river'},
    {id: 'hielo', name: 'Ice Field'}, {id: 'huemul', name: 'Huemul circuit'}],
  cats: {
    rutas: {name: 'Hiking'}, ascensiones: {name: 'Climbing'}, esqui: {name: 'Ski'},
    dormir: {name: 'Stay'}, comer: {name: 'Eat'}, servicios: {name: 'Services'}
  },

  routes: {
    tres: {dif: 'Medium-hard', time: '8–10 h round trip',
           desc: 'The Fitz Roy classic: lenga forest, Laguna Capri and a steep last kilometre up to the lake at the foot of the wall.'},
    torre: {dif: 'Medium', time: '6–8 h round trip',
           desc: 'Up the Fitz Roy river valley to the lake and the Grande glacier, with Cerro Torre straight ahead on a clear day.'},
    loma: {dif: 'Medium-hard', time: '7–8 h round trip', desc: 'From the Visitor Center through steppe and forest to a rounded, windy summit: the one viewpoint with both Fitz Roy and Cerro Torre in sight.', note: 'Yellow stakes mark the last stretch. Go on a clear day with little wind.'},
    maestri: {dif: 'Medium', time: '1 h one way from the lake', desc: 'Continues from Laguna Torre along the moraine until you face the Grande glacier. Very exposed to the wind.', note: 'Distance is counted from Laguna Torre.'},
    mfitz: {dif: 'Medium', time: '1 h 30 from town', desc: 'The other branch of the Laguna de los Tres trail: at the fork, take this viewpoint instead of Laguna Capri. Many go up one way and down the other.', note: 'Distance covers only this stretch, between the two forks.'},
    madre: {dif: 'Medium', time: '2 h 30 from trail to trail', desc: 'Links the Laguna Torre and Fitz Roy trails along both lakes, so you can do the two valleys without going back to town.', note: 'Distance covers only the link: add the walk from town.'},
    pilar: {name: 'El Pilar and Piedras Blancas', dif: 'Medium', time: '2 h to Poincenot', desc: 'The northern way in: from Hostería El Pilar through forest, past the Piedras Blancas glacier viewpoint, to Poincenot, where the climb to Laguna de los Tres begins.', note: 'You get to El Pilar by transfer, along route 41.'},
    chorrillo: {dif: 'Easy', time: '40 min one way', desc: 'A 20-metre waterfall in the forest, almost flat all the way. You can also drive there on route 41 and walk 10 minutes from the car park.'},
    condores: {dif: 'Easy', time: '45 min one way', desc: 'The shortest walk from town: a view of El Chaltén, the Río de las Vueltas and the whole range.'},
    aguilas: {dif: 'Easy', time: '1 h one way', desc: 'Starts on the same trail as Los Cóndores and looks the other way: the steppe and Lake Viedma.'},
    desierto: {dif: 'Medium', time: '6 h to the north end', desc: 'Follows the lake through the forest, from the south end to the north end.', note: 'The south end is 37 km from town on route 41. Check beforehand how you will get back.'},
    huemul: {note: 'You must register at the Park Visitor Center before setting out.', name: 'Huemul Circuit', dif: 'Hard', time: '4 days',
           desc: 'Four-day traverse: Laguna Toro, the Río Túnel crossing on a zip line, Paso del Viento facing the ice cap, Paso Huemul and down to Lake Viedma.'},
    cuadrado: {dif: 'Hard', time: '2–3 days (to be confirmed)',
           desc: 'From Río Eléctrico via Piedra del Fraile up to Paso del Cuadrado, facing the north side of Fitz Roy.'},
    hielo: {note: 'You must register at the Park Visitor Center before setting out.', name: 'Ice Cap Circuit', dif: 'Expert', time: '7–10 days',
           desc: 'Expedition on the Southern Patagonian Ice Field: Paso Marconi, the plateau and back over Paso del Viento. Roped up, with a UIAGM/IFMGA guide.'},
    solo: {dif: 'Hard · glacier', time: '2–3 days', season: 'July to October, snow permitting',
           desc: 'Along the Laguna Torre trail, then on skis up the Cerro Solo glacier with Cerro Torre in front. Long run down toward the Fitz Roy valley.',
           note: 'The last stretch, from Laguna Torre to the summit, is drawn approximately.'},
    pliegue: {dif: 'Medium', time: '1 day', season: 'July to September, snow permitting',
           desc: 'The closest ski tour to town: walk out from the Visitor Center and ski the rolling hills facing Fitz Roy and Cerro Torre.'}
  },

  album: {
    secs: [{id: 'lagunas', name: 'Lakes and waterfalls'}, {id: 'miradores', name: 'Viewpoints'}, {id: 'campamentos', name: 'Camps and huts'}, {id: 'cumbres', name: 'Summits and passes'}],
    figs: [{id: 'lengas', name: 'Lengas in autumn', t: ['03-25', '04-30', 'from late March to late April']}]
  },

  summits: [
    {id: 'fitz', route: 'Franco-Argentine, via the Brecha de los Italianos', time: '3–5 days', level: 'Highly technical · rock and ice',
     desc: 'The highest summit of the massif. The approach goes from Río Blanco via Paso Superior to the Brecha de los Italianos, then on rock.'},
    {id: 'torre', route: 'Ragni route, west face', time: '5–7 days', level: 'Expert · ice and rime mushrooms',
     desc: 'One of the hardest summits in the world. The classic route climbs the west face through rime mushrooms, after a long glacier approach.'},
    {id: 'poincenot', time: '2–3 days', level: 'Technical · snow, ice and rock',
     desc: "Fitz Roy's neighbouring spire. The classic route combines a snow and ice couloir with rock pitches."},
    {id: 'guillaumet', time: '2 days', level: 'Technical · rock',
     desc: 'The gateway to alpine climbing in the massif: the most accessible spire of the Fitz Roy range, looking out over the ice cap.'},
    {id: 'saintex', time: '2–3 days', level: 'Highly technical · rock',
     desc: 'One of the finest rock lines in the area, long and sustained, above the Laguna Sucia glacier.'}
  ],

  places: [
    {id: 'guardaparques', kind: 'Park rangers', name: 'Visitor Center · Park rangers', addr: 'Town entrance', hours: '9 am–5 pm (check in low season)', desc: 'Trail conditions and trek registration.'},
    {id: 'terminal', kind: 'Bus terminal', name: 'Bus terminal', addr: 'Town entrance', desc: 'Buses to and from El Calafate.'},
    {id: 'salud', kind: 'Health', name: 'Health post', desc: 'Primary care. For mountain emergencies, also notify the park rangers.'},
    {id: 'cajero', kind: 'ATM', name: 'Bank ATM', desc: 'May run out of cash in high season: arrive in town with some on you.'},
    {id: 'cajero-terminal', kind: 'ATM', name: 'Bus terminal ATM', addr: 'Bus terminal', desc: 'May run out of cash in high season.'},
    {id: 'nafta', kind: 'Gas station', name: 'Gas station', addr: 'Route 23, town entrance', desc: 'Fill up before heading to Lago del Desierto.'},
    {id: 'policia', kind: 'Police', name: 'Police station'}
  ]
};
