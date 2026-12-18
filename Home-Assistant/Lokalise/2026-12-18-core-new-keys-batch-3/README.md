# Home Assistant Core – nya källnycklar, batch 3 (2026-12-18)

203 nya engelska källnycklar finns i officiella Home Assistant Core `dev` (`a36d4bdb5db9c5d3130114b85d53c4310f5d300d`) men saknades i Lokalise-snapshoten från 2026-12-14. De omfattar bland annat Z-Wave JS kommandoklasser, Tuya, MyPV, HDFury, Schlage och AirGradient.

Alla 203 fick en svensk kandidat. HA:s `[%key:…%]`-källreferenser expanderades enligt Home Assistants uppladdningslogik; engelska källtexter och svenska mål för dessa använder verifierade värden från referensnycklarnas aktiva Lokalise-poster. Inga referensmarkörer förekommer kvar i batchen.

## QA

- 203 meddelanden; `msgfmt --check`: giltig PO.
- `l10n-lint --language sv --terminology`: 0 fel, 0 varningar.
- `svlang svengelska`: inga anglicismer.
- `svlang skrivregler --enable-interpunktion`: inga skrivregelfel.
- `svlang consistency`: konsekventa översättningar.
- Platshållar- och referenskontroll: inga avvikelser.
- Exakta källträffar mot kanonisk HA-TMX har redovisats i `tm-exact-candidates.json`; avvikande målförslag valdes efter nyckelkontext.
- Hunspell-träffar gäller protokoll-/produktidentifierare och tekniska sammansättningar; de granskades manuellt. Se `hunspell-unknown.txt`.

## Publiceringsstatus

Lokalise API avvisade skapandet av nycklar med HTTP 403 Forbidden. En separat kontroll av projektredigerarens behörigheter 2026-12-18 visade även `upload=0`, `manage_keys=0` och `review=0` för det aktiva kontot; se `lokalise-permissions.json`. Lokalise anger att `POST /projects/{project_id}/keys` kräver administratörsrättigheten **Manage keys** ([Create keys API](https://developers.lokalise.com/reference/create-keys)). Inga poster skapades och ingen readback kan därför rapporteras. Batchen är redo för uppladdning när rättigheten tilldelats eller Home Assistant-källnycklarna importerats till Lokalise.

Den fulla före-snapshoten finns i `active-keys-before.json.gz`; inga hemligheter eller API-tokenar arkiveras. Efterinventering mot HA Core `dev` `7304f86a2b1c7aa5deada1c6d5618b3bf6f35330` fann inga nya bladnycklar: Bluetti använder nu en referens till sin befintliga, verifierat översatta felnyckel och Home Assistant tog bort en äldre issue-sträng. Se `source-delta-after-inventory.json`; bevara referensen och gör ingen ny översättning av dess referensmarkör.
