# Nautilus main/po — uppföljningsrättelser 2026-12-04

Fyra delade strängar rättades efter källkontextkontroll i GNOME 51. Rättelserna tillämpades även på `main` för konsekvens. Ingen ny fullgranskning av `main` gjordes. Ändringen är lokal och ännu inte inskickad.

| Engelska | Före | Efter | Skäl |
|---|---|---|---|
| Files, also known as Nautilus, is the default file manager of the GNOME desktop. It provides a simple and integrated way of managing your files and browsing your file system. | Filer, även kallat Nautilus, är GNOME-skrivbordets standardiserade filhanterare. | Filer, även känt som Nautilus, är GNOME-skrivbordets standardfilhanterare. Den ger ett enkelt och integrerat sätt att hantera filer och bläddra i filsystemet. | Källkontroll: default betyder standard-, inte standardiserad; känt ger kongruens med programnamnet. |
| Password-protected ZIP, must be installed on Windows and Mac. | Lösenordsskyddad ZIP, måste vara installerat på Windows och Mac. | För att öppna lösenordsskyddade ZIP-arkiv krävs ett separat program på Windows och Mac. | Källkontext i nautilus-compress-dialog.c: förtydligar att stödprogram krävs för att öppna formatet. |
| Smaller archives but must be installed on Windows and Mac. | Mindre arkiv men måste vara installerat på Windows och Mac. | Mindre arkiv, men för att öppna dem krävs ett separat program på Windows och Mac. | Källkontext i nautilus-compress-dialog.c: förtydligar att stödprogram krävs för att öppna formatet. |
| Location Bar With Root Location | Platsrad med root-plats | Platsrad med rotplats | Källkontext: genvägen öppnar rotplatsen; ersätter den engelska hybridformen root-plats. |

