# Woodpecker – svensk språkgranskning

Sju ytterligare texter har förbättrats, bland annat statusen för avvisade pipelines, felmeddelanden om behörighet och agentetiketter. changes.tsv visar källtext och ändringar. review.patch utgår från baseline.sv.json. Leveransfilen finns under delivery/.

Den engelska katalogens Git-objekt motsvarar aktuell upstream vid revision 79352db346bb8c55d21ad16f8940997af813ecd9. Alla 502 nycklar och interpolationsfält validerades. Msgfmt passerade och l10n-lint rapporterade noll fel och en varning. Svlang, hunspell-sv, swedish-tm och swedish-foss-terminology användes som stöd.

Svenska är fortfarande inte aktiverat i projektets Weblate. Ändringarna är lokala och har inte skickats in.
