# Strukturerad fallback, fjärde gruppen

Tio Popcon-prioriterade paket granskades mot exakt engelsk text från signerad Debian-release. Slutlig revision är `DDTP-fallback-structured-reviewed-004-v3.json`; femverktygsrapporten har 10/10 aktuella rader och inga lintfel. Tre rådgivande varningar gäller de bokstavliga namnen OpenGL och OpenGL-ES2 samt ett avslutande kommatecken i Psycopgs engelska källa. Identifierartriage gav inga frågor. Malins oberoende hashbundna rapport `malin-independent-fallback-structured-004-v3.json` bedömde 10/10 som betydelsemässigt likvärdiga.

Vid lokal köläggning hade alla paket redan äldre eller avvikande, ej slutgranskade lokala revisioner. `dpf-plugins-common` och `weechat-plugins` ersatte exakt tidigare QA-varningshållna kandidater genom den riktade `--replace-qa-held`-grinden. `libteam5` lades till utan tidigare jobb. Sju övriga, aktiva, strukturerade `model_pending`-utkast ersattes genom den utökade `--replace-pending`-grinden efter kontroll av exakt gammal och ny kandidat, QA och källa. Nu har samtliga tio exakt v3-kandidathash som aktiv `model_pending`-revision.

Modellens separata semantiska jämförelse och senare live-förhandskontroller återstår. **Inga DDTSS-skrivningar eller kontogodkännanden har gjorts här.**
