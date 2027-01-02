# F-Droid – sammanhållet svenskt webbplatsutkast

website-posts.sv.po innehåller den lokala helfilen efter de senaste granskningarna. Den har 4 890 aktiva poster utan tomma eller fuzzy-översättningar. Detta mått visar täckning i utkastet, inte att varje översättning är semantiskt godkänd.

Hela filen klarade msgfmt med varningar för befintliga huvudfält. audit.py jämför Markdown-länkmål, HTML-källor och länkmål, Liquid-referenser, variabler, fetstilsmarkörer och kodfragment. Resultatet finns i audit.json. Kontrollen fann inga avvikelser i länkmål, bildkällor eller Liquid-referenser. Kodskillnaderna gäller ett sannolikt extra punkttecken i källans .txt.-ändelse och svensk enhetsformatering. Fetstilsavvikelser omfattar även felaktig betoning i källtexten och behöver tolkas manuellt.

Svenska webbplatskomponenten var inte aktiverad vid senaste API-kontrollen. Utkastet är därför inte publicerat i Weblate.
