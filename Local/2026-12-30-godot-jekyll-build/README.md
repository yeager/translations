# Godot webbplats PR 1480 – byggkontroll

PR-huvud 81dd497041d10969de5720b7cde4d6a1cad45297 byggdes lokalt med Ruby 3.3 och Jekyll 4.4.1 enligt projektets låsta beroenden. Bygget avslutades med kod 0 och skapade sv/index.html. Kontroll av HTML bekräftade lang="sv", svensk metabeskrivning och navigeringens Funktioner, Spelgalleri, Gemenskap, Hämta och Dokumentation med länkmål.

Bygget kördes med ett tillfälligt Jekyll-tillägg som utelämnade kopiering av statiska filer. Projektets efterföljande minifiering var avstängd eftersom minify saknades. Ett försök med statisk kopiering nådde diskkvoten. Visuell webbläsarkontroll återstår. Inga ändringar gjordes i PR:n.
