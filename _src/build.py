#!/usr/bin/env python3
"""Bouwt de statische site van Jammel'S Fotografie (verbetervoorstel).

Gebruik: python3 _src/build.py  (vanuit de map website/)
Schrijft index.html, <dienst>/index.html, prijzen/index.html, robots.txt en sitemap.xml.
"""
import json
import os
import re
from html import escape

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "_src")

# Voorstel: niet laten indexeren. Zet op False bij livegang.
PROPOSAL = True
BASE_URL = "https://jammels.nl"

SITE = {
    "name": "Jammel'S Fotografie",
    "owner": "Sabine Henzing",
    "phone": "06 302 11 130",
    "phone_link": "tel:+31630211130",
    "whatsapp": "https://wa.me/31630211130?text=" + "Hoi%20Sabine%2C%20ik%20wil%20graag%20kennismaken%20voor%20een%20fotoshoot.",
    "email": "jammelsfotografie@gmail.com",
    "city": "Wassenaar",
    "instagram": "https://www.instagram.com/jammels_fotografie/",
    "facebook": "https://www.facebook.com/sabinehenzingphotography",
    "tiktok": "https://www.tiktok.com/@jammels_photo",
}

import hashlib
VERSION = hashlib.md5(open(os.path.join(ROOT, "assets", "site.css"), "rb").read() + open(os.path.join(ROOT, "assets", "site.js"), "rb").read()).hexdigest()[:8]
IMAGES = json.load(open(os.path.join(SRC, "images.json")))

# Beschrijvingen per beeld, in de volgorde van de oude pagina's (voor alt-teksten).
ALTS = {
    "home": ["Zwart-witportret van een meisje", "Detail van een kanten trouwjurk", "Zwart-witportret van een man", "Handen van een bruidspaar met trouwringen", "Portret van een vrouw in zacht licht", "Portret van een jonge man aan tafel", "Zwart-witportret van een jongen", "Zwart-witportret van een man met zonnebril", "Bruid met haar ring", "Zwart-witportret van een vrouw", "Vrouw met laptop in het gras"],
    "weddings": ["Handen van een bruidspaar met trouwringen", "Bruid kijkt naar haar ring", "Detail van handen tijdens de ceremonie", "Trouwringen en bruidsaccessoires", "Bruidsschoenen", "Kanten detail van een trouwjurk", "Bruidspaar wisselt de ringen", "Detail van het pak van de bruidegom", "Bruidspaar voor een kasteel", "Bruidegom met zijn getuigen", "Bruidsboeket met witte rozen", "Bruidspaar wandelt door de tuin", "Bruidspaar in zwart-wit", "Bruid in zwart-wit", "Bruidspaar kust aan het water", "Bruid maakt zich klaar bij de spiegel", "Lachend bruidspaar", "Bruidsmeisjes in roze jurken", "Bruidspaar in een straat, zwart-wit"],
    "studios": ["Zwart-witportret van een man met pet", "Zwart-witportret van een man met zonnebril", "Zwart-witportret van een jongen", "Zwart-witportret van een jonge man", "Studioportret van een man met de handen bij de kin", "Studioportret van een meisje", "Zwart-witportret van een meisje", "Zwart-witportret van een vrouw", "Portret van een man met capuchon in gekleurd licht", "Silhouet van een vrouw in de studio", "Studioportret van een vrouw met blond haar", "Staand portret van een man in pak", "Man op een kruk in de studio", "Portret van een man in jas"],
    "events": ["Publiek op een festival", "Zangeres op het podium", "Dj achter de draaitafels", "Zangeres in roze licht", "Artiest zingt op het podium", "Festivalpodium met publiek", "Artiest op een groot podium", "Sporters juichen samen", "Menigte in de straat", "Sportster in concentratie", "Artiest tijdens een optreden", "Sporter op een evenement", "Sportteam op het veld", "Voetbalwedstrijd met rookfakkels", "Voetballer in actie"],
    "themas": ["Groep mannen in kostuum voor een gebouw", "Groep in themakostuums", "Themashoot in jaren-twintigstijl", "Model in zwart kant", "Model in themakleding", "Groep aan tafel tijdens een themashoot", "Model met blond haar in themastijl", "Model in zwart kant met hoed", "Diner in themasfeer", "Portret in clown-schmink", "Man in rood kostuum", "Casinotafel tijdens een themashoot", "Mannen in kostuum", "Vrouwen aan een feestelijke tafel", "Kleurrijke themashoot met vrouwen", "Groep bij een themadiner"],
    "boudoirs": ["Boudoirportret in zwart-wit", "Boudoirportret in het donker", "Boudoirportret van achteren", "Boudoirportret in zacht licht", "Boudoirportret op de bank", "Boudoirportret in zwart"],
    "sports": ["Handen van een bokser in zwart-wit", "Voetbalwedstrijd met rookfakkels", "Team viert een overwinning", "Sporters op een evenement", "Sporter bij een crossfitwedstrijd", "Sportsters juichen samen", "Sportster in concentratie", "Jeugdvoetbal in actie"],
    "uitvaartfotografie": ["Witte calla als symbool van afscheid", "Rouwboeket met witte bloemen"],
    "samenwerkingen-2": ["Handen tonen een product", "Interieur van een restaurant", "Behandeling in een praktijk", "Chef aan het werk in de keuken", "Cocktail aan de bar", "Schoonheidsbehandeling", "Zakelijk portret van een vrouw", "Zakelijk gesprek aan tafel", "Vakman aan het werk in de werkplaats", "Lasser aan het werk", "Monteur aan het werk", "Bouwvakker op de bouwplaats", "Nieuwbouwwoning", "Timmerman aan het werk", "Bouwers aan het werk"],
    "over-mij": ["Sabine Henzing, fotograaf van Jammel'S Fotografie"],
    "contact": ["Zwart-witportret van een jongen", "Zwart-witportret van een vrouw"],
    "portfolio": ["Portret met lichtcirkel", "Portret van een vrouw met blond haar", "Kanten detail van een trouwjurk", "Artiest op een groot podium", "Portret in de studio", "Boudoirportret in zacht licht", "Staand portret in de studio", "Groep mannen in kostuum"],
}

PARTNERS = [  # (index op samenwerkingen-2, naam, link)
    (15, "Tahirah", "https://promuatahirah.nl"),
    (16, "Kloos Momenten", "https://www.kloosmomenten.nl/"),
    (17, "Jesolo", "https://www.instagram.com/jesoloo/"),
    (18, "Kenji Sloos", "https://kenjisloos.nl/"),
    (19, "Sani CV Service", None),
    (20, "Dijksterhuis", "https://www.dijksterhuisbv.nl/"),
    (21, "Johlex Bouw", "https://www.johlexbouw.nl"),
    (22, "Ceramics by Jill", "https://www.ceramicsbyjill.nl/"),
    (23, "Leiden Inside", "https://www.diegoontdekt.nl/leiden-inside"),
    (24, "Valken '68", "https://www.valken68.nl"),
    (25, "Perry Sport", "https://www.facebook.com/perrysport/photos"),
    ("boutio.svg", "Boutio", "https://boutio.nl"),  # eigen bestand in assets/img, geen beeld van de oude site
]


def im(page, idx):
    key, w, h = IMAGES[page][idx]
    alts = ALTS.get(page, [])
    alt = alts[idx] if idx < len(alts) else ""
    return {"key": key, "w": w, "h": h, "alt": alt}


# ---------------------------------------------------------------- diensten
# Elke dienstpagina volgt de opbouw van Sabines eigen pagina: een grote omslagfoto,
# daarna haar afwisseling van tekst en foto's ("story"), in haar volgorde.
# Bloksoorten: media (tekst naast foto), row (rij foto's, gelijke maat), cols (kolommen
# met foto's in eigen verhouding), band (tekst gecentreerd op een vlak), wide (brede foto),
# trio (tekst met drie foto's), gallery (galerij met lightbox), logos (samenwerkingen).
def R(page, *idx):
    return [(page, i) for i in idx]


