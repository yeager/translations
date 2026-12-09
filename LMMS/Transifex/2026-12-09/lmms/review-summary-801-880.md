# LMMS Transifex – rad 801–880

Samtliga 80 rader i `o:lmms:p:lmms:r:lmms` har radgranskats manuellt med källkodskontext för Monstro, NES, OpulenZ och Organic. Rättelser skickas till Transifex API med kontroll av befintligt mål före skrivning och exakt läsning tillbaka efteråt.

Granskningen rättar bland annat Moog-vågformernas bindestreck, `fyrkantsvåg`, NES-envelop och frekvenssvep, OpulenZ:s operatorparametrar och Organic-oscillatorns frekvensförhållande. `Envelope` har korrigerats från `kontur/kuvert` till `envelop` i verktygsterminologin.

QA: `msgfmt --check` lyckades, `l10n-lint` rapporterade 0 fel och 0 varningar, svlang rapporterade inga anglicismer eller skrivregelfel och samtliga 80 platshållarsekvenser stämmer. Hunspell-sv lexikon uppdaterades med granskade ljudtermer och kontrollerar nu hela blocket utan okända ord.
