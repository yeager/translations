# PyPI Warehouse – terminologiuppföljning

Åtta etiketter rättades, bland annat ”Teams”, ”Permissions” och datumfält. Källmallarna kontrollerades för datum- och bekräftelseetiketterna. Hela PO-filen skickades och alla åtta värden verifierades i Weblates export.

Term-audit.py jämför korta källtexter med den installerade svenska FOSS-termbanken. Den fann 34 möjliga skillnader med konfidens minst 0,99. Dessa är kandidater för kontextbedömning. Exempelvis är ”Wheel” ett Python-format och ska inte översättas med ”hjul”.

Msgfmt, l10n-lint, svlang, Hunspell, svensk FOSS-terminologi, översättningsminne och Gitleaks kördes. Lint gav inga fel eller varningar i de ändrade posterna.
