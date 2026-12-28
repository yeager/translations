# Luft – svenska

Källkod [Lantharos/Luft](https://github.com/Lantharos/Luft), revision a5981628ad0d22f69dc07c21697a50172cb31b70.

Network Sign-In har fyra översättningar sparade och verifierade i Babblebird. Terminal har 69 manuellt översatta Fluent-poster i reviewed/. Åtta av dessa har även sparats i Babblebird. Focus har 34 lokalt granskade poster. Keystrokes, Now Playing och Visualizer har ytterligare 96 lokalt granskade poster. Övriga poster är ännu inte sparade där. Övriga områden återstår.

terminal.tsv och terminal-desktop.tsv innehåller radgranskningen. build-terminal.py bygger filerna från original/. check-fluent.py kontrollerar syntax, nycklar, variabler, termer, attribut och pluralgrenar och kör l10n-lint, msgfmt, svlang och hunspell. Swedish FOSS Terminology-matchningar finns i terminology-matches.tsv. Lufts egen svenska ordlista och stilguide används som främsta referens. Svlang kan ge utslag för korta etiketter och namn. Rapporternas gzip-filer finns i qa/terminal/ och qa/focus/. Kör check-fluent.py med terminal, focus, keystrokes, now-playing eller visualizer som argument för respektive katalog. Övriga rapporter finns i qa/ med motsvarande namn.

Originalfilerna kommer från källkoden. Kommentarerna i Fluent-filerna är kvar på engelska.

## Kompletteringar från källkoden

Tjugoen filer har kompletterats med 246 saknade poster, inklusive filer som saknade svenska helt. Två formuleringar i Meet Luft har också justerats. supplements/manifest.json kopplar arbetsfilerna till deras ursprungliga sökvägar. Övriga befintliga svenska poster har behållits och kontrollerats strukturellt. De har inte genomgått en ny fullständig språkgranskning. build-supplements.py återskapar filerna från baseline och additions. Kontrollerna finns i qa/supplements/. Kompletteringarna har ännu inte sparats i Babblebird.