SERVICES = [
    {
        "slug": "bruiloftfotografie",
        "nav": "Bruiloft",
        "h1": "Bruiloftfotografie",
        "title": "Bruiloftfotograaf in Wassenaar en omgeving | Jammel'S Fotografie",
        "desc": "Bruiloftfotografie door Sabine Henzing: ongedwongen, op de achtergrond en met oog voor elk detail. Pakketten vanaf € 1.299,99, ook met luxe trouwalbum.",
        "tile": ("weddings", 1),
        "tile_text": "Jullie dag zoals hij echt was",
        "cover": ("weddings", 0),
        "lead": "Op jullie trouwdag leg ik de momenten vast zoals ze echt zijn: de emoties, de sfeer en alle kleine details die samen het verhaal van de dag vormen.",
        "story": [
            ("media", {"img": ("weddings", 1), "side": "right", "big": True,
                       "h": "Ik werk ongedwongen en zoveel mogelijk op de achtergrond, zodat jullie volop kunnen genieten"}),
            ("row", R("weddings", 2, 3, 4, 5, 6, 7)),
            ("band", {"h": "Tegelijk ben ik meer dan alleen de fotograaf", "p": [
                "Ik let op de kleine dingen die het verschil maken: een stropdas die net even rechtgezet moet worden, een plukje haar dat uit model raakt of een jurk die nog mooi moet vallen. Kleine extra's die zorgen voor rust en voor foto's die kloppen tot in detail.",
                "Met oog voor momenten én mensen vertel ik het verhaal van jullie bruiloft in beelden: puur, persoonlijk en precies zoals jullie het hebben beleefd. Zo blijven niet alleen de herinneringen, maar ook het gevoel van de dag bewaard.",
            ]}),
            ("cols", R("weddings", 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18)),
        ],
        "prices": "bruiloft",
        "album": True,
    },
    {
        "slug": "studiofotografie",
        "nav": "Studio en portret",
        "h1": "Studio- en portretfotografie",
        "tile_title": "Portretfotografie",
        "title": "Portret- en studiofotografie in Wassenaar | Jammel'S Fotografie",
        "desc": "Portretfotografie in de eigen fotostudio van Jammel'S in Wassenaar of op locatie. Persoonlijk, warm en helemaal jij. Portretshoot vanaf € 129,99.",
        "tile": ("studios", 10),
        "tile_text": "Portretten in mijn studio in Wassenaar",
        "cover": ("studios", 0),
        "lead": "Portretten in mijn eigen fotostudio in Wassenaar, of op een locatie die bij jou past.",
        "story": [
            ("media", {"img": ("studios", 1), "side": "right",
                       "h": "Voor mij gaat portretfotografie verder dan alleen een mooie foto", "p": [
                "Het gaat om wie jij bent, wat je wilt uitstralen en hoe je je van nature laat zien. Daarom zorg ik voor een ontspannen en persoonlijke setting, zodat je jezelf kunt zijn voor de camera.",
                "Tijdens de shoot let ik niet alleen op licht en compositie, maar ook op de kleine details die het verschil maken: een houding die kracht geeft, een blik die klopt, een glimlach die écht voelt.",
                "Het zijn juist die momenten die een portret persoonlijk en tijdloos maken. Of het nu gaat om een zakelijk profiel, personal branding of een puur persoonlijk portret.",
                "Mijn doel is altijd hetzelfde: beelden die jouw karakter en uitstraling laten zien, warm, authentiek en helemaal jij.",
            ]}),
            ("gallery", R("studios", *range(2, 14))),
        ],
        "prices": "studio",
    },
    {
        "slug": "eventfotografie",
        "nav": "Events",
        "h1": "Eventfotografie",
        "title": "Eventfotografie voor feesten en evenementen | Jammel'S Fotografie",
        "desc": "Eventfotografie door Sabine Henzing. Van bruisende evenementen tot intieme bijeenkomsten: spontaan en ongedwongen vastgelegd. Vraag een offerte aan.",
        "tile": ("events", 1),
        "tile_text": "Van festival tot intieme bijeenkomst",
        "cover": ("events", 0),
        "lead": "Van bruisende evenementen tot intieme bijeenkomsten, groot of klein.",
        "story": [
            ("media", {"img": ("events", 1), "side": "left",
                       "h": "Elk evenement heeft zijn eigen verhaal. En dat verhaal verdient het om vastgelegd te worden", "p": [
                "Elk evenement heeft zijn eigen sfeer, energie en bijzondere momenten. Met oog voor detail en emotie leg ik alles spontaan en ongedwongen vast.",
            ]}),
            ("gallery", R("events", *range(2, 15))),
        ],
        "prices": None,
    },
    {
        "slug": "themafotografie",
        "nav": "Thema",
        "h1": "Themafotografie",
        "title": "Themafotografie en creatieve fotoshoots | Jammel'S Fotografie",
        "desc": "Een creatieve themashoot met een eigen concept, van kostuum tot locatie. Een tikkeltje gek, lekker anders en vooral uniek. Vanaf € 259,70.",
        "tile": ("themas", 4),
        "tile_text": "Een tikkeltje gek en vooral uniek",
        "cover": ("themas", 0),
        "lead": "Een creatieve fotoshoot met een eigen concept, van kostuum tot locatie.",
        "story": [
            ("media", {"img": ("themas", 1), "side": "left",
                       "h": "Themafotografie draait voor mij om creativiteit, sfeer en verhalen die tot leven komen in beeld", "p": [
                "Samen bedenken we een concept dat past bij jullie idee, stijl of speciale gelegenheid, en ik help jullie het tot in detail vorm te geven.",
                "Tijdens de shoot zorg ik voor een ontspannen sfeer en let ik op alles wat het verhaal versterkt: licht, compositie, houding en kleine details die het thema laten spreken. Zo ontstaan beelden die persoonlijk, uniek en tijdloos zijn, foto's die het verhaal vertellen zoals jullie het willen laten zien.",
                "Of het nu gaat om een creatieve shoot, een speciale gebeurtenis of gewoon voor de fun: themafotografie is een kans om te experimenteren, te spelen en iets unieks vast te leggen dat helemaal bij jullie past.",
            ]}),
            ("cols", R("themas", 2, 3, 4, 5, 6, 7)),
            ("wide", ("themas", 8)),
            ("trio", {"h": "Ontdek de mogelijkheden",
                      "quote": "Een tikkeltje gek, lekker anders en vooral uniek! Ik weet de juiste adresjes om jouw fotoshoot compleet te maken.",
                      "imgs": R("themas", 9, 10, 11)}),
            ("row", R("themas", 12, 13, 14)),
        ],
        "prices": "thema",
    },
    {
        "slug": "boudoirfotografie",
        "nav": "Boudoir",
        "h1": "Boudoirfotografie",
        "title": "Boudoirfotografie in Wassenaar | Jammel'S Fotografie",
        "desc": "Boudoirfotografie in een ontspannen en veilige omgeving. Stijlvolle, persoonlijke en tijdloze beelden, stap voor stap begeleid. Vanaf € 259,70.",
        "tile": ("boudoirs", 4),
        "tile_text": "Stijlvol, persoonlijk en tijdloos",
        "cover": ("boudoirs", 0),
        "lead": "Stijlvolle, persoonlijke en tijdloze beelden, in een ontspannen en veilige omgeving.",
        "story": [
            ("media", {"img": ("boudoirs", 1), "side": "right",
                       "h": "Zelfvertrouwen, intimiteit en puur plezier in het moment", "p": [
                "Het gaat niet alleen om de beelden, maar om het gevoel dat je ervaart tijdens de shoot.",
                "In een ontspannen en veilige omgeving begeleid ik je stap voor stap, met oog voor licht, houding en details, zodat je je op je gemak voelt en jezelf kunt zijn.",
                "Zo ontstaan beelden die persoonlijk, stijlvol en tijdloos zijn: een herinnering aan jouw kracht en schoonheid, precies zoals jij bent.",
            ]}),
            ("row", R("boudoirs", 2, 3, 4, 5)),
        ],
        "prices": "boudoir",
    },
    {
        "slug": "sportfotografie",
        "nav": "Sport",
        "h1": "Sportfotografie",
        "title": "Sportfotografie voor clubs en evenementen | Jammel'S Fotografie",
        "desc": "Sportfotografie vol kracht, beweging en passie. Dynamische beelden van wedstrijden, teams en sportevenementen. Vraag een offerte aan.",
        "tile": ("sports", 0),
        "tile_text": "Kracht, beweging en passie",
        "cover": ("sports", 0),
        "lead": "Voor clubs, teams en sportevenementen.",
        "story": [
            ("media", {"img": ("sports", 1), "side": "right",
                       "h": "Sportfotografie gaat voor mij over kracht, beweging en passie", "p": [
                "Ik leg die momenten vast waarop alles samenkomt: een sprong, een blik vol focus of een overwinning.",
                "Dynamisch, energiek en vol karakter, zodat elk beeld de sport en het gevoel echt laat zien.",
            ]}),
            ("cols", R("sports", 2, 3, 4, 5, 6, 7)),
        ],
        "prices": None,
    },
    {
        "slug": "uitvaartfotografie",
        "nav": "Uitvaart",
        "h1": "Uitvaartfotografie",
        "title": "Uitvaartfotografie met rust en respect | Jammel'S Fotografie",
        "desc": "Uitvaartfotografie met rust, respect en oog voor detail. Sabine Henzing legt een afscheid liefdevol, integer en onopvallend vast. Neem vrijblijvend contact op.",
        "tile": ("uitvaartfotografie", 0),
        "tile_text": "Een liefdevol afscheid, vastgelegd",
        "cover": ("uitvaartfotografie", 0),
        "lead": "Een liefdevol afscheid, vastgelegd met gevoel.",
        "story": [
            ("band", {"h": "Een afscheid is een bijzonder en emotioneel moment", "p": [
                "Een dag waarop verdriet en liefde samenkomen, waarop herinneringen worden gedeeld en waarop soms de kleinste gebaren het meest betekenen.",
                "Als uitvaartfotograaf leg ik deze waardevolle momenten op een liefdevolle, integere en onopvallende manier vast. Een troostende hand, een warme omhelzing, een laatste groet of dat ene kleine detail dat zoveel vertelt.",
            ]}),
            ("media", {"img": ("uitvaartfotografie", 1), "side": "left",
                       "h": "Waar woorden soms tekortschieten, kunnen beelden een verhaal blijven vertellen", "p": [
                "Met rust, respect en oog voor detail maak ik een blijvende herinnering aan een dag die vaak in een roes voorbijgaat.",
                "Bij Jammel'S Fotografie draait het niet alleen om het vastleggen van een afscheid, maar vooral om het bewaren van de liefde en herinneringen die blijven.",
            ]}),
        ],
        "cta_h": "Heeft u vragen of bijzondere wensen?",
        "cta_p": "Ieder afscheid is uniek en verdient persoonlijke aandacht. Neem gerust vrijblijvend contact met mij op. Ik luister graag naar uw wensen en denk met liefde, rust en respect met u mee.",
        "cta_btn": "Neem vrijblijvend contact op",
        "prices": None,
        "no_quote_line": True,
    },
    {
        "slug": "bedrijfsfotografie",
        "nav": "Bedrijf",
        "h1": "Bedrijfsfotografie",
        "title": "Bedrijfsfotografie en personal branding | Jammel'S Fotografie",
        "desc": "Bedrijfsfotografie en personal branding: portretten, werksituaties en content voor website en social media. Eerlijk, helder en met oog voor detail.",
        "tile": ("samenwerkingen-2", 6),
        "tile_text": "Portretten, werksituaties en content",
        "cover": ("samenwerkingen-2", 0),
        "lead": "Portretten, werksituaties en content voor je website en social media.",
        "story": [
            ("media", {"img": ("samenwerkingen-2", 1), "side": "right",
                       "h": "Ik help bedrijven om zich sterk en professioneel te presenteren met beelden die passen bij wie ze zijn", "p": [
                "Alle foto's worden professioneel nabewerkt en zijn direct te gebruiken voor je website, social media en marketing.",
            ]}),
            ("row", R("samenwerkingen-2", 2, 3, 4, 5, 6, 7)),
            ("media", {"img": ("samenwerkingen-2", 8), "side": "left",
                       "h": "Van portretten tot werksituaties", "p": [
                "Eerlijk, helder en met oog voor detail.",
            ], "list": ["Bedrijfsreportages", "Personal branding", "Portretten van medewerkers", "Content voor websites en social media", "Evenementen en zakelijke bijeenkomsten"]}),
            ("row", R("samenwerkingen-2", 9, 10, 11, 12, 13, 14)),
            ("logos", {"h": "Samenwerkingen"}),
        ],
        "prices": "bedrijf",
    },
]

