# LMMS — radgranskning 811–860

Granskade alla 50 rader mot svensk måltext, aktuell källtext, plugin-kontext, officiell LMMS-handbok och lokala språkresurser. Ändrade 40 måltexter och behöll 10 efter kontroll.

Viktiga korrigeringar: Monstros slumpvågor fick begripliga vågformsnamn; NEScalines aktiverings-, envelope- och sweep-etiketter samordnades och `coarse detune` uttrycks som grov tonhöjdsjustering; kanal 4:s kvantisering formuleras som en frekvensåtgärd; OpulenZ skiljer nu mellan anslagstid, avklingningstid, hållnivå och släpptid. `Feedback` blev återkoppling, och KSR beskriver den tonhöjdsberoende konturhastigheten.

QA: l10n-lint 0 fel/0 varningar; msgfmt godkände både ändrings-PO (40 meddelanden) och full katalog (3 048); svlang hittade inga anglicismer eller skrivregelfel; alla 40 ändrade mål fick 10/10 i individuell naturlighetskontroll; platshållarkontrollen fann 0 avvikelser. Hunspell-kandidaterna granskades manuellt som tekniska termer/sammansättningar. Den tillgängliga TMX:en gav 0 exakta träffar; termbanken innehöll 49 jämförelseposter, vilka inte kopierades utan källkontext.

Ett försök att markera alla 50 rader som granskade avvisades av Transifex API med HTTP 403 (permission_denied); fullständig API-avläsning visar att alla 50 måltexter är exakta men granskarflaggorna förblir false. Den manuella granskningen dokumenteras därför separat från plattformens granskarstatus. Se `main-rows-811-860-review-ledger.json`, `main-rows-811-860-source-review.md` och `main-rows-811-860-tool-checks.json`.
