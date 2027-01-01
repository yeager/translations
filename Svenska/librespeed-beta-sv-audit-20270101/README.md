# LibreSpeed – svensk granskning av 7.0.0-beta

Upstream vid 34f862aae7120969ff8e5a168e16747c1fa36d7c innehåller redan svenska kataloger. Den äldre PR 860 riktades mot master. Uppföljningen [PR 926](https://github.com/librespeed/speedtest/pull/926) riktas mot betagrenen och ändrar endast svensk text. Commit f7357c48e89ce14f918b8bd4488519d1e8aaf6cd.

Granskningen omfattade 50 nycklar för modern och 194 för Better. Uppladdning och nedladdning har fått enhetliga benämningar. Formuleringar för användaragent, internetleverantör, telemetri, misslyckade förfrågningar och förfluten tid har förtydligats.

JSON, nycklar, platshållare, msgfmt och git diff --check kontrollerades. l10n-lint gav 0 fel och 6 varningar, huvudsakligen gemener i listfragment och interpunktion. Svlang, hunspell-sv, svensk FOSS-terminologi och svenska översättningsminnen användes som stöd. Träffarna är förslag och omfattar även namn och facktermer. Ingen ny webbläsarkörning gjordes för dessa textändringar.
