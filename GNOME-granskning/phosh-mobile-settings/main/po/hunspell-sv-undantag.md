# Hunspell-SV — Phosh Mobile Settings (main/po)

Körning: `hunspell -d sv_SE -l` på alla svenska översättningsformer i katalogen (363 former; krediter undantagna). Samtliga markeringar har bedömts i sammanhang. Inga stavfel återstår.

## Tekniska namn och termer

- `Phosh`, `Librem`, `U-Boot`, `VPU`, `Wi-Fi`, `wwan`, `Ogg` och `Cell Broadcast` är produkt-, format-, protokoll- eller nätverkstermer.
- `Haptik` och `modifierartangenter` är relevanta tekniska termer; `Broadcast-meddelanden`, `Phosh-mobilinställningar`, `Phosh-utvecklarna`, `Phosh-version` och `Standardkompletterare` är begripliga svenska sammansättningar.
- `%.2f` är en formateringsspecifikation, inte löptext.

## PO- och acceleratorfragment

- `vbryt`, `ngra`, `terställ`, `kärmtangentbord` och `lj` uppstår när Hunspell tolkar GTK-acceleratorn `_` som ordgräns i exempelvis `A_vbryt`, `Å_ngra` och `s_kärmtangentbord`. Den synliga texten och acceleratorerna är korrekta.
- `on` kommer från den mjuka avstavningsmarkören i `Nät­kont­on`; det är inte ett engelskt användargränssnitt.
- `ljud-` är en medveten svensk ellipsform i `ljud- eller videosamtal`.

## Åtgärdade markeringar

- `gesm` i den engelska sökordslistan rättades till `GSM`.
- `Tangentindikatorpoppupp` rättades i befintlig text; rättelsen ska inte finnas kvar som Hunspell-undantag.
- `Mediavolym` ändrades till `Medievolym`.
- Den ovanliga formen `skärmurtag` ersattes med `utskärningar i skärmen`.
