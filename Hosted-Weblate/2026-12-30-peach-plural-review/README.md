# Peach – svenska pluralformer

De 220 pluralnycklar som undantogs i det samlade underlaget har nu separata förslag för singular och plural i pairs.json. Båda formerna jämfördes med engelskan för platshållare, kod, flaggor, URL och HTML. Två versalfel rättades i katalogens provräkning och administrationens bokmärkesräkning.

review.po är ett granskningsunderlag med 440 poster. Det är ingen direkt Weblate-import. Weblates sparade export använder en nyckel per post, så publiceringssättet behöver verifieras mot projektets i18next-filhantering innan båda formerna kan skickas.

Node Intl.PluralRules kontrollerade 1 100 svenska pluralval. Testet kör pluralreglerna lokalt och omfattar inte hela Peach-gränssnittet. Msgfmt, l10n-lint, svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes. Lint gav noll fel och fyra varningar. PO-huvudets standardfält gav varningar i msgfmt.

Ingen uppladdning gjordes. Weblate svarade tidigare HTTP 429 med Retry-After.
