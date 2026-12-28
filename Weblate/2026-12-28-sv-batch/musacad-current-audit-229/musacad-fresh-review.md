# MusaCAD – kontroll av aktuell Weblate-export

Den äldre ögonblicksbilden innehöll 4 462 poster vars måltext var identisk med den spanska exporten. En ny hämtning visade 4 486 ändrade poster och endast två kvarvarande identiska spanska texter, ”Orto” och ”Lista:”. Båda kan också vara svenska. Orsaken till ändringarna har inte fastställts här.

Ingen av de 99 lokalt föreslagna ersättningarna i text-1 laddades upp. Förkontrollen upptäckte att måltexterna redan hade ändrats och stoppade överskrivningen.

Den nya exporten innehåller 5 867 meddelanden med ifylld översättning. Pluralformer ger 5 868 kontrollrader. msgfmt godkände PO-filen och l10n-lint rapporterade 0 fel och 156 varningar. Varningarna gäller främst skiljetecken. svlang, hunspell-sv, swedish-tm och termbanken användes för kontrollunderlag. Stavningsverktygen flaggar även CAD-kommandon, tekniska värden och platshållare.

Den strukturella kontrollen gav 17 markeringar för vinkelparenteser. Flera är CAD-frågor med översatta standardvärden snarare än HTML. Detta bevisar inte att alla berörda värden fungerar i programmet. Kontrollera kommandotolkningen och granska varningarna i sitt sammanhang. Automatiken bevisar inte fullständig språkgranskning.
