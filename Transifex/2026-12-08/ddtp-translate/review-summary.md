# DDTP Translate, svensk granskning

- Granskade rad för rad: 257
- Förbättrade översättningar: 71
- Transifex API: text återläst och granskningsflagga verifierad för 257/257.
- Platsmarkörer verifierade för samtliga strängar.
- `svlang svengelska`: en varning om teknisk variabel (`reviews`) och en om platshållaren `{items}`; falsklarm.
- `svlang skrivregler`: inga skrivregelfel hittades.
- Hunspell-träffar avser produktnamn, filformat, variabelnamn, Debian-termer och tekniska flaggor; inga missade svenska stavfel noterades.

## Ändringar

- Rad 3: `Granskningar: {done}/{needed} (inväntar granskning)` → `Granskningar: {done}/{needed} (väntar på granskning)` (Reviews: {done}/{needed} (awaiting review))
- Rad 17: `Aktivera händelseloggning för att spåra applikationsaktivitet.` → `Aktivera händelseloggning för att följa programmets aktivitet.` (Enable event logging to track application activity.)
- Rad 21: `Automatisk lint före inlämning` → `Kontrollera automatiskt före inskickning` (Auto-lint before submit)
- Rad 22: `Automatisk övergång till nästa paket efter inlämning` → `Gå automatiskt vidare till nästa paket efter inskickning` (Auto-advance to next package after submit)
- Rad 23: `Cache-TTL (timmar)` → `Cachelivslängd (timmar)` (Cache TTL (hours))
- Rad 25: `Sorteringsordning som standard för paketlistan.` → `Standardsortering för paketlistan.` (Default sort order for the package list.)
- Rad 26: `Sorteringsläge som standard` → `Standardsortering` (Default sort mode)
- Rad 30: `Hämta DDTSS-status vid inläsning` → `Hämta DDTSS-statusar vid start` (Fetch DDTSS statuses on load)
- Rad 33: `Översätt DDTP` → `DDTP Translate` (DDTP Translate)
- Rad 42: `🟢 Granskad OK` → `🟢 Granskad och godkänd` (🟢 Reviewed OK)
- Rad 44: `Växla värmekarta` → `Visa eller dölj värmekartan` (Toggle heatmap view)
- Rad 45: `Visa kö` → `Visa kön` (Show Queue)
- Rad 47: `Linta översättning` → `Kontrollera översättningen` (Lint translation)
- Rad 53: `Lägg till i kö` → `Lägg till i kön` (Add to Queue)
- Rad 54: `Linta översättning` → `Kontrollera översättningen` (Lint Translation)
- Rad 57: `Töm kö` → `Töm kön` (Clear queue)
- Rad 69: `Lägg till denna översättning till sändningskön` → `Lägg till översättningen i kön` (Add this translation to the send queue)
- Rad 70: `Redo` → `Klar` (Ready)
- Rad 72: `Uppdatera väntar på granskning` → `Uppdatera väntande granskningar` (Refresh pending reviews)
- Rad 77: `Ursprunglig` → `Originaltext` (Original)
- Rad 79: `Konfigurera autentiseringsuppgifter för DDTSS, visningsalternativ och arbetsflöde.` → `Konfigurera inloggningsuppgifter för DDTSS, visningsalternativ och arbetsflöde.` (Configure DDTSS credentials, display options, and workflow.)
- Rad 81: `{untranslated} icke-översatta | {queue} i kö | {sent} inlämnade` → `{untranslated} oöversatta | {queue} i kön | {sent} inskickade` ({untranslated} untranslated | {queue} in queue | {sent} submitted)
- Rad 90: `Hämtar ner paketdata…` → `Laddar ned paketdata…` (Downloading package data…)
- Rad 92: `Misslyckades med att ansluta till DDTP-servrarna. Kontrollera din internetanslutning och försök igen.` → `Det gick inte att ansluta till DDTP-servrarna. Kontrollera internetanslutningen och försök igen.` (Could not connect to DDTP servers. Check your internet connection and try again.)
- Rad 93: `Misslyckades med att läsa in paketen: {error}` → `Det gick inte att läsa in paketen: {error}` (Failed to load packages: {error})
- Rad 94: `Hämtning av DDTSS-status misslyckades: {e}` → `Det gick inte att hämta DDTSS-status: {e}` (DDTSS status fetch failed: {e})
- Rad 99: `Granskad OK ✅` → `Granskad och godkänd ✅` (Reviewed OK ✅)
- Rad 107: `granskad OK` → `granskad och godkänd` (reviewed OK)
- Rad 117: `Misslyckades med att klistra in från urklipp` → `Det gick inte att klistra in från urklipp` (Failed to paste from clipboard)
- Rad 125: `Översättning översteg tidsgräns` → `Översättningen överskred tidsgränsen` (Translation timed out)
- Rad 128: `Inskickad!` → `Skickades in!` (Sent successfully!)
- Rad 135: `Lade till {pkg} till kön ({n} totalt)` → `Lade till {pkg} i kön ({n} totalt)` (Added {pkg} to queue ({n} total))
- Rad 137: `Sändningskö` → `Inskickningskö` (Send Queue)
- Rad 138: `Sortera kö` → `Sortera kön` (Sort queue)
- Rad 140: `{n} skickade ✅` → `{n} inskickade ✅` ({n} sent ✅)
- Rad 143: `Töm inskickade ✅` → `Ta bort inskickade ✅` (Clear sent ✅)
- Rad 144: `Töm allt` → `Rensa allt` (Clear all)
- Rad 147: `Ta bort från kö` → `Ta bort från kön` (Remove from queue)
- Rad 148: `Hämtar väntande granskningar...` → `Hämtar väntande granskningar…` (Fetching pending reviews…)
- Rad 150: `%(time)s — %(count)d väntar på granskning` → `%(time)s — %(count)d väntande granskningar` (%(time)s — %(count)d pending reviews)
- Rad 169: `Detta kommer att godkänna alla väntande översättningar som de är. Detta kan inte ångras.` → `Alla väntande översättningar godkänns som de är. Detta går inte att ångra.` (This will accept all pending translations as-is. This cannot be undone.)
- Rad 174: `Översättning för "{pkg}" godkänd med ändringar (granskning börjar om).` → `Översättningen av ”{pkg}” godkändes med ändringar (granskningen startas om).` (Translation for "{pkg}" accepted with changes (review restarted).)
- Rad 180: `Misslyckades med att hämta statistik: {e}` → `Det gick inte att hämta statistiken: {e}` (Failed to fetch statistics: {e})
- Rad 181: `Språk: {lang} ({code})

Aktiva översättningar: {active}
Tidigare översatta: {prev}
Totalt antal översättningar (samtliga): {total}

Aktiva paket i Debian: {active_pkgs}
Totalt antal paket: {total_pkgs}

Fullbordande: {pct:.1f}% of aktiva paket` → `Språk: {lang} ({code})

Aktiva översättningar: {active}
Tidigare översatta: {prev}
Totalt antal översättningar (genom tiderna): {total}

Aktiva paket i Debian: {active_pkgs}
Totalt antal paket: {total_pkgs}

Andel färdiga aktiva paket: {pct:.1f}%` (Language: {lang} ({code})

Active translations: {active}
Previously translated: {prev}
Total translations (all time): {total}

Active packages in Debian: {active_pkgs}
Total packages: {total_pkgs}

Completion: {pct:.1f}% of active packages)
- Rad 185: `Översättningen är tom — inget att linta` → `Översättningen är tom — inget att kontrollera` (Translation is empty — nothing to lint)
- Rad 189: `Lint-fel: {e}` → `Fel vid kontroll av översättningen: {e}` (Lint error: {e})
- Rad 190: `Lint: Inga problem hittades ✓` → `Kontroll: Inga problem hittades ✓` (Lint: No issues found ✓)
- Rad 191: `Översättningen klarade alla lint-kontroller.` → `Översättningen klarade alla automatiska kontroller.` (The translation passed all lint checks.)
- Rad 192: `Lint: Godkänt med anmärkningar` → `Kontroll: Godkänd med anmärkningar` (Lint: Passed with notes)
- Rad 193: `Lint: Problem hittades` → `Kontroll: Problem hittades` (Lint: Issues found)
- Rad 203: `Färdig! {sent} skickade, {errors} fel av totalt {total}` → `Klart! {sent} inskickade, {errors} fel av {total}` (Done! {sent} sent, {errors} errors out of {total})
- Rad 207: `{n} översättning(ar) i kö ännu inte inskickade` → `{n} översättningar i kön har inte skickats in` ({n} translation(s) in queue not yet submitted)
- Rad 208: `{n} översättning(ar) ändrade men ligger inte i kön` → `{n} ändrade översättningar har inte lagts till i kön` ({n} translation(s) modified but not added to queue)
- Rad 209: `Avsluta Översätt DDTP?` → `Avsluta DDTP Translate?` (Quit DDTP Translate?)
- Rad 212: `Inga paket lästes in att exportera` → `Inga paket har lästs in för export` (No packages loaded to export)
- Rad 218: `Regex-filter` → `Reguljärt uttryck som filter` (Regex filter)
- Rad 219: `Matchar: {x} av {y} paket` → `Matchande paket: {x} av {y}` (Matching: {x} of {y} packages)
- Rad 224: `Importera granskning — {n} översättningar` → `Importgranskning — {n} översättningar` (Import Review — {n} translations)
- Rad 227: `l10n-lint är inte installerat — hoppar över lint-kontroller` → `l10n-lint är inte installerat — hoppar över kontrollerna` (l10n-lint not installed — skipping lint checks)
- Rad 230: `Lint OK ✅` → `Kontroll utan anmärkning ✅` (Lint OK ✅)
- Rad 231: `Lint-problem ⚠️` → `Kontrollproblem ⚠️` (Lint issues ⚠️)
- Rad 232: `Importerade {added} nya, {updated} uppdaterade — {total} i kö` → `Importerade {added} nya och {updated} uppdaterade översättningar — {total} i kön` (Imported {added} new, {updated} updated — {total} in queue)
- Rad 233: `Välkommen till Översätt DDTP` → `Välkommen till DDTP Translate` (Welcome to DDTP Translate)
- Rad 234: `Denna app hjälper dig att översätta Debian-paketbeskrivningar genom Debian Description Translation Project (DDTP).

DDTSS (Debian Description Translation Server) är ett webbaserat system där volontärer översätter korta och långa beskrivningar av alla Debian-paket. Översättningarna granskas av kollegor innan de inkluderas.

Så här fungerar det:
1. Skapa ett gratis konto på ddtp.debian.org
2. Välj ditt språk och bläddra bland oöversatta paket
3. Skriv din översättning i redigeraren
4. Skicka in – din översättning hamnar i granskningskön
5. Andra översättare granskar och godkänner

För att komma igång behöver du ett DDTSS-konto. Klicka på ”Registrera” nedan för att skapa ett, eller ”Kom igång” om du redan har ett konto.` → `Appen hjälper dig att översätta Debian-paketbeskrivningar via Debian Description Translation Project (DDTP).

DDTSS (Debian Description Translation Server) är ett webbaserat system där volontärer översätter de korta och långa beskrivningarna av alla Debianpaket. Andra översättare granskar översättningarna innan de tas med.

Så här fungerar det:
1. Skapa ett kostnadsfritt konto på ddtp.debian.org
2. Välj språk och bläddra bland oöversatta paket
3. Skriv översättningen i redigeraren
4. Skicka in den – översättningen hamnar då i granskningskön
5. Andra översättare granskar och godkänner den

Du behöver ett DDTSS-konto för att komma igång. Klicka på ”Registrera” nedan för att skapa ett konto, eller på ”Kom igång” om du redan har ett.` (This app helps you translate Debian package descriptions through the Debian Description Translation Project (DDTP).

DDTSS (Debian Description Translation Server) is a web-based system where volunteers translate the short and long descriptions of all Debian packages. Translations are peer-reviewed before inclusion.

How it works:
1. Create a free account at ddtp.debian.org
2. Select your language and browse untranslated packages
3. Write your translation in the editor
4. Submit — your translation enters the review queue
5. Other translators review and approve

To get started, you need a DDTSS account. Click "Register" below to create one, or "Get Started" if you already have an account.)
- Rad 237: `Inloggnings krävs` → `Inloggning krävs` (Login Required)
- Rad 240: `DDTSS-inloggning` → `Inloggning till DDTSS` (DDTSS Login)
- Rad 243: `Inloggningsuppgifter sparades` → `Inloggningsuppgifterna har sparats` (Credentials saved)
- Rad 247: `Genvägar` → `Kortkommandon` (Shortcuts)
- Rad 249: `Lägg till i kö` → `Lägg till i kön` (Add to queue)
- Rad 254: `Fokusera sökning` → `Fokusera sökfältet` (Focus search)
- Rad 255: `Applikation` → `Program` (Application)
