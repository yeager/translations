# Shadow – svensk katalog

PR 1825 och 1872 var sammanslagna vid kontrollen. Granskningen av master 1ea545baf9840422e212fe7db9dce46b98789d47 omfattade automatiska kontroller av 662 aktiva poster. Två ändringar skickades i https://github.com/shadow-maint/shadow/pull/1873.

Ändringarna tar bort en dubblering i faillog-hjälpen och rättar sammansättningen ENCRYPT_METHOD-värde. msgfmt och git diff --check passerade. l10n-lint, svlang, Hunspell, terminologi och översättningsminne användes som stöd. Många stavningsmarkeringar gäller tekniska namn och behöver bedömas i sammanhanget. Hela katalogen har inte granskats manuellt.

sv.po är underlaget före ändringarna och review.po innehåller förslagen.
