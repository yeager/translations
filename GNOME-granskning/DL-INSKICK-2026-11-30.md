# Damned Lies-inskickningar — 2026-11-30

## Uppladdad

| Modul | Gren | Domän | Ändrade PO-poster | Verifiering |
|---|---|---|---:|---|
| simple-scan | master | po | 12 | API-uppladdning accepterad. Aktivitet 1582572 visar kommentaren ”Granskad och klar” och sammanslagen katalog 224/0/0. Uppladdad efter kontroll mot aktuell POT (SHA-256 `8ef42a66…`), `msgcmp` och `msgfmt --check`. Statistik-API:t visar ännu 220/1/3. |
| decoder | master | po | 10 | API-uppladdning accepterad 10:28 UTC. Aktivitet 1582574 visar kommentaren ”Granskad och klar” och sammanslagen katalog 75/0/0. Aktuell POT kontrollerad direkt före uppladdningen (SHA-256 `4f472f72…`); `msgcmp` och `msgfmt --check --check-format` godkända. Statistik-API:t visar ännu 74/0/1. |

Uppladdade och verifierade kataloger i denna logg: **2**.

## Kontroll av kön

- `gnome-maps/main/po` skickades inte: den aktuella POT-filen har tre nycklar som saknas i den granskade PO-filen.
- `simple-scan/master/po` och `decoder/master/po` var kompletta och uppladdades efter verifiering.
- Övriga lokalt färdiggranskade kandidater är inte uppladdade i denna omgång; den fortsatta kön ska hanteras varsamt med minst tio minuter mellan uppladdningar. Endast `main`, `master` och `gnome-51` ingår.


## Livekontroll av redan inskickade kataloger — 2026-11-30

| Modul | Tidigare aktivitet | Kontroll | Åtgärd idag |
|---|---|---|---|
| baobab/main/po | 1582236, 2026-11-28; ”Granskad och klar” | Sammanslagen fil 78/0/0 och matchar den lokalt granskade filen för aktiva strängar. Arkivets aktuella PO är ännu en aktiv översättning efter. | Ingen dubblettuppladdning; tillfällig reservation ångrades (1582586). |
| baobab/main/help | 1582235, 2026-11-28; ”Granskad och klar” | Sammanslagen fil 70/0/0; samtliga aktiva strängar matchar. | Ingen ny uppladdning. |
| gtk-doc/master/help | 1581341, 2026-11-23; ”Granskad och klar” | Sammanslagen fil 562/0/0; aktuell POT och lokal granskad PO matchar. Statistik-API:t ligger efter på 560/2/0. | Ingen ny uppladdning. |

GIMP Help `master/dialogs` fortsätter granskas lokalt: **3 125/3 170** unika strängar granskade, **45 återstår**. Den skickas inte innan hela katalogen är radgranskad och komplett.