# ---------------------------------------------------------------- prijzen
EXTRA = "Extra professioneel bewerkte foto: € 15,95"
PRICES = {
    "studio": {
        "title": "Studio- en portretfotografie",
        "link": "studiofotografie",
        "items": [
            {"name": "Portretfotografie", "price": "€ 129,99", "lines": ["30 minuten fotografie", "1 professioneel bewerkte foto", "Op locatie mogelijk", EXTRA]},
            {"name": "Basis studiofotoshoot", "price": "€ 259,70", "lines": ["60 minuten fotografie", "5 professioneel bewerkte foto's", "Online galerij", EXTRA]},
            {"name": "Complete studiofotoshoot", "price": "€ 339,70", "lines": ["90 minuten fotografie", "10 professioneel bewerkte foto's", "Online galerij", "Op locatie mogelijk", EXTRA]},
            {"name": "Gezinsfotografie", "price": "€ 259,70", "lines": ["60 minuten fotografie op locatie", "5 professioneel bewerkte foto's", "Online galerij", EXTRA]},
        ],
    },
    "bruiloft": {
        "title": "Bruiloftfotografie",
        "link": "bruiloftfotografie",
        "items": [
            {"name": "Ceremoniepakket 1", "price": "€ 1.299,99", "lines": ["6 uur fotografie", "Kennismakingsgesprek, via video of telefonisch", "200 tot 250 bewerkte foto's", "5 foto's binnen 1 dag", "Alle bestanden in hoge resolutie op USB-stick", "Digitale diavoorstelling"]},
            {"name": "Ceremoniepakket 2", "price": "€ 2.199,99", "lines": ["11 uur fotografie", "Kennismakingsgesprek, via video of telefonisch", "Minimaal 450 bewerkte foto's", "5 foto's binnen 1 dag", "Alle bestanden in hoge resolutie op USB-stick", "Digitale diavoorstelling"]},
            {"name": "Compleet pakket", "price": "€ 2.999,99", "lines": ["Fotografie gedurende de hele trouwdag", "Luxe trouwalbum inbegrepen, ter waarde van € 999", "Preview binnen 48 uur", "Persoonlijke online galerij", "Reiskosten binnen 20 km inbegrepen"]},
        ],
    },
    "bedrijf": {
        "title": "Bedrijfsfotografie",
        "link": "bedrijfsfotografie",
        "items": [
            {"name": "Personal branding", "price": "€ 99,75", "note": "exclusief btw", "lines": ["Professionele foto's voor website, social media en marketing", "Alle foto's professioneel nabewerkt", "Minimale afname: 2 uur"]},
            {"name": "Zakelijke bedrijfsfotografie", "price": "€ 99,75", "note": "exclusief btw", "lines": ["Bedrijfsreportages", "Portretten van medewerkers", "Content voor websites en social media", "Evenementen en zakelijke bijeenkomsten"]},
        ],
    },
    "boudoir": {
        "title": "Boudoirfotografie",
        "link": "boudoirfotografie",
        "items": [
            {"name": "Boudoirshoot", "from": True, "price": "€ 259,70", "lines": ["In een ontspannen en vertrouwde sfeer", "5 professioneel nabewerkte foto's, digitaal aangeleverd", "Persoonlijke online galerij"]},
        ],
    },
    "thema": {
        "title": "Themafotografie",
        "link": "themafotografie",
        "items": [
            {"name": "Themashoot", "from": True, "price": "€ 259,70", "lines": ["In een ontspannen en vertrouwde sfeer", "5 professioneel nabewerkte foto's, digitaal aangeleverd", "Persoonlijke online galerij", "Reserveren van 4 personen"]},
        ],
    },
}
PRICE_ORDER = ["studio", "bruiloft", "bedrijf", "boudoir", "thema"]

