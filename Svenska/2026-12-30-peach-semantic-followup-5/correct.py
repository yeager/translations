from pathlib import Path
import json
p=Path(__file__).parent
rows=json.loads((p/'inputs/delta.json').read_text())
en=json.loads((p.parent / 'peach-consolidated-review/sources/dev/en.json').read_text())
sv=json.loads((p.parent / 'peach-consolidated-review/sources/dev/sv.json').read_text())
def get(obj,key):
 for part in key.split('.'):obj=obj[part]
 return obj
texts={
'render_star_history.description':"Skapa ljusa och mörka diagram över det sammanlagda antalet stjärnor till README utifrån GitHubs dagliga stjärnhistorik.",
'issue_intake.description':"Kontrollera mallarna för externa ärenden så att ärenden som lämnas via CLI eller API hanteras som de som lämnas via webbmallarna. Skriver ut keep, close, type <type>, reopen <type> eller nod-ID:n för informationskommentarer som ska minimeras. Ändringarna på GitHub görs av .github/workflows/issue-intake.yml.",
'update_compat.description':"Kontroll före utgåvan. Kan varje fristående paket som fortfarande stöds installera den här utgåvan med sin egen uppdateringskod? Om en äldre version misslyckas blockeras utgåvan (ADR-0120).",
'sign_release.description':"Skriv Ed25519-signaturer för utgåvans `SHA256SUMS.txt` i utgåvekatalogen och kontrollera dem med klientens verifieringskod (ADR-0137). Privata nycklar läses från standardinmatningen, en per rad.",
'generate_javdb_genres.description':"Skapa en mappning från JavDB:s genre-ID:n till originalorden på detaljsidorna med hjälp av ögonblicksbilder av detaljsidor och data från det anonyma API:et för samma videor. Indata är JSON Lines, en video per rad med `type`, `api` och `html`.",
'write_reporting_config.description':"Skriv de offentliga Sentry-DSN:erna från byggmiljön till `sentry.json` i paketets rot. Windows- och macOS-paketeringen använder samma fil. Utgåvebyggen använder `--require` och misslyckas om en DSN saknas, har fel format eller båda pekar på samma Sentry-projekt.",
'repair_company_profile_landing.description':"""Efterhandsrätta slutsatser utan kodbaserade kriterier i omgångar med företagsprofiler (ADR-0052, första regeln).

När företagsprofiler skrivs godtas bara de generella kriterierna i `company_profiles`. Skriptet kör kriterierna på nytt mot den ursprungliga sidcachen som registrerats i hämtningsmanifestet. Det anpassar sedan det som den angivna omgången skrev efter kriterierna.

- Företagsprofilfält som ger samma värde vid den nya körningen förblir observerade. Källtexten ersätts med meningen från den nya körningen. Värden som inte kan återskapas nedgraderas till `candidate`. Orsaken registreras och värdena undantas från visningen i väntan på manuell granskning.
- Alias och länkar. Hämtaren skapar inga företagsalias eller länkar. Därför tas allt som omgången skrev bort, och ursprungsvärdena registreras i kvittot.

Som standard listas bara planen med databasen öppnad för läsning. `--apply` kräver också `--backup`.

    repair_company_profile_landing.py --batch auto:company-profile@20261007-company         --plan <review-dir>/company-profile-observed-plan.json --output <receipt.json>
""",
'adopt_dependency_bump.badCoAuthor':"--co-author måste ha formen Tool (Model Version) <vendor noreply>, till exempel {{example}}",
'release_due.description':"""Fråga en gång när en session avslutas om det är dags att släppa nästa version. Om det inte är dags ska inget sägas.

Själva kriteriet finns i `changelog.due()`. Skriptet avgör bara när frågan ska ställas, till vem och hur ofta. Det körs när en session avslutas eftersom tidpunkten för en utgåva saknar automatisk utlösare. Den hör varken till en enskild incheckning eller till en integration och beror helt på att någon kommer ihåg att räkna posterna i ändringsloggen. Utdata från `integrate` innehåller redan samma bedömning, men bara när en gren råkar integreras. Dagarna utan integration är just då det är lättast att glömma.

Fyra villkor gör först att skriptet förblir tyst. Om något av dem stoppar frågan avslutas körningen utan meddelande.

1. **Utanför huvudarbetskopian**. Arbetare i isolerade arbetsträd gör inga utgåvor. En påminnelse till dem når fel person.
2. **Utanför master**. Utgåvor görs bara från huvudgrenen. En påminnelse på en annan gren går inte att agera på.
3. **Orena arbetsfiler**. Ingen utgåva kan göras just nu. Fråga igen när nästa session avslutas, efter att den här omgångens ändringar har integrerats.
4. **Redan frågat om denna version**. Frågan knyts till masters SHA och ställs bara en gång per SHA. När master går vidare har nya ändringar samlats, och då är det rimligt att fråga igen.

Användning. `--hook-event` är för Claude och Codex Stop-hooks. För en manuell kontroll används formen utan argument.

    python scripts/release_due.py                  # skriv ut bedömningen, endast läsning, ändra inte markeringen
    python scripts/release_due.py --hook-event     # läs hook-JSON från stdin, svara med systemMessage
"""
}
from reflow import reflow
existing={(r['component'],r['key']) for r in rows}
changes=[]
for key,after in texts.items():
 assert ('dev',key) not in existing,key
 source,before=get(en,key),get(sv,key)
 if key in ['repair_company_profile_landing.description','release_due.description']:after=reflow(source,after)
 rows.append(dict(component='dev',key=key,source_english=source,before=before,after=after))
 changes.append(dict(component='dev',key=key,source=source,before=before,after=after))
(p/'inputs/delta.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
