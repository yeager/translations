# Home Assistant Core – granskning batch 51

Granskade Lokalise-positioner **6758–6877** (120 rader). Alla strängar kontrollerades mot livevärden och aktuell HA Core-källa där det fanns en ägare.

## Resultat

- 82 direkta källmatchningar, 28 live-referenser och 10 historiska källvägar.
- 24 rader har tidigare fullgranskning och återanvändes utan dubbelarbete.
- Referenser: 28/28; tomma mål: 0; platshållaravvikelser: 0.
- Åtta översättningar sparades och API-återlästes: två Tuya-dammsugarlägen, två Tuya-luftkvalitetsnivåer och tre Yamaha-lägen, samt Tuya högerbåge; rapportfilen anger respektive rad.
- KNX options-nyckeln synkades med aktiv config error-ägare. Plugwise historiska väljarlägen mappades till tidigare granskade aktuella ägare.
- `svlang` rapporterade inga skrivregelfel eller anglicismer. Hunspell-träffarna var modeller/produktnamn och etablerade tekniska termer.

## Källkod

Inget nytt entydigt källkodsfel hittades i detta intervall.

Nästa Lokalise-indexposition: **6878**. Core-granskningen fortsätter.
