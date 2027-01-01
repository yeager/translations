# Svensk språkgranskning av Python-dokumentationen

## Underlag

Granskningen utgår från den offentliga svenska källsamlingen [python/python-docs-sv](https://github.com/python/python-docs-sv/tree/81c60415787457efee57ec8f39f903d68737cbd1), daterad 2026-03-20. Den omfattar sju PO-filer och 3 198 översatta poster. Detta är inte ett verifierat aktuellt uttag från Transifex.

Python Developer’s Guide hänvisar översättare till [python-newest](https://app.transifex.com/python-doc/python-newest/language/sv/). Ingen ändring eller godkännandemarkering har gjorts i Transifex. Kontrollera aktuell källtext och måltext i editorn före införande.

## Resultat

Fem förslag i `proposals.po` och `proposals.json` gäller kodexempel i library/stdtypes.po. De bevarar körbara identifierare, klassnamn och exempelutdata. I fyra exempel behålls den engelska kodens text och utdata för att undvika att förändra exekveringen. Det första exemplet har svensk text i två formatsträngar. Förslagen är inte införda uppströms.

## Kontroller

- l10n-lint granskade 3 198 poster och rapporterade fyra fel och 66 varningar. Se `lint.json`. Förslagen har noll fel och en varning om upprepning över radgräns i kod.
- svlang analyserade sammanfogad måltext. Resultatet i `svlang.txt` påverkas kraftigt av kod, symboler och tekniska termer. Poängen är ingen bedömning av översättningarnas kvalitet.
- Hunspell med sv_SE gav ordlisteträffar i `hunspell.txt`. Kod och Sphinx-roller ingår i underlaget och ger många falska träffar.
- Swedish FOSS Terminology och Swedish TM användes genom lokala ordverk-resurser för ett urval av korta tekniska termer. Se `terminology-tm.json`. Exakta träffar ger förslag som kräver kontextbedömning.
- Förslagen granskades mot källtexten och Python-syntaxen. Fullständig semantisk genomgång av alla 3 198 poster har inte gjorts.

## Komplettering för python-newest

En separat lokal TMX-kopia från synkroniseringen innehöll 75 segment märkta python-newest. Åtta förslag från denna kopia finns i `tmx-proposals.po` och `tmx-proposals.json`. De gäller bland annat Sphinx-roller och terminologi. l10n-lint rapporterade noll fel och varningar för förslagen. Kopians fullständighet och aktuella status i Transifex har inte verifierats. Förslagen har inte skickats till Transifex.

## Liveuppdatering via API

Efter den lokala granskningen hämtades aktuella poster från Transifex API för 28 resurser, totalt 30 892 svenska översättningsplatser. Förslagen jämfördes med källtext och aktuell måltext. Sju ändringar och tre kompletteringar av kodexempel skrevs till Transifex och återlästes. Se `receipts.json` och `fill-receipts.json` för kvittenser. Alla tio har status verifierad i kvittenserna. Transifex anger fortfarande reviewed=false. Ingen massgodkänning gjordes. Detta ersätter tidigare uppgift om utebliven liveuppdatering.
