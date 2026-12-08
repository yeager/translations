# Svensk darktable-granskning — 2026-12-06

## Underlag och överlapp

Aktuell upstream var `darktable-org/darktable` master, commit `65cb327a15bb26b5fefa95f3da52247ccaf5ad01`. Den hämtade `po/sv.po` är byteidentisk med det lokala originalet; `darktable.pot` är också byteidentisk med senaste POT i master. Kontrollerade befintliga PR:er: de senaste svenska uppdateringarna är redan sammanslagna och ingen öppen svensk PR fanns.

## Granskning och resultat

Radgranskade den kompletta svenska katalogen mot källtext och korrigerade 213 poster, bland annat pluralformer, tekniska formuleringar, typografi, markup, grammatik och tidigare översättningar. Rättade felaktig riktning i texten om X-Trans-demosaikering, bevarade placeholders och radbrytningar, tog bort aktiva förekomster av ”Vänligen” och ändrade ”editera”/”editering” till ”redigera”/”redigering”. En uppföljningsgranskning korrigerade även den kvarvarande frasen ”avbryt editering” till ”avsluta redigeringen”. Inga obsolete-poster ändrades.

- 6 787 aktiva poster; 0 fuzzy; 0 saknade (pluralformer kontrollerade).
- `msgfmt --check-header --check-domain --statistics`: godkänd, 6 787 översatta meddelanden.
- `l10n-lint`: 0 fel, 45 varningar. Varningarna är främst långa beskrivningar, kontextlistor med `|`, pluralformer där svensk böjning är identisk och befintliga acceleratormarkeringar.
- Hunspell kördes med `hunspell-sv`-ordlistan. 1 196 tokenflaggar, huvudsakligen formatsträngar, kod, produktnamn och fototerminologi; inga stavningsrättelser gjordes automatiskt.
- `svlang skrivregler` hittar nu en signal, `sss` i tidsstämpelmallen `ÅÅÅÅ:MM:DD[tt:mm:ss[.sss]]`; den är avsiktlig. Obsolete-översättningar lämnades orörda.
- Svenska TM och FOSS-terminologiresurser användes som referens för återkommande uttryck, bland annat vitpunkt/högdagrar. Exakta TM-kandidater granskades i stället för att duplicera befintliga strängar.

## Inskickning

PR: https://github.com/darktable-org/darktable/pull/23387 — öppen, innehåller endast `po/sv.po`.
