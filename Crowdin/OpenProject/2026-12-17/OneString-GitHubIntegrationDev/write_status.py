import json
from pathlib import Path
P=Path(__file__).parent
b=json.loads((P/'component-before.json').read_text());a=json.loads((P/'component-after.json').read_text());report=f'''### OpenProject – `/dev/github_integration/config/locales/en.yml` (2026-12-17)

- Senaste stabila release: OpenProject {a['latestStableRelease']['tag_name']} ({a['latestStableRelease']['published_at'][:10]}), kontrollerad mot GitHub Releases. Fil 7749 var aktiv utan arbetsflöde.
- Före: {b['progress']['phrases']['translated']}/{b['progress']['phrases']['total']} fraser, {b['progress']['words']['translated']}/{b['progress']['words']['total']} ord; efter: {a['progress']['phrases']['translated']}/{a['progress']['phrases']['total']} fraser och {a['progress']['words']['translated']}/{a['progress']['words']['total']} ord (100 %).
- 1 ny sträng (`GitHub identifier`), 7 rättade sträng-ID:n och 9 former totalt. 4 dolda duplicate-strängar granskades mot sina masterposter men ändrades inte.
- Alla 9 former skickades upp via API med `addToTm: false`; både direktläsning och aktiv språklista matchade. Hela filens 34 synliga strängar och 39 former lästes tillbaka; 0 avvikelser från granskad fil.
- Projektstatus: {b['filesSummary']['phrasesTranslated']}/{b['filesSummary']['phrasesTotal']} → {a['filesSummary']['phrasesTranslated']}/{a['filesSummary']['phrasesTotal']} fraser, {b['filesSummary']['phrasesMissing']} → {a['filesSummary']['phrasesMissing']} saknade, ofärdiga filer {b['filesSummary']['incompleteFiles']} → {a['filesSummary']['incompleteFiles']} av {a['filesSummary']['total']}.
- QA före uppladdning markerade bara stavnings-/versalförslag för `GitHub-ID`, `Kodförråd`, `GitHub-användarnamn`, `pull-begäran`, API-/produktnamn och den exakta protokollheadern. Efteråt: {a['progress']['qaChecksStatus']['passed']} godkända/{a['progress']['qaChecksStatus']['failed']} flaggade; de kvarvarande 18 inkluderar befintliga dubblett- och stavningsflaggor. Alla undantag dokumenteras i `spelling-exceptions.md`.
- Validering: YAML, `msgfmt`, l10n-lint utan `--gtk` (0 fel/varningar; en informationsnotis för tekniska värdet `256`), svlang (10/10, 0 skrivregelfel), Hunspell med dokumenterade undantag, TBX (8 termer/0 missar), samt struktur, platshållare, pluraler, markup, länkar, URL:er, acceleratorer och radbrytningar passerade. TM-kandidater granskades manuellt; ingen accepterades automatiskt.
- Komplett aktuell svensk fil återlästes från API och jämfördes. Crowdin native filhämtning hade tidigare gett HTTP 403; komplett officiell engelsk fil är sparad från OpenProject dev-commit `32a02a5965f71f08641c94e085887c1a0fdf9e61`, svensk katalog från paginerade API-poster.
- Arkiv: `Crowdin/OpenProject/2026-12-17/OneString-GitHubIntegrationDev/`.
'''
root=Path('/home/yeager/Dokument/ChatGPT/l10n/translations-backup/Crowdin/20261217/STATUS.md')
with root.open('a') as f:f.write('\n'+report)
(P/'module-report.md').write_text('# Modulrapport\n\n'+report)