# ---------------------------------------------------------------- iconen
ICON = {
    "chev": '<svg class="chev" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 7h18M3 12h18M3 17h18" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>',
    "chat": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 11.5a8 8 0 0 1-11.6 7.2L4 20l1.3-4.2A8 8 0 1 1 20 11.5z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M3.5 6l8.5 7 8.5-7" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>',
    "instagram": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="1.6"/><circle cx="17.3" cy="6.7" r="1.1" fill="currentColor"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 21v-7.5h2.6l.4-3h-3V8.6c0-.9.3-1.5 1.6-1.5h1.6V4.4c-.3 0-1.2-.1-2.3-.1-2.3 0-3.9 1.4-3.9 4v2.2H8v3h2.5V21h3z" fill="currentColor"/></svg>',
    "tiktok": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.2 3c.3 2.2 1.6 3.7 3.8 3.9v3a7 7 0 0 1-3.8-1.2v6.2a5.6 5.6 0 1 1-5.6-5.6c.3 0 .6 0 .9.1v3.1a2.6 2.6 0 1 0 1.7 2.4V3h3z" fill="currentColor"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linejoin="round"/><circle cx="12" cy="10" r="2.3" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>',
    "close": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>',
    "prev": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 5l-7 7 7 7" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>',
    "next": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 5l7 7-7 7" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>',
}

LOGO_SVG = open(os.path.join(ROOT, "assets", "logo.svg")).read()
_vb = re.search(r'viewBox="([^"]+)"', LOGO_SVG).group(1)
_inner = re.search(r"<svg[^>]*>([\s\S]*)</svg>", LOGO_SVG).group(1).strip()
LOGO_HEADER = f'<svg viewBox="{_vb}" role="img" aria-label="Jammel\'S, Sabine Henzing Fotografie"><g id="logo-mark">{_inner.replace("<g ", "<g ", 1)}</g></svg>'
LOGO_USE = f'<svg viewBox="{_vb}" role="img" aria-label="Jammel\'S, Sabine Henzing Fotografie"><use href="#logo-mark"/></svg>'


# ---------------------------------------------------------------- helpers
def e(s):
    return escape(s, quote=True)


def img_tag(p, image, sizes="100vw", cls="", eager=False, alt=None):
    key = image["key"]
    a = e(image["alt"] if alt is None else alt)
    w, h = image["w"], image["h"]
    if os.path.exists(os.path.join(ROOT, "assets", "img", f"{key}-800.webp")):
        src = f"{p}assets/img/{key}-1600.webp"
        big = f", {p}assets/img/{key}-2000.webp 2000w" if os.path.exists(os.path.join(ROOT, "assets", "img", f"{key}-2000.webp")) else ""
        small = f"{p}assets/img/{key}-400.webp 400w, " if os.path.exists(os.path.join(ROOT, "assets", "img", f"{key}-400.webp")) else ""
        srcset = f' srcset="{small}{p}assets/img/{key}-800.webp 800w, {p}assets/img/{key}-1600.webp 1600w{big}" sizes="{sizes}"'
    else:
        src = f"{p}assets/img/{key}.webp"
        srcset = ""
    load = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img src="{src}"{srcset} width="{w}" height="{h}" alt="{a}"{c}{load}>'


def full_src(p, image):
    key = image["key"]
    if os.path.exists(os.path.join(ROOT, "assets", "img", f"{key}-1600.webp")):
        return f"{p}assets/img/{key}-1600.webp"
    return f"{p}assets/img/{key}.webp"


def header(p, current):
    aria = ' aria-current="page"'
    items = "\n".join(
        f"""<li><a class="mega-item" href="{p}{sv["slug"]}/"{aria if current == sv["slug"] else ""}>
  <span class="mega-thumb">{img_tag(p, im(*sv["tile"]), sizes="96px", alt="")}</span>
  <span class="mega-text"><span class="mega-title">{e(sv["h1"])}</span><span class="mega-sub">{e(sv["tile_text"])}</span></span>
</a></li>"""
        for sv in SERVICES
    )
    in_service = any(current == sv["slug"] for sv in SERVICES)
    cur = lambda k: aria if current == k else ""
    return f"""<a class="skip" href="#main">Naar de inhoud</a>
<header class="site-header">
  <div class="wrap">
    <a class="logo" href="{p}" aria-label="Jammel'S Fotografie, naar de homepage">{LOGO_HEADER}</a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="nav" aria-label="Menu openen"><span class="i-open">{ICON["menu"]}</span><span class="i-close">{ICON["close"]}</span></button>
    <nav class="nav" id="nav" aria-label="Hoofdmenu">
      <ul class="nav-list" role="list">
        <li class="has-mega">
          <button class="nav-link" type="button" data-submenu aria-expanded="false" aria-controls="mega-fotografie"{aria if in_service else ""}>Fotografie {ICON["chev"]}</button>
          <div class="mega" id="mega-fotografie">
            <div class="wrap mega-inner">
              <ul class="mega-grid" role="list">
{items}
              </ul>
              <div class="mega-side">
                <p class="eyebrow">Twijfel je wat past?</p>
                <p>Vertel me wat je in gedachten hebt, dan denk ik graag met je mee.</p>
                <a class="link link-arrow" href="{p}prijzen/">Bekijk alle prijzen</a>
                <a class="link link-arrow" href="{p}contact/">Neem contact op</a>
              </div>
            </div>
          </div>
        </li>
        <li><a class="nav-link" href="{p}over-mij/"{cur("over-mij")}>Over mij</a></li>
        <li><a class="nav-link" href="{p}prijzen/"{cur("prijzen")}>Prijzen</a></li>
        <li><a class="nav-link" href="{p}contact/"{cur("contact")}>Contact</a></li>
      </ul>
      <a class="btn" href="{p}contact/">Plan een kennismaking</a>
    </nav>
  </div>
</header>"""


def footer(p):
    links = "\n".join(f'<li><a href="{p}{s["slug"]}/">{e(s["h1"])}</a></li>' for s in SERVICES)
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="flow" style="--flow: 1.25rem">
        <a class="logo" href="{p}" aria-label="Jammel'S Fotografie, naar de homepage">{LOGO_USE}</a>
        <p>Fotografie met oog voor detail, emotie en bijzondere verhalen. Fotostudio in {SITE["city"]}, op afspraak.</p>
      </div>
      <div>
        <h2>Fotografie</h2>
        <ul role="list">
{links}
        </ul>
      </div>
      <div>
        <h2>Contact</h2>
        <ul role="list">
          <li><a href="{SITE["phone_link"]}">{SITE["phone"]}</a></li>
          <li><a href="mailto:{SITE["email"]}">{SITE["email"]}</a></li>
          <li>Fotostudio in {SITE["city"]}</li>
          <li><a href="{p}prijzen/">Prijzen</a></li>
          <li><a href="{p}over-mij/">Over mij</a></li>
          <li><a href="{p}contact/">Contactpagina</a></li>
        </ul>
      </div>
      <div>
        <h2>Volg mij</h2>
        <div class="socials">
          <a href="{SITE["instagram"]}" aria-label="Instagram" rel="noopener">{ICON["instagram"]}</a>
          <a href="{SITE["facebook"]}" aria-label="Facebook" rel="noopener">{ICON["facebook"]}</a>
          <a href="{SITE["tiktok"]}" aria-label="TikTok" rel="noopener">{ICON["tiktok"]}</a>
        </div>
      </div>
    </div>
    <div class="footer-bottom">
      <p>© 2026 {e(SITE["name"])}, {e(SITE["owner"])}</p>
      <p>Prijzen inclusief btw, tenzij anders vermeld</p>
    </div>
  </div>
