# Easy Effects – svensk granskning, 2027-01-02

Fullständiga svenska PO-filer för huvudkomponenten och ändringsloggen från
[Weblate](https://hosted.weblate.org/projects/easyeffects/).

- main-candidate.po: 932 poster, 16 ändrade översättningar.
- changelog-candidate.po: 202 poster, 9 ändrade översättningar.
- changes.json visar varje ändring före och efter.
- terminology.tsv innehåller granskningens termlista.
- verification.json visar kontroll av nycklar, pluralformer och platshållare.

## Kontroller

Huvudkomponenten och ändringsloggen jämfördes radvis med engelskan. För
tvetydiga ljudreglage användes även Easy Effects källkod och dokumentation.
Båda filerna godkändes av msgfmt med endast varningar om Weblates
standardvärden i filhuvudet. l10n-lint rapporterade 0 fel och 15 respektive
8 varningar. Varningarna omfattar bland annat produktnamn, skiljetecken
och korta engelska etiketter med längre svenska motsvarigheter.

svlang kördes med skrivregler och svengelska. Hunspell med sv_SE gav
många träffar på tekniska termer och namn. swedish-tm och
swedish-foss-terminology användes för att hitta jämförelser och
terminologikandidater. Träffarna är förslag och bevisar inte fel.
Rapporterna är bifogade. Ingen automatisk massersättning gjordes.

Den separata Weblate-glossarykomponenten exporteras inte som PO och ingår
inte i dessa två filer. Liveversionerna av båda PO-komponenterna
kontrollerades för ändringar före arkivering och var oförändrade.
Filerna är färdiga för import i Weblate via webbläsaren. Import har ännu
inte bekräftats. Kontrollera liveversionen igen före import och välj att
uppdatera befintliga översättningar med filens innehåll. Undvik att
skriva över nyare ändringar.

## Filer

Källfilerna main.po och changelog.po är oförändrade exportkopior.
Kandidatfilerna innehåller hela katalogerna. Skripten dokumenterar
framställning och kontroll. Rapporter från svlang, hunspell, TM,
terminologi och l10n-lint finns per komponent.
