# Mustafa · Projekt

Källkoden till [maibra23.github.io/M-Portfolio](https://maibra23.github.io/M-Portfolio/), en svensk portfoliosida som samlar mina projekt inom ekonomi, finans, statistik och juridik.

Sidan byggs med [Quarto](https://quarto.org) och publiceras från mappen `docs/` med GitHub Pages.

## Uppdatera sidan

| Vad du vill ändra | Fil |
|---|---|
| Ett projektkort, en applänk eller en kodlänk | `data/projekt.yml` |
| Startsidan med projektkorten och de fyra diagrammen | `index.qmd` |
| Visualiseringar, med raderna att bläddra i sidled | `visualiseringar.qmd` |
| Diagrammen på startsidan (byggs med SQL i DuckDB) | `diagram/hemdiagram.js` |
| Teknik: arkitektur och kodutdrag | `teknik.qmd` |
| LinkedIn och mejladress | `_variables.yml` |
| Om mig | `om-mig.qmd` |
| Fallstudierna för R projekten | `projekt/*.qmd` |
| Färger, typsnitt och layout | `styles/tema.scss` |
| Hur ett projektkort ser ut | `mallar/projektkort.ejs` |

En knapp till appen visas automatiskt när fältet `app:` finns i `data/projekt.yml`.

```bash
quarto render      # bygger om sidan till docs/
quarto preview     # förhandsgranskning lokalt
```

## Mappar

* `images/visualiseringar/` åtta utvalda diagram med olika syften
* `images/galleri/` fler diagram, en mapp per projekt
* `images/projekt/` figurer till fallstudierna
* `projects/` de fullständiga tekniska rapporterna för R projekten, på engelska, med all kod
* `r-projekt/` källkoden till R projekten (Quarto och R, kräver lokala data för att köras om)
