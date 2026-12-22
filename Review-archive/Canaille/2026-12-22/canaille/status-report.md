# Canaille – svensk Weblate-översättning

Kontrollerad 2026-12-22. Aktuell release: 0.4.5, 2026-11-19 ([GitLab-taggar](https://gitlab.com/yaal/canaille/-/tags)). Projektet och komponenten var olåsta. Projektinstruktionen säger att endast kompletta översättningar ska sammanfogas.

## Resultat

| Statistik | Före | Efter |
| --- | ---: | ---: |
| Översatta strängar | 0/693 | 693/693 |
| Fuzzy | 0 | 0 |
| Felande Weblate-kontroller | 0 | 0 |

693 strängar lades till. En redan översatt svensk term rättades: `Scope` ändrades från `Omfattning` till `Omfång`. De 693 nya måltexterna förfinades i 47 strängar under QA. Importerna accepterade 693, därefter 37, 8, 2 och 1 ändrad sträng.

Weblate API:s enhetsläsning efter uppladdning innehåller 693/693 exakta käll-/målpar som i `sv-reviewed.po`. Projektets övriga komponenter vid kontrollen var `glossary` och `documentation`; detta arbete gäller komponenten `canaille`.

## Validering

- `msgfmt --check --check-format`: godkänd för hel fil och deltafil.
- `l10n-lint` utan `--gtk`: 0 fel. Två dokumenterade varningar: ett exempeltelefonnummer flaggas som talintervall, och den lokaliserade exempel-URL:en `https://mywebsite.example` → `https://exempel.se` flaggas av URL-bevarandekontrollen. Numeric mismatch-notiserna för telefon- och adressplatshållare är avsiktliga lokaliseringar av användarsynliga exempelvärden.
- Platshållare, pluralformer, markup, radbrytningar, understreck/acceleratorer och övriga URL:er jämförda mot engelska källfilen: 0 avvikelser. Svenska pluralformer kan korrekt ha identisk text, till exempel `objekt`.
- TBX kontrollerad med `xmllint` och XML-parser: giltig, 17 termposter.
- Stavning kontrollerad med `hunspell -d sv_SE`; `hunspell-sv` saknas. Rimliga tekniska och svenska sammansättningsundantag finns i `hunspell-exceptions.md` och `hunspell-unknown.txt`.
- Weblate-kontroller för QR-förkortningen, telefonexemplets upprepade nollor, svensk identisk pluralform och korrekta återanvända etiketter avfärdades som falska positiva.

## Filer

`en-source.po` och `sv-before.po` är originalen. `sv-reviewed.po` är den granskade fullständiga filen. `canaille-sv-delta.po` innehåller enbart de 693 svenska målsträngarna. `reviewed.diff`, `preflight-current.json`, `component-after.json`, `server-readback-units.json`, `readback-verification.json` och `validation-summary.json` dokumenterar ändringar och kontroller.

## Blockerare

Inga översättnings- eller Weblate-blockerare. Weblate-komponenten har 24 timmars väntetid för åldersbaserad commit; API-importen är verifierad i Weblate, medan eventuell senare push till Canaille GitLab följer projektets Weblate-arbetsflöde.
