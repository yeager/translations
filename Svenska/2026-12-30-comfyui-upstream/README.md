# ComfyUI – sammanslagning med upstream och svensk katalog

PR 17064 uppdaterades med upstream-revision 498488625890f5ca49d122d58970c31519ca53e0 genom en konfliktfri sammanslagning. Sammanslagningscommitten är 8a136c4c471b60be991739b7bf34484b248c84df. Uppföljningen 1e4a32047efbe1766515de863603c3c2ec4f0398 skyddar bokstavliga specialtecken i åtta svenska nodtips.

Alla fyra svenska filer återlästes byte för byte från PR-grenen. Huvudkatalog, inställningar och kommandon har samma nycklar som engelskan. För nodeDefs återstår 1 082 av 13 804 källnycklar utan svensk motsvarighet. 240 gamla extranycklar togs bort ur nodeDefs och motsvarande gamla extranycklar ur övriga filer. Null-värden behölls där engelskan har null.

Nya nodvärden hämtades från identiska källtexter i samma fälttyp där den tidigare översättningen var entydig, från granskade etiketter eller från källans null-värden. changes.json redovisar metoderna. Återanvändning kräver fortfarande kontextuell språkgranskning.

Msgfmt och l10n-lint gav 0 fel och varningar för de 1 265 kontrollerade textvärdena. Svlang, Hunspell, svensk FOSS-terminologi och svenska översättningsminnen användes som stöd. Åtta literaländringar kontrollerades separat med Vue I18n och gav oförändrad visad text. Vue-kompilatorn rapporterade nu 0 fel i de fyra svenska katalogerna, jämfört med 40 diagnostikmeddelanden i tidigare nodeDefs.

Ingen fullständig applikationsbyggnad eller UI-testning genomfördes. PR är öppen och GitHub rapporterar den som sammanslagningsbar men blockerad för sammanslagning.
