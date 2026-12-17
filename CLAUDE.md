# Shareable Research

> Deze repo is een kopie van `shareable/` uit Studio-Bakkie/studio-bakkie-hackathon (commit fe0513b, 16 december 2026). Verwijzingen naar `../research` en `../skills` hieronder gelden alleen in die bronrepo. De site staat live op https://learning-heroes-033.github.io/multi-mind-kennisbank/.

Een deelbare versie van de research-pagina, voor mensen buiten het team. Zelfde opmaak en werkwijze als `../research/`: lees `../research/CLAUDE.md` voor frontmatter, slides, instructies, tools en interne links. Draai na elke wijziging `python3 build.py`.

## Wat hier anders is

- Neutraal in de artikelen en het eerste deck: geen namen van de organisatie of collega's, geen websiteprojecten, klanten of stackkeuzes. Schrijf "het team" of "een collega". Voorbeelden mogen over leertrajecten gaan.
- Het deck `ai-hackathon-in-slides` mag de hackathon met Mike en de gebruikte tools en thema's noemen. Het eigen project is daar alleen een oefencasus, zonder diepgang. De opzet wordt niet gepresenteerd als gebouwd voor één organisatie.
- Onderwerp: gedeeld AI-geheugen (Multi-Mind), Knowledge Pull, Push en Review, meerdere AI-tools op één bron, en GitHub.
- Afbeeldingen alleen uit `slides/img/` in deze map. De diagrammen zijn opnieuw gemaakt zonder namen of logo's; gebruik geen afbeeldingen uit `../research/slides/img/` zonder ze eerst te bekijken.
- Geen links naar de hackathon-, skills- of styleguide-pagina's.
- `build.py` werkt de hackathon-pagina niet bij.
- `### Uitgelicht` onder een slide met een link naar een heel artikel of een hele instructie toont een donkere kenniskaart met titel, samenvatting en leestijd of stappen.
- `### Kaarten` onder een slide met een lijst links naar artikelen, instructies of decks toont die als klikbare kaarten, net als op de overzichtspagina. Gebruik dit op de themaslides van het hackathondeck.
- Het hackathondeck volgt (sinds 10 december, concept uit ChatGPT): titel, tijdlijn op post-its, een kanbanbord (`stijl: kanban`, `####` per kolom, links met **titel** en korte context) met de acht thema's, en daarna drie hoofdstukken: Architectuur, Workflows en Toepassing. Elke slide heeft één boodschap, een vetgedrukte kernzin, een grote visual uit `slides/img/mm-*.svg` en hoogstens drie punten. Artikelen en instructies staan eronder als `### Uitgelicht` (één) of `### Kaarten` (meer).
- De Multi-Mind wordt op slide 7 tot en met 11 opgebouwd met `<p class="mm-steps">`: zet `class="on"` op de lagen die al zijn behandeld.
- De `mm-*.svg`-visuals zijn bewerkbaar (ChatGPT-concept). Ze gebruiken DM Sans met een Arial-fallback. Controleer na een wijziging de labelbreedte.
- Het hackathon-deck gebruikt `#ga-N`-links naar slides; die controleert `build.py` niet. Tel opnieuw na het toevoegen of verwijderen van een slide.
- Datums staan als datum op de kaarten, niet als "Dag 1".

## Publiceren

Gedeeld als claude.ai-artifact (`97a6be72-3665-40ed-bf5c-4f4df4c8b4f3`), zodat de link geen organisatienaam bevat. Publiceer `index.html`, `roadmap.html`, `roadmap-data.js`, `posts.json`, `themas.json`, `tools.json` en de bestanden in `posts/`, `slides/` (met `slides/img/`) en `instructies/`. Niet `CLAUDE.md`, `build.py` of `huisstijl.py`.

## Bron en artifact

- Deze map is de bron. ChatGPT en Claude werken allebei alleen in `shareable/`. De Claude-artifact is de kopie die met mensen buiten het team gedeeld wordt; neem nieuwe content daarnaar over op verzoek (publiceer alles behalve CLAUDE.md en build.py).
- De GitHub Pages-versie is openbaar onder een URL met de teamnaam. Deel extern alleen de artifact.
- Nieuwe artikelen zijn neutrale bewerkingen van stukken uit `../research/`. Kopieer niet letterlijk: haal namen, klanten, websitewerk en stackkeuzes eruit en gebruik voorbeelden over leertrajecten.

## Pagina's

