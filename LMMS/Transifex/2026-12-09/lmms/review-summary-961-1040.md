# LMMS Transifex – rad 961–1040

Samtliga 80 rader i `o:lmms:p:lmms:r:lmms` har radgranskats manuellt med kontext från SoundFont-spelaren, SID, SlewDistortion, SlicerT, Song och stereomatrismodellen. 15 korrigeringar sparades via Transifex API; varje uppdatering verifierades genom direkt återläsning. `Split` var redan korrekt översatt och behövde inte ändras.

Granskningen preciserade SlewDistortions signalförskjutning, kurvformning, krossningsgrad, attack-/utklingningstid, dynamiska ändringshastighet, borttagning av likspänningsförskjutning samt mixnivå. Övriga SoundFont-, SID-, SlicerT-, låt- och kanaltexter behölls där de var korrekta.

QA: `msgfmt --check` lyckades; `l10n-lint` rapporterade 0 fel och 0 varningar. svlang hittade inga anglicismer eller skrivregelfel. Hunspell-sv okända ord var huvudsakligen godkända facktermer/produktnamn (bland annat Chorus och Tanh); lexikonändring behövdes inte. Transifex markerar inte dessa som reviewer-verifierade eftersom kontot saknar granskar-roll för projektet.
