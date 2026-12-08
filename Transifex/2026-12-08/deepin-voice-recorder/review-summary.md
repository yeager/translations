# Deepin Voice Recorder – svensk radgranskning

Granskade alla 12 aktuella rader över resurserna deepin-voice-recorder och desktop. Fyra poster förbättrades: den saknade produktbeskrivningen kompletterades, två förekomster av appnamnet ändrades till Deepin Röstinspelare och Voice Recorder blev Röstinspelare. Övriga åtta översättningar behölls.

Transifex-projektet är arkiverat. API:t avvisade ändringsanropet med HTTP 409 project_archived; inga lokala ändringar har därför skickats upp. En komplett svensk PO-export med 12 icke-tomma strängar finns i deepin-voice-recorder-reviewed.sv.po. Live-API-avläsning efter det misslyckade skrivförsöket bekräftade att de 12 aktuella värdena är oförändrade och att den ursprungliga appbeskrivningen fortfarande är tom.

Källkodskontext kontrollerades i det arkiverade upstream-projektet martyr-deepin/deepin-voice-recorder. msgfmt --check --check-format passerar, l10n-lint har 0 fel/0 varningar och svlang ger naturlighetspoäng 10/10. Hunspell flaggar endast produktnamnet Deepin.

Tolv TMX-poster sparades som reviewed-locally-unpublished i yeager/swedish-tm på main (commit bc37543e). TM-noten anger att projektet är arkiverat och att värdena inte är publicerade.

Underlag: before.json, live-final.json, live-verification.json, local-review.json, review-proposal.json, api-write-blockers.json och deepin-voice-recorder-reviewed.sv.po.
