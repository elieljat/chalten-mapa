// English text for the guide. Only what changes from data.js; place and route names stay in Spanish
// (that is how they appear on trail signs and maps), except the circuits, which English guides name.
window.GUIA_EN = {
  cats: {
    rutas: {name: 'Hiking'}, ascensiones: {name: 'Climbing'}, esqui: {name: 'Ski'},
    dormir: {name: 'Stay'}, comer: {name: 'Eat'}, servicios: {name: 'Services'}
  },

  routes: {
    tres: {dif: 'Medium-hard', time: '8–10 h round trip',
           desc: 'The Fitz Roy classic: lenga forest, Laguna Capri and a steep last kilometre up to the lake at the foot of the wall.'},
    torre: {dif: 'Medium', time: '6–8 h round trip',
           desc: 'Up the Fitz Roy river valley to the lake and the Grande glacier, with Cerro Torre straight ahead on a clear day.'},
    huemul: {name: 'Huemul Circuit', dif: 'Hard', time: '4 days',
           desc: 'Four-day traverse: Laguna Toro, the Río Túnel crossing on a zip line, Paso del Viento facing the ice cap, Paso Huemul and down to Lake Viedma.'},
    cuadrado: {dif: 'Hard', time: '2–3 days (to be confirmed)',
           desc: 'From Río Eléctrico via Piedra del Fraile up to Paso del Cuadrado, facing the north side of Fitz Roy.'},
    hielo: {name: 'Ice Cap Circuit', dif: 'Expert', time: '7–10 days',
           desc: 'Expedition on the Southern Patagonian Ice Field: Paso Marconi, the plateau and back over Paso del Viento. Roped up, with a UIAGM/IFMGA guide.'},
    solo: {dif: 'Hard · glacier', time: '2–3 days', season: 'July to October, snow permitting',
           desc: 'Along the Laguna Torre trail, then on skis up the Cerro Solo glacier with Cerro Torre in front. Long run down toward the Fitz Roy valley.',
           note: 'The last stretch, from Laguna Torre to the summit, is drawn approximately.'},
    pliegue: {dif: 'Medium', time: '1 day', season: 'July to September, snow permitting',
           desc: 'The closest ski tour to town: walk out from the Visitor Center and ski the rolling hills facing Fitz Roy and Cerro Torre.'}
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

  providers: {
    huella:    {type: 'Trekking agency', blurb: 'Daily departures in small groups, packed lunch and poles included.'},
    sastrugi:  {type: 'Ski touring guides', blurb: 'Ski tours with avalanche gear (beacon, shovel and probe) included.'},
    cordada:   {type: 'Mountain guides', blurb: 'A team of mountain guides. Private or group trips.'},
    mochila:   {type: 'Trekking guide', blurb: 'Sunrise departures with headlamps, to arrive with the first light.'},
    pasolento: {type: 'Trekking guide', blurb: 'A relaxed pace, designed for families and first long hikes.'},
    hieloroca: {type: 'UIAGM/IFMGA guides', blurb: 'Traverses with porters, expedition tents and technical gear included.'},
    altura:    {type: 'Mountain guides', blurb: 'Multi-day traverses with camps already set up.'},
    norte:     {type: 'UIAGM/IFMGA guides', blurb: 'Technical expeditions and alpine climbing in the massif.'}
  },

  places: [
    {id: 'tres-lenguas', kind: 'Hostel', price: 'Dorm bed from USD 25', hours: 'Reception 24 h',
     desc: 'Dorms and private rooms, a shared kitchen and gear storage for those heading out on a traverse.'},
    {id: 'nire-bajo', kind: 'Cabins', price: 'Cabin for 4 from USD 110', hours: 'Check-in from 2 pm',
     desc: 'Four wooden cabins with a full kitchen and a view of Fitz Roy from the deck.'},
    {id: 'piedra-lenta', kind: 'Inn', price: 'Double with breakfast from USD 140', hours: 'Reception 7 am–11 pm',
     desc: 'Family-run inn with a homemade breakfast and trail lunches on request.'},
    {id: 'camping-vueltas', kind: 'Campground', addr: 'North end of town', price: 'Pitch from USD 12 per person', hours: 'All day',
     desc: 'Sheltered pitches, an enclosed cooking hut, hot showers and a place to dry your clothes.'},
    {id: 'fonda-arriero', kind: 'Restaurant', price: 'Mains from USD 18', hours: '12–3 pm and 7:30–11:30 pm',
     desc: 'Spit-roasted lamb, mountain stews and homemade pasta.'},
    {id: 'tirolesa', kind: 'Brewpub', price: 'Pint from USD 5', hours: '5 pm–1 am',
     desc: "Craft beer brewed in town, sharing boards and a chalkboard with tomorrow's forecast."},
    {id: 'doble-nudo', kind: 'Café', price: 'Coffee and cake from USD 6', hours: '7 am–8 pm',
     desc: 'Opens early for hikers: specialty coffee and lunches to take on the trail.'},
    {id: 'la-huella', kind: 'Bakery', price: 'A dozen medialunas from USD 7', hours: '6:30 am–9 pm',
     desc: 'Sourdough bread, pastries and calafate alfajores.'},
    {id: 'equipo-vertical', kind: 'Gear rental', price: 'Tent from USD 12 per day', hours: '8 am–9 pm',
     desc: 'Tents, sleeping bags, crampons, ice axes and boots. Book online and pick up the day before.'},
    {id: 'ruta23', kind: 'Shuttle to El Calafate', addr: 'Bus terminal', price: 'Van to El Calafate from USD 40', hours: 'Departures 8 am, 1 pm and 6 pm',
     desc: 'Daily vans to El Calafate and the airport. Also transfers to Río Eléctrico and Lago del Desierto.'},
    {id: 'cajero', kind: 'ATM', name: 'ATM', hours: '24 h (may run out of cash in high season)',
     desc: 'Best to arrive in town with cash.'},
    {id: 'nafta', kind: 'Gas station', name: 'Gas station', addr: 'Route 23, town entrance', hours: 'Hours to be confirmed',
     desc: 'The only gas station in town. Fill up before heading to Lago del Desierto.'},
    {id: 'farmacia', kind: 'Pharmacy', hours: '9 am–1 pm and 4–9 pm',
     desc: 'Mountain first-aid kits, sunscreen and blister care for the first hikes.'},
    {id: 'salud', kind: 'Health', name: 'Health post', addr: 'Approximate location', hours: '24 h emergency care',
     desc: 'Primary care and emergencies. For mountain emergencies, also notify the park rangers.'},
    {id: 'guardaparques', kind: 'Park rangers', name: 'Visitor Center · Park rangers', addr: 'Town entrance (approximate location)', hours: 'Hours to be confirmed',
     desc: 'Trail conditions, traverse registration and talks for visitors.'}
  ]
};
