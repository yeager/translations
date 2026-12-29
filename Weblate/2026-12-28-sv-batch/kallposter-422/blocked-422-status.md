# Källpostavstämning för blockerade komponenter

De engelska källposterna hämtades direkt från Weblate API den 29 december. Hämtningen väntade minst tre sekunder mellan sidorna. Snapshot finns i blocked-units-422.tar.gz och hämtaren i fetch_blocked_units_422.py.

| Komponent | Aktuella källposter | Resultat |
|---|---:|---|
| Abstract Play gameslib-results | 800 | Samtliga matchar lokalt utkast |
| darktable UI | 6810 | Samtliga matchar lokalt utkast |
| HelixScreen | 7757 | 7756 översättningsbara texter matchar. locale är språkmetadata |
| LibreGet | 4646 | Samtliga matchar det nya utkastet från granskning 421 |
| Meadowboard web | 2323 | Samtliga matchar lokalt utkast |
| OpenHangar | 4050 | Samtliga matchar lokalt utkast |
| Pokémon Studio | 2041 | En källtext ändrad och två saknade i det tidigare utkastet. Alla tre rättade i pokemon-sv-weblate-422.json |
| Rotorflight Configurator | 2105 | 2099 icke-tomma källtexter matchar. Sex har tom källtext |
| YumaPlayer | 2548 | Android-resurser avstämda per namn och pluralform. Ett XML-utkast med 2548 resurser skapades |

För YumaPlayer motsvarar flera av PO-utkastets rader olika pluralformer av samma Android-resurs. Androids escape-sekvenser normaliserades. Två texter med problem i escape-sekvenser korrigerades. Alla formatplatshållare jämfördes och XML-filen kunde läsas tillbaka. Android-kompilering och fullständig språklig granskning återstår.

För Pokémon Studio och YumaPlayer kördes msgfmt på ändringsunderlagen, svlang, hunspell-sv, l10n-lint, terminologibank och svenska översättningsminnen. För Pokémon Studio kontrollerades även hela PO-filens format. Förslagen är fortfarande utkast i övrigt.

Den första automatiska PO-jämförelsen behandlar YumaPlayers plural- och escape-representationer som textskillnader. Därför används resursnamn och pluralformer i align_yumaplayer_live_422.py för XML-underlaget. De 66 nyare Pokémon-nycklarna hör inte till Weblates nuvarande källa.

Inga språk aktiverades eller översättningar importerades under denna kontroll. Tidigare HTTP 403 vid aktivering kvarstår som hinder. Äldre utkast med avvikande källtext ska inte användas för import.