</footer>"""


def contact_section(p, h="Laten we kennismaken", text=None, btn_primary="Stuur een WhatsApp", images=(("contact", 0), ("contact", 1))):
    text = text or [
        "Heb je vragen, bijzondere wensen of wil je meer weten over de mogelijkheden? Neem gerust vrijblijvend contact met mij op. Of het nu gaat om een mooie herinnering, een bijzondere fotoshoot of een creatieve samenwerking, ik denk graag met je mee.",
        f"Naast fotografie op locatie heb ik een eigen fotostudio in {SITE['city']}, waar je op afspraak van harte welkom bent.",
    ]
    paras = "\n".join(f'<p class="{"text-l" if i == 0 else ""}">{e(t)}</p>' for i, t in enumerate(text))
    media = "\n".join(f"<figure>{img_tag(p, im(*x), sizes='(max-width: 760px) 50vw, 22vw')}</figure>" for x in images)
    return f"""<section class="section cta" id="contact" aria-labelledby="contact-title">
  <div class="wrap cta-grid">
    <div class="cta-body" data-reveal>
      <h2 class="h2" id="contact-title">{e(h)}</h2>
      {paras}
      <div class="btn-row">
        <a class="btn btn--light" href="{SITE["whatsapp"]}" rel="noopener">{ICON["chat"]} {e(btn_primary)}</a>
        <a class="btn btn--ghost-light" href="{SITE["phone_link"]}">{ICON["phone"]} Bel {SITE["phone"]}</a>
      </div>
      <div class="contact-lines">
        <a href="mailto:{SITE["email"]}">{SITE["email"]}</a>
        <span>Liefs, Sabine</span>
      </div>
    </div>
    <div class="cta-media">
      {media}
    </div>
  </div>
</section>"""


def price_card(item):
    frm = '<span class="price-from">Vanaf</span>' if item.get("from") else ""
    note = f'<small>{e(item["note"])}</small>' if item.get("note") else ""
    lines = "\n".join(f"<li>{e(l)}</li>" for l in item["lines"])
    return f"""<article class="price-card">
  <h3 class="h3">{e(item["name"])}</h3>
  {frm}<p class="price">{item["price"]}{note}</p>
  <ul class="checks" role="list">
{lines}
  </ul>
</article>"""


def album_feature(p):
    return f"""<div class="feature" data-reveal>
  <div class="feature-media">{img_tag(p, im("weddings", 16), sizes="(max-width: 760px) 100vw, 50vw")}</div>
  <div class="feature-body">
    <p class="eyebrow">Trouwalbum</p>
    <h2 class="h2">Een herinnering om vast te houden</h2>
    <p>Jullie mooiste dag verdient meer dan alleen digitale herinneringen. Naast de trouwreportage kunnen jullie favoriete momenten vereeuwigd worden in een luxe trouwalbum: een tastbare herinnering vol liefde en emotie, om keer op keer samen doorheen te bladeren.</p>
    <a class="btn btn--light" href="{SITE["whatsapp"]}" rel="noopener">Vraag naar de mogelijkheden</a>
  </div>
</div>"""


def schema_business(p):
    data = {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "@id": BASE_URL + "/#bedrijf",
        "name": SITE["name"],
        "alternateName": "Sabine Henzing Fotografie",
        "description": "Fotograaf voor bruiloften, portretten, evenementen, bedrijven en meer, met een eigen fotostudio in Wassenaar.",
        "url": BASE_URL + "/",
        "telephone": "+31630211130",
        "email": SITE["email"],
        "image": BASE_URL + "/assets/img/" + IMAGES["home"][0][0] + "-1600.webp",
        "logo": BASE_URL + "/assets/logo.svg",
        "founder": {"@type": "Person", "name": SITE["owner"]},
        "address": {"@type": "PostalAddress", "addressLocality": SITE["city"], "addressCountry": "NL"},
        "areaServed": SITE["city"],
        "priceRange": "€€",
        "sameAs": [SITE["instagram"], SITE["facebook"], SITE["tiktok"]],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def schema_crumbs(items):
    data = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE_URL + u}
            for i, (n, u) in enumerate(items)
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"


def page(p, path, title, desc, body, current="", extra_head="", og_image=None, body_class="", after_body=""):
    robots = '<meta name="robots" content="noindex, nofollow">' if PROPOSAL else f'<link rel="canonical" href="{BASE_URL}{path}">'
    og = og_image or IMAGES["home"][0][0]
    return f"""<!doctype html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{robots}
<meta property="og:type" content="website">
<meta property="og:locale" content="nl_NL">
<meta property="og:site_name" content="{e(SITE["name"])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{BASE_URL}{path}">
<meta property="og:image" content="{BASE_URL}/assets/img/{og}-1600.webp">
<meta name="theme-color" content="#637873">
<link rel="icon" href="{p}assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{p}assets/fonts/cormorant-garamond-500-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}assets/fonts/jost-300-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/site.css?v={VERSION}">
{extra_head}
</head>
<body{f' class="{body_class}"' if body_class else ""}>
{header(p, current)}
<main id="main">
{body}
</main>
{footer(p)}
{after_body}
<script src="{p}assets/vendor/gsap.min.js" defer></script>
<script src="{p}assets/vendor/ScrollTrigger.min.js" defer></script>
<script src="{p}assets/site.js?v={VERSION}" defer></script>
</body>
</html>
"""


# ---------------------------------------------------------------- homepage
HERO_TITLE = "Fotografie met oog voor detail, emotie en bijzondere verhalen"
HERO_LEAD = f"Van liefdevolle bruiloften en bruisende evenementen tot persoonlijke portretten in mijn fotostudio in {SITE['city']}."

def hero_html(p):
    """Homepage-hero (was variant C): foto op volledig scherm, menu erover, groot wit logo."""
    return f"""<section class="hero-c" aria-labelledby="hero-title">
  <figure class="hero-c-photo">{img_tag(p, im("home", 0), sizes="100vw", eager=True)}</figure>
  <div class="wrap hero-c-body">
    <div class="hero-c-logo" aria-hidden="true">{LOGO_USE}</div>
    <h1 class="h3 hero-c-title" id="hero-title">{HERO_TITLE}</h1>
    <div class="btn-row">
      <a class="btn btn--light" href="{p}contact/">Plan een kennismaking</a>
    </div>
  </div>
</section>
"""


def build_home():
    p = ""
    tiles = "\n".join(
        f"""<a class="tile" href="{p}{s["slug"]}/" data-reveal>
  <figure>{img_tag(p, im(*s["tile"]), sizes="(max-width: 600px) 68vw, (max-width: 960px) 46vw, 23vw")}</figure>
  <h3 class="tile-title">{e(s.get("tile_title", s["h1"]))}</h3>
  <p class="tile-text">{e(s["tile_text"])}</p>
</a>"""
        for s in SERVICES
    )
    mosaic_imgs = [("weddings", 12), ("events", 6), ("weddings", 5), ("home", 4), ("weddings", 8), ("home", 9), ("portfolio", 6)]
    mosaic = "\n".join(
        f'<figure class="m{i + 1}">{img_tag(p, im(*x), sizes="(max-width: 760px) 50vw, 40vw")}</figure>'
        for i, x in enumerate(mosaic_imgs)
    )
    logos = partner_logos(p)
    teaser = [
        ("Portret", "€ 129,99", "studiofotografie"),
        ("Studiofotoshoot", "€ 259,70", "studiofotografie"),
        ("Bruiloft", "€ 1.299,99", "bruiloftfotografie"),
        ("Bedrijf en branding", "€ 99,75<small>exclusief btw</small>", "bedrijfsfotografie"),
    ]
    teaser_html = "\n".join(
        f'<a href="{p}prijzen/#{slug}"><span class="price-from">Vanaf</span><span class="price">{price}</span><span class="h3">{e(n)}</span></a>'
        for n, price, slug in teaser
    )
    body = hero_html(p) + f"""
