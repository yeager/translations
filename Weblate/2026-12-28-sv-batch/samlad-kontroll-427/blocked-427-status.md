# Samlad kontroll av nio blockerade komponenter

Den samlade QA-kopian omfattar 33 073 källposter. Originalutkasten behåller sina granskningsmarkeringar. QA-kopiorna är avsedda för kontroll och ska inte importeras.

Kontrollen upptäckte omfattande ord- och teckenupprepningar i HelixScreen. 110 poster rättades först och ytterligare 17 efter en ny lintkörning. Det senaste YAML-utkastet är helixscreen-sv-context-426.yml. Alla 7756 översättningsbara poster har samma platshållare som källtexten.

Fem texter i OpenHangar och en i YumaPlayer fick också rättelser. Senaste underlagen är openhangar-weblate-427.po och yumaplayer-sv-weblate-427.xml.

msgfmt passerade för alla nio QA-kopior. l10n-lint rapporterade ett fel i Rotorflight som orsakas av att den engelska källan har två öppnande strong-taggar. Den svenska texten har ett korrekt avslutande element. Övriga komponenter hade noll lintfel. Varningar återstår, inklusive 139 i HelixScreen. De omfattar bland annat tekniska termer och interpunktion.

svlang och hunspell-sv kördes för alla komponenter. Terminologibanken och 268 svenska TMX-filer samt PO-minnen kontrollerades. 16 exakta minnesförslag kräver kontextbedömning. Terminologiträffar innehåller många falska positiva resultat. Automatkontrollerna bevisar inte fullständig språklig kvalitet.

Inga nya Weblate-språk aktiverades och inget importerades. Tidigare aktiveringsförsök nekades med HTTP 403. Fullständig semantisk granskning av alla utkast återstår.
