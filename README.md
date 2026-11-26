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

- `index.html`: homepage met hero-variant A (intro, diensten, beeldmozaïek, over mij, werkwijze, prijsindicatie, samenwerkingen, contact)
- `varianten/a|b|c/`: dezelfde homepage met drie hero-varianten en een keuzebalk, alleen voor het voorstel
- `over-mij/` en `contact/`: losse pagina's, zoals op de huidige site
- `<dienst>/index.html`: acht dienstpagina's uit één sjabloon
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