<section class="section section--tight" aria-labelledby="welkom-title">
  <div class="wrap intro">
    <h2 class="h2" id="welkom-title" data-reveal>Welkom bij Jammel'S</h2>
    <div class="flow" data-reveal>
      <p class="text-l">Met passie voor fotografie, oog voor detail en gevoel voor sfeer leg ik bijzondere momenten vast. Puur, spontaan en vol emotie.</p>
      <p>Iedere fotosessie krijgt de aandacht en zorg die zij verdient. Met een rustige, persoonlijke aanpak zorg ik ervoor dat iedereen zich op zijn gemak voelt voor de camera. Juist dan ontstaan de meest spontane en waardevolle beelden. Kijk gerust rond en ontdek mijn wereld door de lens.</p>
      <p class="signature">Liefs, Sabine</p>
    </div>
  </div>
</section>

<section class="section section--tight" id="fotografie" aria-labelledby="diensten-title">
  <div class="wrap">
    <div class="section-head">
      <h2 class="h2" id="diensten-title">Wat ik fotografeer</h2>
    </div>
    <div class="tiles">
{tiles}
    </div>
  </div>
</section>

<section class="section" aria-labelledby="mozaiek-title">
  <div class="wrap">
    <div class="section-head section-head--split">
      <div class="flow" style="--flow: .75rem">
        <h2 class="h2" id="mozaiek-title">Mensen zoals ze echt zijn</h2>
        <p class="text-l muted">Puur, spontaan en op hun mooist.</p>
      </div>
    </div>
    <div class="mosaic">
{mosaic}
    </div>
  </div>
</section>

<section class="section section--surface" id="over-mij" aria-labelledby="over-title">
  <div class="wrap about">
    <div class="about-media" data-reveal>
      <figure class="main">{img_tag(p, im("over-mij", 0), sizes="(max-width: 760px) 100vw, 42vw")}</figure>
    </div>
    <div class="about-body" data-reveal>
      <p class="eyebrow">Over mij</p>
      <h2 class="h2" id="over-title">Hi, ik ben Sabine Henzing</h2>
      <p class="text-l">Het gezicht achter Jammel'S Fotografie. Met passie voor fotografie, oog voor detail en gevoel voor sfeer leg ik momenten vast zoals ze écht zijn.</p>
      <p>Ik heb oog voor detail, liefde voor natuurlijk licht en een passie voor het vertellen van verhalen door middel van beeld. Mijn doel is niet alleen om foto's te maken, maar om herinneringen tastbaar te maken: beelden waar je met een glimlach op terugkijkt, vandaag én over vele jaren.</p>
      <p class="signature">Liefs, Sabine</p>
      <a class="link link-arrow" href="{p}over-mij/">Meer over mij</a>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="werkwijze-title">
  <div class="wrap">
    <div class="section-head">
      <h2 class="h2" id="werkwijze-title">Zo werken we samen</h2>
    </div>
    {steps_html()}
  </div>
</section>

<section class="section section--tight section--surface" aria-labelledby="prijzen-title">
  <div class="wrap">
    <div class="section-head section-head--split">
      <h2 class="h2" id="prijzen-title">Wat kost een fotoshoot?</h2>
      <a class="link link-arrow" href="{p}prijzen/">Bekijk alle prijzen</a>
    </div>
    <div class="price-teaser">
{teaser_html}
    </div>
  </div>
</section>

<section class="section section--tight" aria-labelledby="partners-title">
  <div class="wrap">
    <div class="section-head">
      <h2 class="h3" id="partners-title">Ondernemers die hun verhaal door mij lieten vastleggen</h2>
    </div>
    {logos}
  </div>
</section>

{contact_section(p)}"""
    html = page(p, "/", "Fotograaf in Wassenaar | Jammel'S Fotografie, Sabine Henzing",
                "Bruiloft-, portret-, event- en bedrijfsfotografie door Sabine Henzing, met een eigen fotostudio in Wassenaar. Puur, spontaan en vol emotie. Plan een kennismaking.",
                body, current="home", extra_head=schema_business(p),
                body_class="has-hero-overlay hide-header-logo")
    write("index.html", html)


def partner_logos(p):
    items = []
    for idx, name, link in PARTNERS:
        if isinstance(idx, str):
            tag = f'<img src="{p}assets/img/{idx}" width="610" height="159" alt="Logo {e(name)}" loading="lazy" decoding="async">'
        else:
            tag = img_tag(p, im("samenwerkingen-2", idx), sizes="160px", alt=f"Logo {name}")
        if link:
            items.append(f'<li><a href="{link}" rel="noopener" title="{e(name)}">{tag}</a></li>')
        else:
            items.append(f'<li><a aria-label="{e(name)}" role="presentation" tabindex="-1">{tag}</a></li>')
    return '<ul class="logos" role="list">\n' + "\n".join(items) + "\n</ul>"


# ---------------------------------------------------------------- dienstpagina
def zoom(p, image, sizes):
    return f'<button type="button" class="zoom" data-full="{full_src(p, image)}" aria-label="Vergroot foto: {e(image["alt"])}">{img_tag(p, image, sizes=sizes)}</button>'


def story_block(p, kind, data, n):
    """Eén blok uit het verhaal van een dienstpagina."""
    hid = f"blok-{n}"
    if kind == "media":
        image = im(*data["img"])
        portrait = image["h"] > image["w"]
        paras = "".join(f"<p>{e(t)}</p>" for t in data.get("p", []))
        lst = ""
        if data.get("list"):
            lst = '<ul class="list-plain" role="list">' + "".join(f"<li>{e(x)}</li>" for x in data["list"]) + "</ul>"
        cls = "story-media" + (" story-media--left" if data.get("side") == "left" else "") + (" is-portrait" if portrait else "")
        hcls = "h1" if data.get("big") else "h2"
        return f"""<section class="story-block" aria-labelledby="{hid}">
  <div class="wrap {cls}">
    <figure class="story-media-img" data-reveal>{img_tag(p, image, sizes="(max-width: 760px) 100vw, 46vw")}</figure>
    <div class="story-media-body" data-reveal>
      <h2 class="{hcls}" id="{hid}">{e(data["h"])}</h2>
      {paras}{lst}
    </div>
  </div>
</section>"""
    if kind == "row":
        imgs = [im(*x) for x in data]
        tall = all(i["h"] > i["w"] for i in imgs)
        cols = 3 if len(imgs) in (3, 6) else 4
        btns = "\n".join(zoom(p, i, f"(max-width: 760px) 50vw, {round(100 / cols)}vw") for i in imgs)
        return f"""<section class="story-block story-block--photos" aria-label="Foto's">
  <div class="wrap story-row story-row--{cols}{" is-portrait" if tall else ""}">
{btns}
  </div>
</section>"""
    if kind in ("cols", "gallery"):
        btns = "\n".join(zoom(p, im(*x), "(max-width: 760px) 50vw, 33vw") for x in data)
        return f"""<section class="story-block story-block--photos" aria-label="Foto's">
  <div class="wrap gallery">
{btns}
  </div>
</section>"""
    if kind == "band":
        paras = "".join(f"<p>{e(t)}</p>" for t in data["p"])
        return f"""<section class="story-block story-band" aria-labelledby="{hid}">
  <div class="wrap story-band-inner" data-reveal>
    <h2 class="h2" id="{hid}">{e(data["h"])}</h2>
    {paras}
  </div>
</section>"""
    if kind == "wide":
        return f"""<section class="story-block story-block--photos" aria-label="Foto">
  <div class="wrap story-wide">{zoom(p, im(*data), "(max-width: 1300px) 100vw, 1250px")}</div>
</section>"""
    if kind == "trio":
        figs = "\n".join(f"<figure>{img_tag(p, im(*x), sizes='(max-width: 760px) 40vw, 22vw')}</figure>" for x in data["imgs"])
        return f"""<section class="story-block" aria-labelledby="{hid}">
  <div class="wrap story-trio">
    <div class="story-trio-body" data-reveal>
      <h2 class="h2" id="{hid}">{e(data["h"])}</h2>
      <blockquote class="quote"><p>{e(data["quote"])}</p><footer>Sabine</footer></blockquote>
      <a class="link link-arrow" href="{p}contact/">Plan een kennismaking</a>
    </div>
    <div class="story-trio-imgs">
{figs}
    </div>
  </div>
</section>"""
    if kind == "logos":
        return f"""<section class="story-block" aria-labelledby="{hid}">
  <div class="wrap">
    <div class="section-head"><h2 class="h2" id="{hid}">{e(data["h"])}</h2></div>
    {partner_logos(p)}
  </div>
