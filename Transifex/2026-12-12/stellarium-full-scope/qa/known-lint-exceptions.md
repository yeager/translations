# QA-undantag och kända falska positiva

- Meteorbeskrivningen i `plugins/MeteorShowers/src/gui/MSConfigDialog.cpp` har fel stängningstagg i källan: sista `<dd>` stängs som `</dt>`. Svensk text använder korrekt `</dd>`. Det enda `l10n-lint`-felet beror på denna källskillnad.
- `{label}` i Stellariums C++-källkod omvandlas dynamiskt till HTML-länkar (`HelpDialog.cpp`, `StelModuleMgr.cpp`, `TelescopeDialog.cpp`). PO-exporten flaggar dem därför `no-python-brace-format`.
- `%1`–`%4` är Qt-platshållare. Länkplatshållare kan följas direkt av `here`; berörda poster använder `qt-format`.
- Fem kvarvarande tankstrecksvarningar gäller intervall inuti engelska boktitlar och artikeltitlar. De har behållits exakt som publicerade.
- Versionsnumret Qt 5.8 ska behålla decimalpunkt; datumkontrollen för `10/10/10 bits` gäller färgdjup, inte ett datum.
- `actual`-falsk vän flaggas trots korrekt `faktiska`; `current` är korrekt återgivet som `aktuell` i astronomisk kontext. `patronymikon` är en korrekt svensk term och flaggas på grund av delsträngen `patron`.
- `Meshir` och `Merga` är stjärnnamn, inte svengelska. `aaa.bbb.ccc.ddd` är ett bokstavligt IP-exempel och `deleteAllLabels` en kodidentifierare.
- Hunspellträffar omfattar också egennamn, bibliografiska titlar, Qt-/astronomiterm, mnemoniska snabbtangenter och kodtoken.

## Slutkontroll

`l10n-lint` kontrollerade tio kompletta PO-filer (11 790 poster): 1 fel från meteorsträngens felaktiga käll-HTML och 55 övriga varningar. `msgfmt --check --check-format` passerade för alla 17 PO-filer. `svlang` hittade två egennamn och fyra stavningsfalsklarm i IP-exempel/kod. Terminologikontrollen mellan core och webbplats var utan avvikelser.
