# JASP Quality Control – lokal CI-rättning

[PR 683](https://github.com/jasp-stats/jaspQualityControl/pull/683) hade tre fel i Ubuntu-testloggen. Två tester väntade på äldre engelska meddelanden med (s), och ett väntade på samma form för 15 observationer. R-koden ändrades så att engelsk reservtext förblir kompatibel medan gettext fortfarande kan välja svenska pluralformer.

## Verifiering

En isolerad R-kontroll av tre kodvägar och fyra kombinationer per fil gav 12 avvikelser före rättningen och 0 efter. R:s xgettext2pot extraherade båda pluralparen. En tillfällig svensk testkatalog kompilerades med msgfmt och verifierades med ngettext för 1 och 15. Den ingår bara som testfixtur.

De skyddade befintliga testerna ändrades inte. Hela JASP-testsviten kördes inte lokalt. Rättningen finns i en lokal gren och har inte skickats till PR:n. Fullständig CI återstår efter publicering.

compat.patch innehåller ändringarna. verify-quality.R körs med QUALITY_ROOT satt till modulens rot. PR-huvudet före rättningen var 61e49a109479226c45341c2cbb407b07e4658191.

Lokal commit är `fbf1ace556653abbb5d74b843fc173646815d057` på `fix/quality-control-plural-compat`.