</section>"""
    raise ValueError(kind)


def build_service(s):
    p = "../"
    slug = s["slug"]
    crumbs = f"""<ol class="crumbs" role="list"><li><a href="{p}">Home</a></li><li><a href="{p}#fotografie">Fotografie</a></li><li aria-current="page">{e(s["h1"])}</li></ol>"""
    cta_label = s.get("cta_btn", "Plan een kennismaking")
    lead = f'<p class="text-l">{e(s["lead"])}</p>' if s.get("lead") else ""
    head = f"""<section class="cover" aria-labelledby="page-title">
  <figure class="cover-photo">{img_tag(p, im(*s["cover"]), sizes="100vw", eager=True)}</figure>
  <div class="wrap cover-body">
    {crumbs}
    <h1 class="h1" id="page-title">{e(s["h1"])}</h1>
    {lead}
    <a class="btn btn--light" href="{p}contact/">{e(cta_label)}</a>
  </div>
</section>"""

    story = '<div class="story">\n' + "\n".join(story_block(p, k, d, i + 1) for i, (k, d) in enumerate(s["story"])) + "\n</div>"

    prices = ""
    if s.get("prices"):
        pr = PRICES[s["prices"]]
        cards = "\n".join(price_card(x) for x in pr["items"])
        prices = f"""<section class="section section--surface" aria-labelledby="prijs-title">
  <div class="wrap">
    <div class="section-head section-head--split">
      <h2 class="h2" id="prijs-title">Prijzen {e(pr["title"].lower())}</h2>
      <a class="link link-arrow" href="{p}prijzen/">Alle prijzen</a>
    </div>
    <div class="price-grid n{len(pr["items"])}">
{cards}
    </div>
    <p class="price-note">Prijzen zijn inclusief btw, tenzij anders vermeld. Voor maatwerk en speciale wensen maak ik graag een vrijblijvende offerte.</p>
  </div>
</section>"""
    elif not s.get("no_quote_line"):
        prices = f"""<section class="section section--tight section--surface" aria-labelledby="prijs-title">
  <div class="wrap split">
    <h2 class="h3" id="prijs-title">Prijs op aanvraag</h2>
    <p>Ieder {e(s["h1"].lower().replace("fotografie", ""))}project is anders. Vertel me wat je in gedachten hebt, dan maak ik graag een vrijblijvende offerte op maat.</p>
  </div>
</section>"""

    album = f'<section class="section section--tight"><div class="wrap">{album_feature(p)}</div></section>' if s.get("album") else ""

    others = "\n".join(f'<a href="{p}{o["slug"]}/">{e(o["h1"])}</a>' for o in SERVICES if o["slug"] != slug)
    other = f"""<section class="section section--tight" aria-labelledby="meer-title">
  <div class="wrap">
    <h2 class="h3" id="meer-title" style="margin-bottom: var(--space-m)">Ook interessant</h2>
    <nav class="other" aria-label="Andere fotografie">{others}</nav>
  </div>
</section>"""

    cta = contact_section(
        p,
        h=s.get("cta_h", "Laten we kennismaken"),
        text=[s["cta_p"]] if s.get("cta_p") else None,
        btn_primary="Stuur een WhatsApp",
    )

    body = "\n".join(x for x in [head, story, prices, album, other, cta] if x)
    og = IMAGES[s["cover"][0]][s["cover"][1]][0]
    html = page(p, f"/{slug}/", s["title"], s["desc"], body, current=slug,
                extra_head=schema_crumbs([("Home", "/"), (s["h1"], f"/{slug}/")]), og_image=og,
                body_class="has-hero-overlay")
    write(f"{slug}/index.html", html)


# ---------------------------------------------------------------- prijzenpagina
def build_prices():
    p = "../"
    blocks = []
    for k in PRICE_ORDER:
        pr = PRICES[k]
        cards = "\n".join(price_card(x) for x in pr["items"])
        blocks.append(f"""<div class="price-block" id="{pr["link"]}">
  <div class="price-block-head">
    <h2 class="h2">{e(pr["title"])}</h2>
    <a class="link link-arrow" href="{p}{pr["link"]}/">Bekijk het werk</a>
  </div>
  <div class="price-grid n{len(pr["items"])}">
{cards}
  </div>
</div>""")
    body = f"""<section class="page-hero" aria-labelledby="page-title">
  <div class="wrap">
    <ol class="crumbs" role="list"><li><a href="{p}">Home</a></li><li aria-current="page">Prijzen</li></ol>
    <div class="page-hero-grid">
      <h1 class="h1" id="page-title">Prijzen</h1>
      <div class="lead">
        <p class="text-l">Alle prijzen zijn inclusief btw, tenzij anders vermeld. Voor maatwerk en speciale wensen maak ik graag een vrijblijvende offerte.</p>
        <a class="btn" href="{p}contact/">Vraag een offerte aan</a>
      </div>
    </div>
  </div>
</section>

<section class="section section--tight">
  <div class="wrap">
{chr(10).join(blocks)}
  </div>
</section>

<section class="section section--tight"><div class="wrap">{album_feature(p)}</div></section>

<section class="section section--tight section--surface" aria-labelledby="overig-title">
  <div class="wrap split">
    <h2 class="h3" id="overig-title">Events, sport en uitvaart</h2>
    <p>Voor eventfotografie, sportfotografie en uitvaartfotografie maak ik een offerte op maat. Neem gerust contact op, dan denk ik met je mee.</p>
  </div>
</section>

{contact_section(p, h="Vragen over een pakket?", text=["Twijfel je welk pakket bij je past, of heb je een bijzondere wens? Stuur me een berichtje, dan denk ik graag met je mee."])}"""
    html = page(p, "/prijzen/", "Prijzen fotoshoot en bruiloftfotografie | Jammel'S Fotografie",
                "Prijzen van Jammel'S Fotografie: portretshoot vanaf € 129,99, studiofotoshoot vanaf € 259,70 en bruiloftpakketten vanaf € 1.299,99. Inclusief btw.",
                body, current="prijzen", extra_head=schema_crumbs([("Home", "/"), ("Prijzen", "/prijzen/")]))
    write("prijzen/index.html", html)


def steps_html():
    return f"""<ol class="steps" role="list">
      <li class="step" data-reveal>
        <h3 class="h3">Kennismaken</h3>
        <p>We bespreken je wensen en ideeën, telefonisch of via video. Vrijblijvend, en voor maatwerk krijg je een offerte op maat.</p>
      </li>
      <li class="step" data-reveal>
        <h3 class="h3">De fotoshoot</h3>
        <p>Op locatie of in mijn studio in {SITE["city"]}. Ik zorg voor een ontspannen sfeer, zodat je helemaal jezelf kunt zijn.</p>
      </li>
      <li class="step" data-reveal>
        <h3 class="h3">Je foto's</h3>
        <p>Professioneel bewerkt in een persoonlijke online galerij. Voor bruiloften ook op USB-stick of in een luxe trouwalbum.</p>
      </li>
    </ol>"""


# ---------------------------------------------------------------- contactpagina
def build_contact():
    p = "../"
    chips = "\n".join(f'<a href="{p}{o["slug"]}/">{e(o["h1"])}</a>' for o in SERVICES)
    body = f"""<section class="page-hero" aria-labelledby="page-title">
  <div class="wrap">
    <ol class="crumbs" role="list"><li><a href="{p}">Home</a></li><li aria-current="page">Contact</li></ol>
    <div class="page-hero-grid">
      <div class="flow" style="--flow: var(--space-s)">
        <p class="eyebrow">Contact</p>
        <h1 class="h1" id="page-title">Laten we kennismaken</h1>
      </div>
      <div class="lead">
        <p class="text-l">Heb je vragen, bijzondere wensen of wil je meer weten over de mogelijkheden? Neem gerust vrijblijvend contact met mij op.</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--tight" aria-label="Contactgegevens">
  <div class="wrap contact-layout">
    <div class="contact-main" data-reveal>
      <ul class="contact-list" role="list">
        <li>
          <span class="contact-icon">{ICON["chat"]}</span>
          <div><h2 class="h3">WhatsApp</h2><p class="muted">Het snelst: stuur me een berichtje, dan reageer ik zo snel mogelijk.</p></div>
          <a class="btn" href="{SITE["whatsapp"]}" rel="noopener">Stuur een WhatsApp</a>
        </li>
        <li>
          <span class="contact-icon">{ICON["phone"]}</span>
          <div><h2 class="h3">Bellen</h2><p><a class="link" href="{SITE["phone_link"]}">{SITE["phone"]}</a></p></div>
        </li>
        <li>
          <span class="contact-icon">{ICON["mail"]}</span>
          <div><h2 class="h3">Mailen</h2><p><a class="link" href="mailto:{SITE["email"]}">{SITE["email"]}</a></p></div>
        </li>
        <li>
          <span class="contact-icon">{ICON["pin"]}</span>
          <div><h2 class="h3">Fotostudio in {SITE["city"]}</h2><p class="muted">Naast fotografie op locatie heb ik een eigen fotostudio in {SITE["city"]}, waar je op afspraak van harte welkom bent.</p></div>
        </li>
      </ul>
      <div class="contact-note flow">
        <p>Of het nu gaat om een mooie herinnering, een bijzondere fotoshoot of een creatieve samenwerking, ik denk graag met je mee. Ik kijk ernaar uit om van je te horen!</p>
        <p class="signature">Liefs, Sabine</p>
        <div class="socials socials--dark">
          <a href="{SITE["instagram"]}" aria-label="Instagram" rel="noopener">{ICON["instagram"]}</a>
          <a href="{SITE["facebook"]}" aria-label="Facebook" rel="noopener">{ICON["facebook"]}</a>
          <a href="{SITE["tiktok"]}" aria-label="TikTok" rel="noopener">{ICON["tiktok"]}</a>
        </div>
      </div>
    </div>
    <figure class="contact-media" data-reveal>{img_tag(p, im("studios", 13), sizes="(max-width: 760px) 100vw, 40vw", eager=True)}</figure>
  </div>
