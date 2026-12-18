# Learning Heroes • AI Harnas (kennisbank)

> Deze repo is een **export**. De bron staat in Studio-Bakkie/studio-bakkie-hackathon, map `shared/learning-heroes/` (sinds 18 december 2026), en is op de hackathonsite te vinden via de dropdown Shared. Live hier: https://learning-heroes-033.github.io/multi-mind-kennisbank/.

## Werkwijze

- Bewerk artikelen, instructies, slides, de starterset en de pagina's in `shared/learning-heroes/` van de hackathonrepo, niet hier. Daar staat ook de volledige werkwijze (`shared/learning-heroes/CLAUDE.md`).
- Daarna, vanuit de hackathonrepo: `python3 shared/merk.py export learning-heroes <pad-naar-deze-repo>` en een pull request in deze repo. De export overschrijft alles behalve dit bestand. Bestanden die in de bron zijn verwijderd, haal je hier met de hand weg.
- `thema/learning-heroes.css` bevat alle kleuren, lettertypes en de knopstijl, `thema/logo-learning-heroes.svg` het beeldmerk. De pagina's gebruiken alleen `var(--…)`. Pas het thema aan in `shared/thema/` van de hackathonrepo.
- `roadmap-data.js` wordt in de bron afgeleid van `ai-roadmap/roadmap-data.js`; hier slaat `build.py` die stap over. `promptBron` wijst naar de ruwe bestanden van deze repo.
- Alle pagina's hebben `noindex, nofollow`: de kennisbank hoort niet in Google (Lars, 18 december 2026).
- Draai na een export `python3 build.py`; het moet eindigen met "alles klopt".
