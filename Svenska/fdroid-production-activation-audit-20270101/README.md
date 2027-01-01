# F-Droid – kontroll av publicerad svenska

Vid kontrollen saknades sv i masterfilens languages. [MR 1688](https://gitlab.com/fdroid/fdroid-website/-/merge_requests/1688) var öppen och lade till sv i languages. Dess två rapporterade pipelines hade lyckats. De verifierar inte att svenska är publicerad.

De publika adresserna /sv/ och /sv/packages/ svarade med HTTP 200 men returnerade engelskt HTML med lang="en" och engelsk sidtext. Det visar att dessa svar ännu inte styrker en svensk lansering.

GitLab CI använder en separat lista för sin delmängd av byggda språk. Den ordinarie språklistan styr den fullständiga byggnaden enligt projektets konfiguration. Projektets lanseringsskript kräver över 99 procent i f-droid, website och website-pages. Weblate frågades inte här på grund av tidigare hastighetsbegränsning.

audit.py sparar aktuell revision, MR-diff, pipeline-status och observerat språk i audit.json. Svenskt källunderlag och väntande uppladdning dokumenteras i separata arkiv.
