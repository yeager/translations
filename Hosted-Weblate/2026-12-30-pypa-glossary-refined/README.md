# PyPA – svensk termlista

61 termer analyserades och svenska förslag togs fram. 11 källtermer är markerade som skrivskyddade eller ej översättningsbara och lämnades orörda i TBX-filen. Övriga 50 finns i review.tbx. Termer med flera varianter har källans kontext i proposed-terms.json. review.po är granskningsunderlaget.

Weblate rapporterade samtliga 61 enheter med status 100 (skrivskyddad), trots att de svenska termfälten var tomma. Ett vanligt TBX-filuppladdningsförsök gav HTTP 200. Återläsning visade 0 av 50 föreslagna termer sparade. Ingen lyckad publicering har verifierats. live.tbx och after.tbx är exporter före och efter försöket.

Msgfmt, l10n-lint, svlang, hunspell-sv, swedish-foss-terminology och 15 svenska TMX-minnen användes. Termförslag behöver bedömas i sammanhanget, särskilt flertydiga ord som raise och maintainer.

Weblates dokumentation beskriver hur [ordlistor](https://docs.weblate.org/en/latest/user/glossary.html) och [TBX](https://docs.weblate.org/en/latest/formats/tbx.html) hanteras. Kontrollera komponentens redigerbarhet och termhantering innan ett nytt försök.

## Fördjupad kontroll

Förslagen för web UI, built distribution, version specifier och raise har setts över. Raise avser här undantag i Python. proposed-terms.json innehåller förslagen och källans flaggor. terms.json innehåller terminologibankens träffar.

Weblates ordlista är fortfarande skrivskyddad enligt enhetsstatusen. Ingen ny publicering har verifierats.
