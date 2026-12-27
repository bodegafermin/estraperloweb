# -*- coding: utf-8 -*-
"""
ÚNICA FUENTE DE CONTENIDO de la web de Estraperlo.
Edita aquí textos, precios, horarios y fotos; luego ejecuta:  python3 build.py
Cualquier texto con el formato [PENDIENTE: ...] se pinta resaltado en la web
para que no se te escape nada antes de publicar (build.py los cuenta y lista).
"""

DOMAIN = "https://estraperlobarceloneta.com"
LANGS = ["ca", "es", "en"]
FERMIN = {"ca": "https://bodegafermin.com/", "es": "https://bodegafermin.com/es/", "en": "https://bodegafermin.com/en/"}

FERMIN_BIZ = {
    "instagram": "https://www.instagram.com/bodegafermin/",
    "facebook": "https://www.facebook.com/bodegafermin",
    "map": "https://www.google.com/maps/search/?api=1&query=Bodega+Fermin%2C+Carrer+de+Sant+Carles+18%2C+08003+Barcelona",
}

BIZ = {
    "name": "Estraperlo",
    "street": "Carrer de l'Atlàntida, 65",
    "postal": "08003",
    "city": "Barcelona",
    "phone_display": "659 000 155",
    "phone_tel": "+34659000155",
    "instagram": "https://www.instagram.com/estraperlobarceloneta/",
    "facebook": "https://www.facebook.com/estraperlobarceloneta",
    "instagram_handle": "@estraperlobarceloneta",
    "map": "https://maps.app.goo.gl/8FtVVva6acVKcaTC7",
    # (días schema.org, abre, cierra, [día índice 0=lunes])
    "hours": [
        (["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "18:00", "00:00"),
        (["Saturday", "Sunday"], "12:00", "00:00"),
    ],
}

# Llamada a la acción del hero. PENDIENTE de decidir: elige y ordena entre
# "call" (llamar), "directions" (cómo llegar), "instagram".  El primero es el botón principal.
HERO_CTAS = ["directions", "call"]

# Fotos: pon el nombre del archivo WebP (dentro de web/assets/img/) cuando las tengas.
# Mientras sea None, la web reserva el hueco vacío con su proporción.
PHOTOS = {
    "hero":   {"file": "hero.webp", "ratio": "16/10",  "alt": {"ca": "Interior d'Estraperlo: la barra amb les aixetes, les taules altes i la paret de maó", "es": "Interior de Estraperlo: la barra con los grifos, las mesas altas y la pared de ladrillo", "en": "Inside Estraperlo: the bar with the taps, high tables and the brick wall"}, "todo": "foto interior (barra/mesas) para el hero"},
    "local1": {"file": "barra.webp", "ratio": "4/5", "alt": {"ca": "Cassola de cuina de mercat i una canya de cervesa artesana sobre la barra de marbre d'Estraperlo", "es": "Cazuela de cocina de mercado y una caña de cerveza artesanal sobre la barra de mármol de Estraperlo", "en": "A cazuela of market cuisine and a glass of craft beer on Estraperlo's marble bar"}, "todo": "foto de la barra"},
    "local2": {"file": "platillos.webp", "ratio": "4/5",  "alt": {"ca": "Formatge gratinat amb figues i panceta, i una copa de vi negre sobre la taula de marbre", "es": "Queso gratinado con higos y panceta, y una copa de vino tinto sobre la mesa de mármol", "en": "Browned cheese with figs and pancetta, and a glass of red wine on the marble table"}, "todo": "foto de platillos en mesa"},
    "fachada": {"file": "fachada.webp", "ratio": "3/4", "alt": {"ca": "Entrada d'Estraperlo de nit, amb la porta de fusta, el rètol i el local il·luminat per dins", "es": "Entrada de Estraperlo de noche, con la puerta de madera, el rótulo y el local iluminado por dentro", "en": "Estraperlo's entrance at night, with the wooden door, the sign and the lit-up room inside"}, "todo": "foto de la fachada"},
}

# ------------------------------------------------------------------ UI / textos
T = {
"ca": {
    "locale": "ca_ES", "html_lang": "ca", "path": "",
    "title": "Estraperlo — Cuina de mercat, tapes i cervesa artesana · Barceloneta, Barcelona",
    "desc": "Estraperlo, a la Barceloneta (C/ de l'Atlàntida, 65): tapes i platets de temporada, vins de petits cellers i cervesa artesana de barril. Local germà de Bodega Fermin, a 50 metres.",
    "og_alt": "Estraperlo, cuina de mercat i cervesa artesana a la Barceloneta",
    "skip": "Salta al contingut",
    "nav": {"local": "El local", "carta": "La carta", "visita": "Horari i contacte"},
    "menu_btn": "Menú", "lang_label": "Idioma",
    "kicker": "Barceloneta · Barcelona",
    "tagline": "Cuina de mercat · Tapes i platets",
    "hero_tag": "Cuina de mercat · Tapes i platets · Cervesa artesana local",
    "lead": "Platets amb el segell del nostre chef acompanyat de tapes clàssiques, cervesa artesana i vins de petits cellers, en un ambient acollidor i informal.",
    "cta": {"call": "Truca'ns", "directions": "Com arribar", "instagram": "Instagram"},
    "open_now": "Obert ara", "closed_now": "Tancat ara", "closes_at": "tanca a les", "opens_at": "obre a les",
    "hero_hours": "Cada dia fins a mitjanit",
    "local_kicker": "El local",
    "local_h": "Cuina de mercat & Cervesa artesana local",
    "local_p": "Estraperlo és un racó petit i íntim, però informal, de la Barceloneta, amb barra i taules a l'interior. Oferim una carta on es barregen els nostres clàssics i les tapes tradicionals amb platets fora de carta de temporada, pensats per compartir i tastar una mica de tot. O si ho prefereixes, pots passar a fer l'aperitiu el cap de setmana o a prendre una de les nostres cerveses a mitja tarda, sempre amb la cuina oberta ininterrompudament.",
    "pillars": [("La carta", "Pots començar escollint entre les nostres braves o les patates amb allioli negre, la bomba o l’ensaladilla russa, el timbal d’albergínia amb formatge de cabra i mel, o el formatge tomino a la planxa amb botifarró negre de ceba i pinyons, melassa artesana de \"Mel de Terr\" i festucs. Seguir amb uns seitons fregits o uns calamarsons a l’andalusa, unes mandonguilles amb salsa de tomàquet al romaní o el secret de porc Duroc amb puré de moniato rostit i reducció de Porto. I acabar amb el nostre pastís de formatge o una crema catalana."), ("Cervesa artesana", "7 aixetes de cervesa artesana local, basada en una alta bebibilitat i que acompanyi el menjar sense estridències o bé gaudir únicament d’una bona cervesa, amb opcions sense gluten."), ("Vins de petits cellers", "Elaboradors petits: amb presència de vins ecològics i de poca intervenció que busquen el terroir i la personalitat de cada un dels cellers.")],
    "carta_kicker": "La carta",
    "carta_h": "Per compartir, a la barra o a taula",
    "carta_p": "Per a qualsevol dubte sobre intoleràncies o al·lèrgens, disposem d'una carta específica: demaneu-la al nostre equip o consulteu-la aquí.",
    "tabs": {"menu": "Tapes i platets", "wine": "Vins", "beer": "Cervesa artesana", "allergens": "Al·lèrgens"},
    "wine_h": "Carta de vins",
    "wine_tag": "Vins orgànics, tranquils, atrevits, salvatges, naturals",
    "wine_note": "Preus amb IVA inclòs.",
    "wine_tags": {"eco": "Ecològic", "nat": "Vi natural", "atl": "Vins atlàntics"},
    "beer_h": "Cervesa artesana",
    "beer_draught": "De barril",
    "beer_gf": "Sense gluten",
    "beer_gf_p": "Marcades amb aquesta etiqueta a la llista de barril:",
    "beer_na": "Sense alcohol",
    "gf_tag": "Sense gluten",
    "all_h": "Al·lèrgens",
    "all_p": "Indiquem els al·lèrgens de cada plat segons els ingredients que fem servir. Elaborem diferents plats al mateix espai i amb els mateixos estris, i alguns ingredients poden contenir traces d'altres al·lèrgens des del proveïdor. Davant d'al·lèrgies o intoleràncies greus, confirmeu-ho sempre amb el nostre equip.",
    "all_links": [("plato", "Al·lèrgens per plat"), ("alergeno", "Plats a evitar per al·lèrgen"), ("croquetas", "Al·lèrgens de les croquetes")],
    "all_pdf": "PDF",
    "visita_kicker": "Visita'ns",
    "visita_h": "Horari i contacte",
    "hours_h": "Horari",
    "hours_rows": [("De dilluns a divendres", "18:00 – 24:00"), ("Dissabte i diumenge", "12:00 – 24:00")],
    "contact_h": "Contacte",
    "address_h": "Adreça",
    "no_res": "No treballem amb reserves: vine quan vulguis.",
    "map_btn": "Obrir a Google Maps",
    "sister_map": "Obrir a Google Maps Bodega Fermin",
    "sister_h": "A 50 metres: Bodega Fermin",
    "sister_p": "El nostre altre local, al carrer de Sant Carles, 18.",
    "sister_hl": "Cervesa Artesana & Vermut & Vins & Gins & Tapes, Platets i Conserves.",
    "sister_btn": "Visita Bodega Fermin",
    "footer": "Cuina de mercat · Tapes i platets · Cervesa Artesana",
    "price_note": "Preus amb IVA inclòs",
},
"es": {
    "locale": "es_ES", "html_lang": "es", "path": "es/",
    "title": "Estraperlo — Cocina de mercado, tapas y cerveza artesanal · Barceloneta, Barcelona",
    "desc": "Estraperlo, en la Barceloneta (C/ de l'Atlàntida, 65): tapas y platillos de temporada, vinos de pequeñas bodegas y cerveza artesanal de tirador. Local hermano de Bodega Fermin, a 50 metros.",
    "og_alt": "Estraperlo, cocina de mercado y cerveza artesanal en la Barceloneta",
    "skip": "Saltar al contenido",
    "nav": {"local": "El local", "carta": "La carta", "visita": "Horario y contacto"},
    "menu_btn": "Menú", "lang_label": "Idioma",
    "kicker": "Barceloneta · Barcelona",
    "tagline": "Cocina de mercado · Tapas y platillos",
    "hero_tag": "Cocina de mercado · Tapas y platillos · Cerveza artesanal local",
    "lead": "Platillos con el sello de nuestro chef, acompañados de tapas clásicas, cerveza artesanal y vinos de pequeñas bodegas, en un ambiente acogedor e informal.",
    "cta": {"call": "Llámanos", "directions": "Cómo llegar", "instagram": "Instagram"},
    "open_now": "Abierto ahora", "closed_now": "Cerrado ahora", "closes_at": "cierra a las", "opens_at": "abre a las",
    "hero_hours": "Cada día hasta medianoche",
    "local_kicker": "El local",
    "local_h": "Cocina de mercado & Cerveza artesanal local",
    "local_p": "Estraperlo es un rincón pequeño e íntimo, pero informal, de la Barceloneta, con barra y mesas en el interior. Ofrecemos una carta donde se mezclan nuestros clásicos y las tapas tradicionales con platillos fuera de carta de temporada, pensados para compartir y probar un poco de todo. O, si lo prefieres, puedes pasarte a tomar el aperitivo el fin de semana o a tomar una de nuestras cervezas a media tarde, siempre con la cocina abierta de forma ininterrumpida.",
    "pillars": [("La carta", "Puedes empezar eligiendo entre nuestras bravas o las patatas con allioli negro, la bomba o la ensaladilla rusa, el timbal de berenjena con queso de cabra y miel, o el queso tomino a la plancha con morcilla de cebolla y piñones, melaza artesanal de \"Mel de Terr\" y pistacho. Seguir con unos boquerones fritos o unos calamarcitos a la andaluza, unas albóndigas con salsa de tomate al romero o el secreto de cerdo Duroc con puré de boniato asado y reducción de Oporto. Y terminar con nuestra tarta de queso o una crema catalana."), ("Cerveza artesanal", "7 grifos de cerveza artesanal local, de gran bebibilidad, que acompaña la comida sin estridencias o para disfrutar solo de una buena cerveza, con opciones sin gluten."), ("Vinos de pequeñas bodegas", "Elaboradores pequeños: con presencia de vinos ecológicos y de poca intervención que buscan el terroir y la personalidad de cada una de las bodegas.")],
    "carta_kicker": "La carta",
    "carta_h": "Para compartir, en la barra o en la mesa",
    "carta_p": "Para cualquier duda sobre intolerancias o alérgenos, disponemos de una carta específica: pídesela a nuestro equipo o consúltala aquí.",
    "tabs": {"menu": "Tapas y platillos", "wine": "Vinos", "beer": "Cerveza artesanal", "allergens": "Alérgenos"},
    "wine_h": "Carta de vinos",
    "wine_tag": "Vinos orgánicos, tranquilos, atrevidos, salvajes, naturales",
    "wine_note": "Precios con IVA incluido.",
    "wine_tags": {"eco": "Ecológico", "nat": "Vino natural", "atl": "Vinos atlánticos"},
    "beer_h": "Cerveza artesanal",
    "beer_draught": "De tirador",
    "beer_gf": "Sin gluten",
    "beer_gf_p": "Marcadas con esta etiqueta en la lista de tirador:",
    "beer_na": "Sin alcohol",
    "gf_tag": "Sin gluten",
    "all_h": "Alérgenos",
    "all_p": "Indicamos los alérgenos de cada plato según los ingredientes que utilizamos. Elaboramos diferentes platos en el mismo espacio y con los mismos utensilios, y algunos ingredientes pueden contener trazas de otros alérgenos desde el proveedor. Ante alergias o intolerancias graves, confírmalo siempre con nuestro equipo.",
    "all_links": [("plato", "Alérgenos por plato"), ("alergeno", "Platos a evitar por alérgeno"), ("croquetas", "Alérgenos de las croquetas")],
    "all_pdf": "PDF",
    "visita_kicker": "Visítanos",
    "visita_h": "Horario y contacto",
    "hours_h": "Horario",
    "hours_rows": [("De lunes a viernes", "18:00 – 24:00"), ("Sábado y domingo", "12:00 – 24:00")],
    "contact_h": "Contacto",
    "address_h": "Dirección",
    "no_res": "No trabajamos con reservas: ven cuando quieras.",
    "map_btn": "Abrir en Google Maps",
    "sister_map": "Abrir en Google Maps Bodega Fermin",
    "sister_h": "A 50 metros: Bodega Fermin",
    "sister_p": "Nuestro otro local, en la calle de Sant Carles, 18.",
    "sister_hl": "Cerveza artesanal & Vermut & Vinos & Gins & Tapas, Platillos y Conservas.",
    "sister_btn": "Visita Bodega Fermin",
    "footer": "Cocina de mercado · Tapas y platillos · Cerveza Artesanal",
    "price_note": "Precios con IVA incluido",
},
"en": {
    "locale": "en_GB", "html_lang": "en", "path": "en/",
    "title": "Estraperlo — Market cuisine, tapas and craft beer · Barceloneta, Barcelona",
    "desc": "Estraperlo, in Barceloneta (C/ de l'Atlàntida, 65): seasonal tapas and small plates, wines from small cellars and craft beer on tap. Sister venue of Bodega Fermin, 50 metres away.",
    "og_alt": "Estraperlo, market cuisine and craft beer in Barceloneta",
    "skip": "Skip to content",
    "nav": {"local": "The place", "carta": "Menu", "visita": "Hours & contact"},
    "menu_btn": "Menu", "lang_label": "Language",
    "kicker": "Barceloneta · Barcelona",
    "tagline": "Market cuisine · Tapas and small plates",
    "hero_tag": "Market cuisine · Tapas and small plates · Local craft beer",
    "lead": "Small plates with our chef's signature, alongside classic tapas, craft beer and wines from small cellars, in a cosy, informal setting.",
    "cta": {"call": "Call us", "directions": "Get directions", "instagram": "Instagram"},
    "open_now": "Open now", "closed_now": "Closed now", "closes_at": "closes at", "opens_at": "opens at",
    "hero_hours": "Every day until midnight",
    "local_kicker": "The place",
    "local_h": "Market cuisine & Local craft beer",
    "local_p": "Estraperlo is a small, intimate yet informal corner of Barceloneta, with a bar and tables indoors. Our menu mixes our own classics and traditional tapas with seasonal off-menu small plates, made for sharing and tasting a little of everything. Or, if you prefer, drop by for a weekend aperitif or a mid-afternoon beer, always with the kitchen open non-stop.",
    "pillars": [("The menu", "You can start with our bravas or the potatoes with black garlic allioli, the spicy meat bomb or the ensaladilla rusa, the aubergine timbale with goat cheese and honey, or the griddled tomino cheese with onion and pine nut black pudding, artisan \"Mel de Terr\" honey molasses and pistachios. Follow with fried fresh anchovies or Andalusian-style baby squid, meatballs in rosemary tomato sauce or the Duroc pork secreto with roasted sweet potato purée and port wine reduction. And finish with our cheesecake or a Catalan cream."), ("Craft beer", "7 taps of local craft beer, highly drinkable, made to go with food without getting in the way, or simply to enjoy a good beer on its own, with gluten-free options."), ("Wines from small cellars", "Small producers: organic and low-intervention wines that look for the terroir and the personality of each cellar.")],
    "carta_kicker": "Menu",
    "carta_h": "To share, at the bar or at the table",
    "carta_p": "For any question about intolerances or allergens we have a dedicated menu: ask our team or check it here.",
    "tabs": {"menu": "Tapas & small plates", "wine": "Wines", "beer": "Craft beer", "allergens": "Allergens"},
    "wine_h": "Wine list",
    "wine_tag": "Organic, still, daring, wild, natural wines",
    "wine_note": "Prices include VAT.",
    "wine_tags": {"eco": "Organic", "nat": "Natural wine", "atl": "Atlantic wines"},
    "beer_h": "Craft beer",
    "beer_draught": "On tap",
    "beer_gf": "Gluten-free",
    "beer_gf_p": "Marked with this label in the tap list:",
    "beer_na": "Alcohol-free",
    "gf_tag": "Gluten-free",
    "all_h": "Allergens",
    "all_p": "We list the allergens in each dish according to the ingredients we use. We prepare different dishes in the same space with the same utensils, and some ingredients may carry traces of other allergens from the supplier. If you have a severe allergy or intolerance, always confirm with our team.",
    "all_links": [("plato", "Allergens by dish"), ("alergeno", "Dishes to avoid by allergen"), ("croquetas", "Croquette allergens")],
    "all_pdf": "PDF",
    "visita_kicker": "Visit us",
    "visita_h": "Hours & contact",
    "hours_h": "Opening hours",
    "hours_rows": [("Monday to Friday", "18:00 – 24:00"), ("Saturday and Sunday", "12:00 – 24:00")],
    "contact_h": "Contact",
    "address_h": "Address",
    "no_res": "We don't take reservations: just drop by.",
    "map_btn": "Open in Google Maps",
    "sister_map": "Open Bodega Fermin in Google Maps",
    "sister_h": "50 metres away: Bodega Fermin",
    "sister_p": "Our other venue, on Carrer de Sant Carles, 18.",
    "sister_hl": "Craft beer & Vermouth & Wines & Gins & Tapas, Small plates and Tinned seafood.",
    "sister_btn": "Visit Bodega Fermin",
    "footer": "Market cuisine · Tapas and small plates · Craft Beer",
    "price_note": "Prices include VAT",
},
}

# ------------------------------------------------------------------ CARTA DE COMIDA
# (nombre, descripción o "", precio)
MENU = {
"ca": [
 ("VERMUTILLO", [("Olives", "", "3,30€"), ("La Gilda del Fermin", "", "2,40€"), ("Cornes de pell de bacallà amb allioli gratinat", "", "4€"), ("Croquetes", "Escalivada i romesco, Bolets i trufa, Gorgonzola, Gamba roja, Pernil ibèric, Pollastre rostit, Bacallà", "2,50€ / unitat"), ("Pa amb tomàquet", "", "3€")]),
 ("PER COMENÇAR I COMPARTIR", [
   ("\"Les Braves d'Estraperlo\"", "Patates amb allioli de romaní i la nostra salsa brava", "6,90€"),
   ("\"Les Negres de la Riba\"", "Patates amb allioli d'all negre", "6,90€"),
   ("Bomba de Carn de la casa", "", "3,90€"), ("Ensaladilla russa de la casa", "", "6,50€"),
   ("Bacallà en tempura i melmelada de pera", "", "9,90€"), ("Timbal d'albergínia amb formatge de cabra i mel", "", "9,90€"),
   ("Formatge tomino a la planxa amb botifarró negre de ceba i pinyons, melassa artesana de \"Mel de Terr\" i festucs", "", "10,40€"),
   ("Tomàquet de Barbastre amb burrata, cherries confitats i pesto d'alfàbrega", "", "12€"),
   ("Pebrots de Padrón", "", "6,50€"), ("Saltejat de bolets a l'ajillo", "", "8€"),
   ("Ou i pernil ibèric amb salsa tartufata i parmentier de moniato", "", "9,90€"),
   ("Carpaccio de vedella rubia gallega curada i madurada amb espècies de La Cala Albert Adrià", "", "19€"),
   ("Pernil Ibèric de Gla Enrique García", "(D.O. Guijuelo) Tallat a mà", "19,90€")]),
 ("DE LA PLATXETA I DE LA MAR", [
   ("Seitons fregits", "", "8€"), ("Sardines a la planxa amb oli d'all i julivert", "", "8,50€"),
   ("Calamarcets a l'andalusa", "", "12,60€"), ("Calamarcets a la planxa amb oli d'all i julivert", "", "14,50€"),
   ("Pop a la gallega", "", "16€"), ("Zamburinyes a la planxa amb all i julivert i un toc picant", "", "12,90€"),
   ("Gambots a la planxa", "", "10€")]),
 ("LES CARNÍVORES", [
   ("Mandonguilles amb salsa de tomàquet al romaní", "", "9,50€"),
   ("Secret de porc Duroc amb puré de moniato rostit i reducció de Porto", "", "10,90€"),
   ("Tataki de filet de vedella Angus amb parmentier, chutney de ceba i oli de romaní", "", "16€"),
   ("Steak Tartar de filet de vedella", "", "15€"),
   ("Tires de pollastre cruixents amb maionesa de chipotle", "", "9,50€")]),
 ("POSTRES", [
   ("Pastís de formatge de la casa amb coulis de fruits vermells", "", "7€"), ("Crema catalana de la casa", "", "6€"),
   ("Crumble de carquinyolis i fruits vermells amb xocolata tèbia i gelat de Ratafia", "", "7,50€")]),
],
"es": [
 ("VERMUTILLO", [("Aceitunas", "", "3,30€"), ("La Gilda del Fermin", "", "2,40€"), ("Cortezas de piel de bacalao con allioli gratinado", "", "4€"), ("Croquetas", "Escalivada y romesco, Setas y trufa, Gorgonzola, Gamba roja, Jamón ibérico, Pollo rustido, Bacalao", "2,50€ / unidad"), ("Pan con tomate", "", "3€")]),
 ("PARA EMPEZAR Y COMPARTIR", [
   ("\"Las Bravas de Estraperlo\"", "Patatas con allioli de romero y nuestra salsa brava", "6,90€"),
   ("\"Les Negres de la Riba\"", "Patatas con allioli de ajo negro", "6,90€"),
   ("Bomba de Carne de la casa", "", "3,90€"), ("Ensaladilla Rusa de la casa", "", "6,50€"),
   ("Bacalao en tempura y mermelada de pera", "", "9,90€"), ("Timbal de Berenjena con queso de cabra y miel", "", "9,90€"),
   ("Queso tomino a la plancha con morcilla de cebolla y piñones, melaza artesanal de \"Mel de Terr\" y pistacho", "", "10,40€"),
   ("Tomate de Barbastro con burrata, cherries confitados y pesto de albahaca", "", "12€"),
   ("Pimientos del Padrón", "", "6,50€"), ("Salteado de setas al ajillo", "", "8€"),
   ("Huevo y jamón ibérico con salsa tartufata y parmentier de boniato", "", "9,90€"),
   ("Carpaccio de ternera rubia gallega curada y madurada con especias de La Cala Albert Adrià", "", "19€"),
   ("Jamón Ibérico de Bellota Enrique García", "(D.O. Guijuelo) Cortado a mano", "19,90€")]),
 ("DE LA PLATXETA Y DEL MAR", [
   ("Boquerones fritos", "", "8€"), ("Sardinas a la plancha con aceite de ajo y perejil", "", "8,50€"),
   ("Calamarcitos a la andaluza", "", "12,60€"), ("Calamarcitos a la plancha con aceite de ajo y perejil", "", "14,50€"),
   ("Pulpo a la gallega", "", "16€"), ("Zamburiñas a la plancha con ajo y perejil y un toque picante", "", "12,90€"),
   ("Gambones a la plancha", "", "10€")]),
 ("LAS CARNÍVORAS", [
   ("Albóndigas con salsa de tomate al romero", "", "9,50€"),
   ("Secreto de cerdo Duroc con puré de boniato asado y reducción de oporto", "", "10,90€"),
   ("Tataki de solomillo de ternera Angus con parmentier, chutney de cebolla y aceite de romero", "", "16€"),
   ("Steak Tartar de solomillo de ternera", "", "15€"),
   ("Tiras de pollo crujientes con mayonesa de chipotle", "", "9,50€")]),
 ("POSTRES", [
   ("Tarta de queso de la casa con coulis de frutos rojos", "", "7€"), ("Crema catalana de la casa", "", "6€"),
   ("Crumble de carquinyolis y frutos rojos con chocolate tibio y helado de Ratafia", "", "7,50€")]),
],
"en": [
 ("VERMUTILLO", [("Olives", "", "3,30€"), ("La Gilda del Fermin", "", "2,40€"), ("Cod skin crackling with gratinated allioli", "", "4€"), ("Croquettes", "Escalivada & romesco, Mushroom & truffle, Gorgonzola, Red prawn, Iberian ham, Roast chicken, Cod", "2,50€ / unit"), ("Catalan tomato bread", "", "3€")]),
 ("TO START AND SHARE", [
   ("\"Estraperlo's Bravas\"", "Potatoes with rosemary allioli and our brava sauce", "6,90€"),
   ("\"Les Negres de la Riba\"", "Potatoes with black garlic allioli", "6,90€"),
   ("Spicy Meat Bomb", "", "3,90€"), ("Ensaladilla Rusa", "Spanish potato salad", "6,50€"),
   ("Tempura cod with pear jam", "", "9,90€"), ("Aubergine timbale with goat cheese and honey", "", "9,90€"),
   ("Griddled tomino cheese with onion and pine nut black pudding, artisan \"Mel de Terr\" honey molasses and pistachios", "", "10,40€"),
   ("Barbastro tomato with burrata, confit cherry tomatoes and basil pesto", "", "12€"),
   ("Padrón peppers", "", "6,50€"), ("Sautéed mushrooms al ajillo (with garlic)", "", "8€"),
   ("Egg and Iberian ham with truffle sauce and sweet potato parmentier", "", "9,90€"),
   ("Carpaccio of Galician Rubia beef cured and aged with spices, by La Cala Albert Adrià", "", "19€"),
   ("Acorn-fed Iberian Ham Enrique García", "(D.O. Guijuelo) Hand-carved", "19,90€")]),
 ("FROM THE PLATXETA AND THE SEA", [
   ("Fried fresh anchovies", "", "8€"), ("Grilled sardines with garlic and parsley oil", "", "8,50€"),
   ("Andalusian-style fried baby squid", "", "12,60€"), ("Grilled baby squid with garlic and parsley oil", "", "14,50€"),
   ("Galician-style octopus", "", "16€"), ("Grilled queen scallops with garlic and parsley and a spicy touch", "", "12,90€"),
   ("Grilled king prawns", "", "10€")]),
 ("THE CARNIVORES", [
   ("Meatballs in rosemary tomato sauce", "", "9,50€"),
   ("Duroc pork secreto with roasted sweet potato purée and port wine reduction", "", "10,90€"),
   ("Angus beef tenderloin tataki with parmentier, onion chutney and rosemary oil", "", "16€"),
   ("Beef tenderloin steak tartare", "", "15€"),
   ("Crispy chicken strips with chipotle mayonnaise", "", "9,50€")]),
 ("DESSERTS", [
   ("Homemade cheesecake with red berry coulis", "", "7€"), ("Homemade Catalan cream", "", "6€"),
   ("Carquinyolis and red berry crumble with warm chocolate and Ratafia ice cream", "", "7,50€")]),
],
}

# ------------------------------------------------------------------ CARTA DE VINS (fuente: Carta_de_vins_A4_CA_v8.pdf)
# (nombre, bodega, uvas (CA), zona, precio, etiquetas)  etiquetas: eco / nat / atl
GRAPES = {"Moscatell d’Alexandria": {"es": "Moscatel de Alejandría", "en": "Muscat of Alexandria"}, "Macabeu": "Macabeo", "Garnatxa Negre": "Garnacha Tinta", "Garnatxa Blanca": "Garnacha Blanca", "Garnatxa Roja": "Garnacha Roja",
          "Garnatxa": "Garnacha", "Carinyena": "Cariñena", "Moscatell": "Moscatel"}
WINE_CATS = {
 "ca": {"blancs": "Blancs", "cava": "Cava", "negres": "Negres", "orange": "Orange / Brisats", "rosats": "Rosats"},
 "es": {"blancs": "Blancos", "cava": "Cava", "negres": "Tintos", "orange": "Orange / Brisados", "rosats": "Rosados"},
 "en": {"blancs": "White", "cava": "Cava", "negres": "Red", "orange": "Orange / Skin-contact", "rosats": "Rosé"},
}
WINES = [
 ("blancs", [
  ("Petit Clot dels Oms 2025", "Ca N’Estella", "Macabeu/Xarel·lo", "Penedès", "14,50€", ""),
  ("Vica 2024", "Blancher", "Xarel·lo/Moscatell d’Alexandria", "Penedès", "17€", ""),
  ("Vi Ciclista 2024", "Amat Montané", "Xarel·lo/Moscatell", "Vilafranca del Penedès", "24,50€", "nat"),
  ("Macabeu 2022", "Mas Rodó", "Macabeu", "Penedès", "24,50€", ""),
  ("Verdejo 2023", "Mas Rodó", "Verdejo", "Penedès", "28,50€", ""),
  ("Sàtirs 2025", "Celler Arché Pagès", "Macabeu", "Empordà", "17,50€", ""),
  ("Ravissó 2025", "Celler Arché Pagès", "Garnatxa Blanca/Garnatxa Roja", "Empordà", "18€", ""),
  ("Petit Saó 2025", "Mas Blanch i Jové", "Garnatxa/Macabeu/Viogner/Riesling", "Costers del Segre", "18,50€", "eco"),
  ("20 de Abril 2025", "Bodegas Verdeal", "Sauvignon Blanc", "Rueda", "16,50€", "eco"),
  ("Valdecuevas Verdejo 2025", "Valdecuevas", "Verdejo", "Rueda", "18,50€", ""),
  ("Flor de Margot 2023", "Adegas Valdavia", "Treixadura", "Ribeiro", "18€", ""),
  ("Cuñas Davia 2024", "Adegas Valdavia", "Treixadura/Albariño/Godello", "Ribeiro", "22€", ""),
  ("Vía Arxentea 2025", "Manuel Guerra Justo", "Godello/Treixadura", "Monterrei", "19€", ""),
  ("Pazo Cilleiro 2025", "Bodegas Muriel", "Albariño", "Rías Baixas", "19€", ""),
  ("Los Loros Listán Blanco 2024", "Juan Fco Fariña", "Listán Blanco", "Valle del Güímar", "32€", "atl"),
 ]),
 ("cava", [
  ("Capdevila Pujol Brut Nature Rsva 2022", "Blancher", "Xarel·lo/Parellada/Macabeu", "Penedès", "17,50€", ""),
 ]),
 ("negres", [
  ("Petit Clot dels Oms 2023", "Ca N’Estella", "Merlot/Cabernet Sauvignon", "Penedès", "14,50€", ""),
  ("Petit Saó 2022", "Mas Blanch i Jové", "Ull de Llebre/Garnatxa/Cabernet Sauvignon", "Costers del Segre", "18,50€", "eco"),
  ("Volador 2025", "Josep Grau & Fills", "Garnatxa Negre/Carinyena/Syrah", "Montsant", "18,50€", ""),
  ("Literal! 2024", "Celler Arché Pagès", "Carinyena", "Empordà", "19€", "nat"),
  ("Mas d’en Bernat 2024", "Celler Sabaté", "Garnatxa", "Priorat", "19€", ""),
  ("Plantadeta Roure 2022", "Celler Sabaté", "Garnatxa", "Priorat", "21,50€", ""),
  ("Mauleón Reserva 2016", "García de Olano", "Tempranillo", "Rioja", "24€", ""),
  ("Los Loros Listán Negro 2023", "Juan Fco Fariña", "Listán Negro", "Valle del Güímar", "30€", "atl"),
  ("Néptis Expresión 2017", "Bodegas Arco de Curiel", "Tempranillo", "Ribera del Duero", "39€", ""),
  ("Finca Rodma Selección 2023", "Finca Rodma", "Tempranillo", "Ribera del Duero", "42€", ""),
 ]),
 ("orange", [
  ("Orange 2021", "Mas Rodó", "Parellada", "Penedès", "24,50€", "nat"),
 ]),
 ("rosats", [
  ("Petit Clot dels Oms 2025", "Ca N’Estella", "Cabernet Sauvignon/Merlot", "Penedès", "14,50€", ""),
 ]),
]

# ------------------------------------------------------------------ CERVEZAS
# Precios: (1/2P, P, P+). ABV/precio None => [PENDIENTE].
# Las marcadas "igual" por el local (Ogham Pils, Dougall's IPA 4, Ogham Fruit Sour) mantienen
# lo que ya tenían en su carta anterior: aquí solo constan los datos que se han pasado.
BEERS = [
 # nombre, productor, estilo (texto o dict por idioma), abv, precios (28 cl, 47 cl, 56 cl), sin gluten
 ("Ogham Pils", "", "Pilsner", "5%", ("3,30€", "5€", "5,60€"), True),
 ("Dougall's IPA4", "", "IPA", "6,4%", ("3,90€", "6,30€", "7,00€"), True),
 ("Garage Soup", "", "NEIPA", "6%", ("4,20€", "6,70€", "7,50€"), False),
 ("Dougall's Leyenda", "", "Extra Special Bitter", "5,8%", ("3,70€", "5,60€", "6,50€"), False),
 ("Dougall's & Garage 18/20 Aniversario", "", "West Coast Pils", "6%", ("4€", "6,30€", "7€"), False),
 ("Ogham Fruited Sour", "", {"ca": "Fruited Sour Mango & Fruita de la Passió", "es": "Fruited Sour Mango & Fruta de la Pasión", "en": "Fruited Sour Mango & Passion Fruit"}, "4,8%", ("4,00€", "6,20€", "7,00€"), False),
 ("Ogham & Estraperlo La Clarita", "", "Radler", "2,4%", ("3,50€", "5,40€", "6€"), True),
]
# sin alcohol: (nombre, descripción corta, formato, precio)
BEERS_NA = [
 ("Einbecker Null Bock", "0,0%", "33 cl", "3,50€"),
 ("Clausthaler Amber Dry Hopped", "0,4%", "33 cl", "3,50€"),
]
