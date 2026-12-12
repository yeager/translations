# Svensk l10n för utvalda Flatpak-appar

Datum: 2026-12-06

## Omfattning

MuseScore Studio, KiCad, PrusaSlicer, Element, Krita, darktable, RawTherapee, DBeaver Community, Vikunja, OpenProject, FreeTube, Bottles, Warehouse, Authenticator, Foliate och Flatseal. Inga GNOME.org-projekt ska öppnas, ändras eller skickas in. OpenProject följs endast som eventuell webbapp eftersom den inte distribueras som Flatpak.

## Arbetsgång

1. Hämta hela aktuell svensk katalog och källmall från projektets officiella källa. Spara orörda original och dokumentera versions-/grensha.
2. Granska alla aktiva strängar mot källtext och sammanhang. Fyll i fuzzy poster; lämna obsolete poster orörda. Korrigera svenska, terminologi, platshållare, formatering och mnemonics.
3. Kör l10n-lint, svensk stavningskontroll och tillgängliga terminologi-/TM-kontroller. Kör msgfmt för PO-filer och projektspecifika valideringar när tillgängliga.
4. Skicka via projektets angivna översättningsplattform eller pull request. Kontrollera status efter inskickning.
5. Spara original, granskad fil, rapporter och inskickningsstatus under `translations/Flatpak-L10n/<Projekt>/2026-12-06/` och kopiera granskningen till GitHub `yeager/translations`.

## Prioritering och status

- [x] Flatseal — 149 aktiva strängar radgranskade; 47 strängposter ändrade; PR #917 öppen; granskningskopian arkiveras i yeager/translations.
- [ ] Warehouse — alla 417 aktiva strängar lokalt granskade och ifyllda (329 ändrade); 0 linterfel/varningar. Ej inskickad: Fyralabs Weblate kräver autentisering; inga uppgifter fanns i Secret Service. Arkiveras i yeager/translations PR #6.
- [ ] MuseScore Studio — Transifex; svenska var ca 59–60%.
- [x] PrusaSlicer — komplett ny `sv`-huvudkatalog från aktuell POT: 2 890/2 890 översatta, 0 tomma/fuzzy. wxWidgets-katalogen lämnades orörd. Lint/msgfmt/platshållare/svlang kontrollerade; PR #16399 till upstream är öppen. POT och inskickad PO verifierade oförändrade mot den granskade katalogen 2026-12-06.
- [ ] DBeaver Community — inga svenska `bundle_sv.properties` hittade.
- [x] KiCad — master-source, v9, v10 och glossary radgranskade/kompletterade och inskickade via Weblate API. Master 14 488/14 488, inga fuzzy eller tomma strängar; l10n-lint 0 fel (156 varningar), msgfmt godkänd. Arkiveras i yeager/translations PR #6.
- [ ] Element — kontrollera produktionsprojektet i Localazy.
- [ ] Krita — KDE:s svenska team/översättningsflöde.
- [x] darktable — samtliga 6 787 aktiva PO-poster granskade; 212 strängposter korrigerade och inskickade i upstream-PR #23387 (öppen). 0 fuzzy/saknade; msgfmt godkänd; l10n-lint 0 fel, 45 varningar. Arkiveras i yeager/translations PR #6.
- [x] FreeTube — samtliga 1 024 engelska nycklar har svensk motsvarighet; 15 strängar förbättrade lokalt. Fem strängar korrigerade/bekräftade i inloggat Hosted Weblate; 10 kontroller avfärdade efter granskning. Översikt visar 100 % översatt och inga felande kontroller. Arkiv i yeager/translations PR #6 uppdateras.
- [x] Bottles — GitHub-katalogens 676 aktiva poster kompletta; helgranskningen finns i sammanslagna PR #4944 (2026-11-17). Tre interpunktionsförslag inskickade och verifierade via Hosted Weblate API. API-exporten har 9 tomma och 1 fuzzy post trots 640/640 statistik; full PO-uppladdning nekad med 403 eftersom översättningen är låst. Synkavvikelsen och lokala rättelser arkiverade i PR #6.
- [ ] Vikunja — Crowdin; sex omgångar: 280 första förslag, 171 webbsträngar och fyra mobilbatcher (403 strängar) inskickade via vanliga API v2. Nio QA-fel i första mobilbatchen korrigerades; nu passerar samtliga 555 mobilförslag Crowdin QA (0 fel). Progress enligt API: 2 481/4 461 unika strängar har förslag, 1 257 är godkända; 1 980 saknar svenska i mobilfilen. Fortsatt mobilgranskning återstår.
- [ ] RawTherapee — följ befintlig svensk PR #7806; ingen dublett.
- [ ] Foliate — följ befintlig svensk PR #1667; ingen dublett.
- [ ] OpenProject — inte Flatpak; avvakta separat beslut efter ev. l10n-granskning.
- [ ] Authenticator — utesluten eftersom den officiella översättningsvägen är GNOME.org.

## Inskickningar

Flatseal: PR #917 inskickad och öppen. Vikunja: 280 förslag via vanliga Crowdin API v2; ytterligare ett testförslag skickades separat. Arkiv-PR för Flatpak-granskning: yeager/translations #6. Warehouse: komplett lokal granskning, men ännu inte uppladdad på grund av saknad inloggning. KiCad: samtliga fyra komponenter genomgångna och uppdaterade via API; masterrevision `57d63df3cde42f460eb82e54183159123ff58f89`. darktable: full svensk katalog uppdaterad i PR #23387; 212 poster ändrade efter jämförelse med aktuell upstream. Bottles: tre interpunktionsförslag inskickade/verifierade via API. Hel filuppladdning av 676 aktiva katalogposter blockerad av Weblate-lås (403); API-exporten skiljer sig från GitHub och dokumenteras i arkivet. Ingen ny upstream-PR eftersom PR #4944 redan innehåller helgranskningen. Övriga projekt: inga ändringar inskickade ännu.
