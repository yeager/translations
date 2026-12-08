# GNOME Damned Lies — inskickningar 2026-12-08

## Inskickat och verifierat

Alla fem uppladdningar skickades via Damned Lies API med kommentaren `Granskad och klar`. För varje katalog hämtades den senaste POT-filen och aktuell PO före uppladdningen. Aktivitetssidan visar uppladdningen och samtliga aktiva översättningar i den sammanslagna filen matchar den granskade filen.

| Modul | Gren/domän | Ändrade PO-poster | Komplett | Verifiering |
|---|---|---:|---:|---|
| GIMP Help | `master/dialogs` | 3 165 | 3 411/0/0 | Uppladdad PO och sammanslagen PO matchar granskad fil. |
| GNOME Music | `main/help` | 12 | 76/0/0 | Uppladdad PO och sammanslagen PO matchar granskad fil. |
| OCRFeeder | `master/help` | 85 | 135/0/0 | Uppladdad PO och sammanslagen PO matchar granskad fil. |
| Evolution ActiveSync | `master/po` | 5 | 60/0/0 | Uppladdad PO och sammanslagen PO matchar granskad fil. |
| Evolution Data Server | `gnome-51/po` | 10 | 88/0/0 | Uppladdad PO och sammanslagen PO matchar granskad fil. |

## Kö och blockerare

- **0 färdiggranskade kataloger återstår i den inskickningsbara kön** enligt den aktuella inventeringen.
- Déjà Dup `main/po` är komplett lokalt, men en annan översättares uppladdning väntar redan i Damned Lies. Den filen är 349/0/0 och skiljer sig från den lokalt granskade filen i 118 aktiva översättningar. Den lämnas orörd för att inte skriva över bidraget.
- Evolution Data Server `gnome-51` kunde skickas efter en ny API-kontroll: senaste POT matchade granskad POT och API:t erbjöd uppladdning. Den gamla rapporterade grenblockeringen är därmed löst.
- Evolution ActiveSync kunde skickas efter reservation via API; den senaste filen var komplett och ändringarna gällde acceleratorer.
- GIMP Help-dialogs, GNOME Music-hjälpen och OCRFeeder-hjälpen kunde skickas efter API-reservation eller direkt uppladdning.
- Gnome-news är arkiverad. Goffice har en annan aktiv reservation och är inte färdiggranskad. Papers och xkeyboard-config är låsta i aktuella workflows. Dia är inte färdiggranskad och upstream förbjuder AI-genererade översättningsbidrag. Dessa ingår inte i inskickningskön.

## Verifieringsfiler

Varje modulrapport i `GNOME-granskning/` länkar till API-svar, för- och efterstatus, aktivitetssida, uppladdad PO och sammanslagen PO.
