# Luft – granskning av inaktuella svenska texter

Nio poster markerades som inaktuella i Babblebird. Vi jämförde dem med den aktuella engelska källtexten och tog bort påståenden som inte längre fanns där. Diskvarningarna och uppmaningen att skriva diskens namn uppdaterades också.

Samtliga nio sparades i Babblebird. Återläsningen i live-verified.json visar status translated utan inaktuell-markering och samma text som i granskningen.

Vi körde svlang, l10n-lint, hunspell-sv, swedish-tm, swedish-foss-terminology och msgfmt. L10n-lint gav 0 fel och 0 varningar. Fluent-parsern kontrollerade syntax och variabler. Automatiska term- och minnesträffar kräver kontextuell bedömning.