- Vijf tabs: `index.html` (Overzicht voor Learning Heroes: momenten (#momenten, herbruikbaar), acht thema's met modal, meerwaarde), `research.html` (artikelen, slides, instructies; laadt `posts.json`), `skills.html` (neutrale kopie van `../skills/index.html`), `starter.html` (Starterset) en `roadmap.html` (AI-roadmap, alleen het profiel van Learning Heroes).
- `roadmap.html` en `roadmap-data.js` komen uit de bronrepo (daar leidt `build.py` de data af van `../ai-roadmap/`). Hier ontbreekt die map, dus `build.py` slaat de roadmap over: neem een nieuwe versie over uit `shareable/` van de bronrepo. Hier wijzen `promptBron` en `RAW_PATH` naar deze repo (`instructies/`, `posts/`).
- `starter.html` toont hier alleen de Learning Heroes-variant (Lars, 16 december 2026): geen variantschakelaar en geen algemene blokken. De bronrepo houdt beide varianten. Haal bij het overnemen van een nieuwe `starter.html` de `data-only="algemeen"`-blokken, de `vswitch-wrap` en de navigatielink naar `#ophalen` weg, en laat `setVariant('lh')` vast staan. `starter/multi-mind/` en `starter.json` blijven staan als basis voor de Learning Heroes-variant.
- Links tussen de pagina's zijn relatief (`research.html#slug`, `research.html#slides-deck/nr`), zodat ze ook in de artifact werken.
- De naam Learning Heroes mag op deze pagina's staan, ook op de openbare site (Lars, 10 december 2026).
- Huisstijl Learning Heroes (Lars, 16 december 2026), kleuren uit de Elementor-kit van learningheroes.nl: `--cream` #F9F1FF, `--paper` #FFFFFF, `--esp` #230E47, `--esp-card` #3B006C, `--esp-hover` #4E008F, `--muted` #5E5275, `--accent` #8B00FD, `--accent-dark` #4E008F, `--line` #E4D3F8, `--foam` #F1E1FF, `--cta` #24D76C (alleen als knopvlak met donkere tekst, nooit als tekst). Lettertype Gabarito. Naam in navigatie, footer en `<title>`: "Learning Heroes • AI Harnas", met het Learning Heroes-beeldmerk als inline SVG (`svg.lh-mark`) in plaats van het lagen-icoon. De bronrepo houdt de crème/espresso-stijl: haal bij het overnemen van een pagina of `roadmap-data.js` de kleuren en fonts door dezelfde vervanging met `python3 huisstijl.py <bestanden>`.
- Werk de thema-modals in `index.html` bij als er een artikel of instructie bijkomt.

## Outdated

- Een artikel, deck of instructie met `outdated: <reden>` in de frontmatter is niet meer actueel. `build.py` neemt het veld over in `posts.json`; `research.html` toont een rood label op de kaart en een melding bovenaan. Gebruik zo'n stuk niet als instructiebron. Haal het veld weg zodra het stuk is bijgewerkt (Lars, 17 december 2026).
- Actuele opzet (17 december 2026): vier lagen (Organizational, Management, Project, Personal Mind; Personal Mind in een eigen privé GitHub-account), automatische synchronisatie en de wekelijkse Kennisreview in plaats van een reviewvergadering. Zie `index.html#momenten` en de thema's 02 en 04.

## Migratiepagina

- `migratie.html` (tab "Migratie" in de navigatie van alle pagina's) legt de migratie uit en toont de migratiereview-tool in een iframe. `migratie/tool.html` is een kopie van het claude.ai-artifact `WHf2QWaf4RwMYvy5tUNT8p` (zelfde als `organization-mind/onboarding/migratie-review.html` in learning-heroes-033/multi-mind, 17 december 2026). De tool draait volledig in de browser en maakt geen verbinding met GitHub. Wordt het artifact bijgewerkt, neem de nieuwe versie dan opnieuw over in `migratie/tool.html`.
- Stap 5 (`migratie.html#kennisreview`) toont `migratie/kennisreview.html` met verzonnen voorbeeldpunten al geladen (het script in `migratie.html` klikt in de iframe op het voorbeeld en zet vooraf vijf keuzes, zodat alle tegels iets tonen). De voorbeeldlijst `VB` is hier uitgebreid naar negen punten (organisatie, klant en management); zet die terug na het overnemen. Het bestand is verder een kopie van `organization-mind/tooling/kennisreview/kennisreview.html` in learning-heroes-033/multi-mind (PR 11, 17 december 2026). Neem het opnieuw over als dat bestand verandert, en toon hier nooit echte inboxrecords.
- De drie prompts in `migratie.html#teksten` komen letterlijk uit `organization-mind/onboarding/migratie-project.md` en `organization-mind/onboarding/deep-scan.md` in learning-heroes-033/multi-mind (17 december 2026). Neem ze opnieuw over als die bestanden veranderen.

## Starterset spoor B

- De kopieerbare teksten in `starter.html#spoor-gebruikers` zijn letterlijke kopieën van de codeblokken in `organization-mind/onboarding/` van learning-heroes-033/multi-mind (`claude-project.md`, `chatgpt-project.md`, `kennis-ophalen.md`, `deep-scan.md`, `migratie-project.md`; stand 17 december 2026, na PR 3 en 4). Pas ze daar aan en neem ze hier letterlijk over, niet andersom.
