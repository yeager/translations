# GNOME Orca — lintundantag 2026-11-30

l10n-lint --language sv gav 0 fel och 9 varningar. Varje varning bedömdes i sitt sammanhang:

- Tre pluralvarningar för %d form, Leaving %d blockquote och %d space: de svenska formerna formulär, blockcitat och blanksteg är oförändrade i plural; samma text för båda svenska pluralformerna är korrekt.
- Konsistensvarningen om %d kolumner: en Orca-sträng börjar avsiktligt med ett blanksteg i både källtext och översättning eftersom den fogas samman med föregående text. De fristående formuleringarna använder %d kolumner utan inledande blanksteg.
- Varningen om blanksteg runt kolon gäller Orcas fonetiska alfabetsträng (a : adam, ...). Kolonens inramning och den svenska bokstavslistan är avsiktlig textstruktur.
- Punktvarningarna för Akkadian, U.S. och Ancient languages, U.S. beror på den engelska förkortningens avslutande punkt. Svenskan använder korrekt landsnamnet USA utan punkt.
- Längdvarningar gäller naturliga, kontextanpassade svenska motsvarigheter. Identiska käll-/målsträngar är avsiktliga namn på tangenter, typsnittsstilar eller tekniska värden.

hunspell -d sv_SE -l kördes mot alla översättningar. Den fullständiga listan med 245 okända ordtoken finns i hunspell-unknown-2026-11-30.txt; den består huvudsakligen av språk- och skriftsystemnamn, tangentnamn, Orca-/AT-SPI-/MathCAT-termer, kodvärden, filnamn, formatfragment och svenska tekniska sammansättningar. Exempel: AT-SPI-cachen, Ikonpanel, Modifierartangenter, Röstuppsättningar, Standardteckenformat, NABCC, bopomofo, Caps, Control, Escape, Insert, --replace, debug-YYYY-MM-DD-HH:MM:SS.out samt fonetiska bokstavsnamn.
