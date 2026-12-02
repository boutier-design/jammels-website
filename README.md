# Jammel'S Fotografie: verbetervoorstel

Statische HTML/CSS-versie van jammels.nl, als voorstel voor Sabine Henzing. Zelfde teksten en beelden als de huidige site op WordPress.com, in een rustiger ontwerp dat volledig responsive is en klaar voor technische SEO.

## Bouwen

De pagina's worden gegenereerd uit één script. Pas teksten, prijzen en beeldkeuzes aan in `_src/build.py` en draai daarna:

```bash
python3 _src/build.py
```

Lokaal bekijken:

```bash
python3 -m http.server 8411
```

## Structuur

- `index.html`: homepage met de hero op volledig scherm (menu over de foto, groot wit logo; door Sabine gekozen, was variant C), daarna intro, diensten, beeldmozaïek, over mij, werkwijze, prijsindicatie, samenwerkingen, contact
- `over-mij/` en `contact/`: losse pagina's, zoals op de huidige site
- `<dienst>/index.html`: acht dienstpagina's. Elke pagina volgt de opbouw van Sabines eigen pagina: een grote omslagfoto met kop en knop, daarna haar afwisseling van tekst en foto's in haar volgorde (`story` per dienst in `build.py`, blokken `media`, `row`, `cols`, `band`, `wide`, `trio`, `gallery`, `logos`). Daaronder prijzen, trouwalbum (bruiloft), "Ook interessant" en contact. Alle foto's in rijen, kolommen en galerijen openen in de lightbox.
- `prijzen/index.html`: alle pakketten
- `assets/site.css`: alle stijl, met tokens bovenaan
- `assets/site.js`: menu, megamenu (hover en klik), lightbox en de animaties
- `assets/vendor/`: GSAP 3.12.5 en ScrollTrigger, lokaal gehost
- `assets/img/`: WebP in 800 en 1600 px, `assets/fonts/`: Cormorant Garamond en Jost, lokaal gehost
- `assets/logo.svg`: logo als vector, overgetrokken van het visitekaartje
- `_src/images.json`: beelden per oude pagina met afmetingen

## Voorstelmodus

`PROPOSAL = True` in `_src/build.py` zet op elke pagina `noindex` en maakt een `robots.txt` die alles blokkeert, zodat Google de voorstelversie niet indexeert naast de echte site. Bij livegang op `False` zetten: dan komen er canonical-links en verwijst `robots.txt` naar de sitemap.

## Open punten

- Reviews van deperfectwedding.nl toevoegen (teksten nog aanleveren).
- Contactformulier in de definitieve versie; nu WhatsApp, bellen en mailen.
- Na de zoekwoordenanalyse de titels, descriptions en koppen bijstellen.
- Bij livegang 301-redirects van de oude URL's (`/weddings/`, `/studios/`, `/events/`, `/themas/`, `/boudoirs/`, `/sports/`, `/samenwerkingen-2/`, `/prijsijst/`, `/portfolio/`, `/over-mij/`, `/contact/`).
