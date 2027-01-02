# Svenska översättningar – kompletterande projekt

De kompletta lokala filerna för kaccounts-fedora och nani finns under projects. Weblate verifierades genom nedladdade originalexporter. Licenser och återstående kontroller anges i status.json.

Input Pad och libguestfs är ofullständiga. Inga ofullständiga filer har importerats till Weblate eller inkluderats bland de granskade filerna.

Kontrollerna omfattade hunspell med sv_SE, l10n-lint, svlang, jämförelse mot swedish-tm och terminologikandidater från swedish-foss-terminology. Gitleaks användes på publiceringspaketet. Terminologikandidater är förslag och kan avse kod, namn eller annan betydelse.

För nani ger rå lint på XML-adaptern och webbplatsens PO fel om radbrytningar som härrör från källans formatering. En separat normaliserad kontroll redovisas under qa. Tekniska format, platshållare och Android-resurser kontrollerades separat.