</section>

<section class="section section--tight section--surface" aria-labelledby="meer-title">
  <div class="wrap">
    <h2 class="h3" id="meer-title" style="margin-bottom: var(--space-m)">Waar kan ik je mee helpen?</h2>
    <nav class="other" aria-label="Fotografie">{chips}</nav>
  </div>
</section>"""
    schema = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact", "url": BASE_URL + "/contact/", "about": {"@id": BASE_URL + "/#bedrijf"}}, ensure_ascii=False) + "</script>"
    html = page(p, "/contact/", "Contact | Jammel'S Fotografie, fotograaf in Wassenaar",
                "Neem vrijblijvend contact op met Sabine Henzing van Jammel'S Fotografie. Via WhatsApp, telefoon of mail, of kom langs in de fotostudio in Wassenaar (op afspraak).",
                body, current="contact", extra_head=schema + schema_crumbs([("Home", "/"), ("Contact", "/contact/")]))
    write("contact/index.html", html)


# ---------------------------------------------------------------- over mij
def build_about():
    p = "../"
    trio = "\n".join(f"<figure>{img_tag(p, im(*x), sizes='(max-width: 760px) 50vw, 30vw')}</figure>" for x in [("portfolio", 4), ("weddings", 0), ("events", 9)])
    body = f"""<section class="page-hero" aria-labelledby="page-title">
  <div class="wrap">
    <ol class="crumbs" role="list"><li><a href="{p}">Home</a></li><li aria-current="page">Over mij</li></ol>
    <div class="about about--page">
      <div class="about-media" data-reveal>
        <figure class="main">{img_tag(p, im("over-mij", 0), sizes="(max-width: 760px) 100vw, 42vw", eager=True)}</figure>
      </div>
      <div class="about-body">
        <p class="eyebrow">Over mij</p>
        <h1 class="h1" id="page-title">Hi, ik ben Sabine Henzing</h1>
        <p class="text-l">Het gezicht achter Jammel'S Fotografie. Met passie voor fotografie, oog voor detail en gevoel voor sfeer leg ik momenten vast zoals ze écht zijn. Puur, spontaan en vol emotie.</p>
        <p>Van liefdevolle bruiloften en bruisende evenementen tot persoonlijke portretten in mijn fotostudio in {SITE["city"]}. Mijn passie? Niet alleen mooie beelden maken, maar herinneringen creëren die blijven.</p>
        <p class="signature">Liefs, Sabine</p>
      </div>
    </div>
  </div>
</section>

<section class="section section--surface" aria-labelledby="waarom-title">
  <div class="wrap split">
    <h2 class="h2" id="waarom-title" data-reveal>Meer dan mooie foto's</h2>
    <div class="body" data-reveal>
      <p class="text-l">Fotografie is voor mij het vastleggen van echte emoties, bijzondere momenten en herinneringen die een leven lang meegaan.</p>
      <p>Met een rustige, persoonlijke en betrokken aanpak zorg ik ervoor dat iedereen zich op zijn gemak voelt voor de camera. Juist dan ontstaan de meest spontane en waardevolle beelden.</p>
      <p>Of het nu gaat om een gezinsshoot, portret, zwangerschap, boudoirshoot, bruiloft of zakelijke reportage: iedere fotosessie krijgt de aandacht en zorg die zij verdient.</p>
      <p>Ik heb oog voor detail, liefde voor natuurlijk licht en een passie voor het vertellen van verhalen door middel van beeld. Mijn doel is niet alleen om foto's te maken, maar om herinneringen tastbaar te maken: beelden waar je met een glimlach op terugkijkt, vandaag én over vele jaren.</p>
    </div>
  </div>
</section>

<section class="section" aria-labelledby="quote-title">
  <div class="wrap">
    <h2 class="display about-quote" id="quote-title" data-reveal>Mensen zien zoals ze echt zijn. Puur, spontaan en op hun mooist.</h2>
    <div class="trio" data-reveal>
{trio}
    </div>
  </div>
</section>

<section class="section section--tight" aria-labelledby="werkwijze-title">
  <div class="wrap">
    <div class="section-head"><h2 class="h2" id="werkwijze-title">Zo werken we samen</h2></div>
    {steps_html()}
  </div>
</section>

{contact_section(p)}"""
    html = page(p, "/over-mij/", "Over mij: Sabine Henzing | Jammel'S Fotografie",
                "Maak kennis met Sabine Henzing, het gezicht achter Jammel'S Fotografie. Met passie, oog voor detail en een eigen fotostudio in Wassenaar.",
                body, current="over-mij", extra_head=schema_crumbs([("Home", "/"), ("Over mij", "/over-mij/")]))
    write("over-mij/index.html", html)


def lightbox():
    return f"""<dialog class="lightbox" id="lightbox" aria-label="Foto vergroot">
  <img alt="">
  <button class="lb-btn lb-close" type="button" aria-label="Sluiten">{ICON["close"]}</button>
  <button class="lb-btn lb-prev" type="button" aria-label="Vorige foto">{ICON["prev"]}</button>
  <button class="lb-btn lb-next" type="button" aria-label="Volgende foto">{ICON["next"]}</button>
  <p class="lb-count"></p>
</dialog>"""


def write(rel, html):
    if 'data-full=' in html:
        html = html.replace("</main>", lightbox() + "\n</main>")
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(html)
    print("geschreven:", rel)


def build_meta():
    urls = ["/", "/over-mij/", "/prijzen/", "/contact/"] + [f"/{s['slug']}/" for s in SERVICES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"  <url><loc>{BASE_URL}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", sm)
    if PROPOSAL:
        write("robots.txt", "User-agent: *\nDisallow: /\n")
    else:
        write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n")
    fav = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#637873"/><text x="32" y="45" text-anchor="middle" font-family="Georgia, serif" font-size="38" fill="#fff">J</text></svg>'
    write("assets/favicon.svg", fav)


if __name__ == "__main__":
    build_home()
    for s in SERVICES:
        build_service(s)
    build_prices()
    build_contact()
    build_about()
    build_meta()
