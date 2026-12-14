import json
import pathlib
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter

OUT = pathlib.Path(__file__).parent
TOKEN = next(line.split('=', 1)[1].strip().strip('"\'') for line in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
BASE = 'https://rest.api.transifex.com'
HEADERS = {'Authorization': 'Bearer ' + TOKEN, 'Accept': 'application/vnd.api+json', 'Content-Type': 'application/vnd.api+json'}


def get(url):
    with urllib.request.urlopen(urllib.request.Request(url, headers=HEADERS), timeout=60) as response:
        return json.load(response)


def patch(row, strings):
    payload = {'data': {'type': 'resource_translations', 'id': row['translation_id'], 'attributes': {'strings': strings}}}
    req = urllib.request.Request(BASE + '/resource_translations/' + row['translation_id'], data=json.dumps(payload, ensure_ascii=False).encode(), headers=HEADERS, method='PATCH')
    with urllib.request.urlopen(req, timeout=60) as response:
        written = json.load(response)['data']['attributes'].get('strings') or {}
    live = get(BASE + '/resource_translations/' + row['translation_id'])['data']['attributes']
    if written != strings or live.get('strings') != strings:
        raise RuntimeError('API readback mismatch for ' + row['translation_id'])
    return live


snapshot = json.loads((OUT / 'memories-live-fresh.json').read_text())
batch = int(sys.argv[1]) if len(sys.argv) > 1 else 1
start = (batch - 1) * 40
rows = snapshot['rows'][start:start + 40]
if not rows:
    raise RuntimeError('No rows for batch ' + str(batch))
changes = {}
notes = {}
if batch == 1:
    changes = {
        rows[3]['source_id']: {'other': 'Snabb, modern och avancerad lösning för fotohantering'},
        rows[33]['source_id']: {'other': 'Öppna administrationspanelen och kontrollera att appen Memories är rätt konfigurerad.'},
    }
    notes = {
        rows[3]['source_id']: 'Ersätter det felaktiga särskrivningsbindestrecket i fotohanterings-svit och gör produktbeskrivningen idiomatisk på svenska.',
        rows[33]['source_id']: 'Rättar den onaturliga frasen försäkra dig om och gör appens syftning tydlig.',
    }
elif batch == 2:
    changes = {
        rows[0]['source_id']: {'other': 'Om du precis har installerat Memories bör du först besöka administrationspanelen.'},
        rows[29]['source_id']: {'other': 'Du måste aktivera ”Markera person i förhandsgranskning” för att använda den här funktionen'},
        rows[30]['source_id']: {'other': 'Endast användaren ”{user}” kan uppdatera den här personen'},
    }
    notes = {
        rows[0]['source_id']: 'Lägger till hjälpverbet har och gör instruktionen idiomatisk.',
        rows[29]['source_id']: 'Följer svensk citatteckenstandard och idiomatisk demonstrativform; den citerade inställningstexten matchar den separata inställningssträngen.',
        rows[30]['source_id']: 'Följer svensk typografi runt användarplatshållaren; platshållaren och satsens betydelse bevaras.',
    }
elif batch == 3:
    changes = {
        rows[6]['source_id']: {'other': 'Kvadratiskt rutnätsläge'},
        rows[10]['source_id']: {'other': 'Visa bildägarens namn på tidslinjen'},
        rows[18]['source_id']: {'other': 'Visa metadata i bildspelet'},
        rows[19]['source_id']: {'other': 'Hoppa över bekräftelse vid borttagning i visaren'},
        rows[21]['source_id']: {'other': 'Beteende för inläsning av högupplösta bilder'},
        rows[34]['source_id']: {'other': 'Sortera mappar från äldst till nyast'},
        rows[35]['source_id']: {'other': 'Sortera album från äldst till nyast'},
        rows[38]['source_id']: {'other': 'Server för kartplattor'},
    }
    notes = {
        rows[6]['source_id']: 'Lägger till den utelämnade betydelsen mode; källan är en omkopplare i inställningarna.',
        rows[10]['source_id']: 'Återställer betydelseledet name; källan är en inställning som visar ägarens namn.',
        rows[18]['source_id']: 'Rättar prepositionen så att metadata visas i bildspelet.',
        rows[19]['source_id']: 'Gör relationen mellan bekräftelsen och borttagningen idiomatisk och tydlig.',
        rows[21]['source_id']: 'Återger hela innebörden av behavior för gruppen med tre alternativ för inläsning.',
        rows[34]['source_id']: 'Gör datumordningen äldst-först tydlig och idiomatisk.',
        rows[35]['source_id']: 'Gör datumordningen äldst-först tydlig och idiomatisk.',
        rows[38]['source_id']: 'Översätter den tekniska termen utan det oidiomatiska sammansättningsledet kartplatt-; källkontexten är serverval för kartlager.',
    }
elif batch == 4:
    changes = {
        rows[10]['source_id']: {'other': 'Albumstödet är inaktiverat eftersom appen Photos inte är tillgänglig.'},
        rows[17]['source_id']: {'other': 'Extrahering av EXIF-data'},
        rows[25]['source_id']: {'other': 'Videor (FFmpeg)'},
        rows[28]['source_id']: {'other': 'VIPS rekommenderas eftersom det stöder Ultra-HDR och ICC-profiler.'},
        rows[32]['source_id']: {'other': 'Förhandsvisningar av RAW-bilder (VIPS)'},
        rows[33]['source_id']: {'other': 'Sökväg till den medföljande VIPS-binärfilen'},
        rows[34]['source_id']: {'other': 'PHP-Imagick finns tillgängligt [{version}].'},
        rows[35]['source_id']: {'other': 'PHP-Imagick finns inte tillgängligt.'},
        rows[36]['source_id']: {'other': 'Bildredigering kommer inte att fungera korrekt.'},
    }
    notes = {
        rows[10]['source_id']: 'Förtydligar att det är albumstödet som inaktiveras och undviker tvetydigt numerus.',
        rows[17]['source_id']: 'Uttrycker EXIF-extrahering idiomatiskt och tydliggör att metadata extraheras.',
        rows[25]['source_id']: 'Korrigerar produktens officiella versalisering till FFmpeg.',
        rows[28]['source_id']: 'Gör den tekniska rekommendationen naturlig och explicit.',
        rows[32]['source_id']: 'Tar bort det onaturliga uttrycket kamerans RAW-bilder men behåller formatbetydelsen.',
        rows[33]['source_id']: 'Följer samma officiella VIPS-versalisering som intilliggande strängar.',
        rows[34]['source_id']: 'Undviker oklar genuskongruens i en teknisk statussträng.',
        rows[35]['source_id']: 'Undviker oklar genuskongruens i en teknisk statussträng.',
        rows[36]['source_id']: 'Lägger till hjälpverbet att enligt standardkonstruktionen kommer att.',
    }
elif batch == 5:
    changes = {
        rows[2]['source_id']: {'other': 'Maximal storlek på förhandsvisningar (avvägning mellan kvalitet och lagringsbehov).'},
        rows[3]['source_id']: {'other': 'Maximalt minne för att generera förhandsvisningar (MB)'},
        rows[4]['source_id']: {'other': 'Maximal filstorlek för att generera förhandsvisningar (MB)'},
        rows[8]['source_id']: {'other': 'Läs guiden för att komma igång om du precis har installerat Memories:'},
        rows[10]['source_id']: {'other': 'Om det uppstår problem eller fel kan du få hjälp via flera kanaler.'},
        rows[13]['source_id']: {'other': 'Medieindexering'},
        rows[18]['source_id']: {'other': 'Du kan manuellt göra ett nytt försök att indexera filerna som misslyckades.'},
        rows[37]['source_id']: {'other': 'Tvinga fram omindexering av alla filer:'},
    }
    notes = {
        rows[2]['source_id']: 'Korrigerar syntaxen och bevarar källans avslutande punkt.',
        rows[3]['source_id']: 'Gör etiketten tydligare och mer idiomatisk för ett inställningsfält.',
        rows[4]['source_id']: 'Gör etiketten tydligare och mer idiomatisk för ett inställningsfält.',
        rows[8]['source_id']: 'Återger getting started guide idiomatiskt och bevarar länkinledande kolon.',
        rows[10]['source_id']: 'Rättar den oidiomatiska frasen stöter på programfel och återställer källans punkt före listan.',
        rows[13]['source_id']: 'Använder det svenska sammansättningsledet medie- för Media Indexing.',
        rows[18]['source_id']: 'Gör manuell retry av misslyckad indexering idiomatisk och entydig.',
        rows[37]['source_id']: 'Gör uttrycket force re-indexing naturligare på svenska.',
    }
elif batch == 6:
    changes = {
        rows[5]['source_id']: {'other': 'HTTP/2 eller HTTP/3 rekommenderas starkt (upptäckt: {httpVer})'},
        rows[10]['source_id']: {'other': 'innodb_buffer_pool_size är inställt på {size} GiB (rekommenderad lägstanivå: {minimum} GiB).'},
        rows[11]['source_id']: {'other': 'PHP-FPM har nått gränsen pm.max_children {count} gång(er) sedan den senaste omstarten. Höj gränsen (rekommenderad lägstanivå: {minimum}).'},
        rows[8]['source_id']: {'other': 'Se dokumentationen för hur problemet löses.'},
        rows[20]['source_id']: {'other': 'Hämta planetdatabasen'},
        rows[26]['source_id']: {'other': 'Memories stöder omvänd geokodning utan internetanslutning med hjälp av OpenStreetMap-data i MySQL och Postgres.'},
        rows[32]['source_id']: {'other': 'Omkodning i realtid möjliggör adaptiv videoströmning med HLS.'},
    }
    notes = {
        rows[5]['source_id']: 'Flyttar versionsplatshållaren efter en tydlig upptäcktsmarkör för naturlig svenska.',
        rows[10]['source_id']: 'Översätter minimum recommended idiomatiskt och undviker upprepning med det oförändrade {minimum}-platshållarnamnet.',
        rows[11]['source_id']: 'Översätter minimum recommended idiomatiskt och undviker upprepning med det oförändrade {minimum}-platshållarnamnet.',
        rows[8]['source_id']: 'Tar bort den redundanta frasen information om hur och behåller den verkliga problemlösningsbetydelsen.',
        rows[20]['source_id']: 'Lägger till bestämd form eftersom knappen hämtar den planetdatabas som beskrivits i föregående text.',
        rows[26]['source_id']: 'Bevarar den viktiga innebörden offline utan att kalla lokal bearbetning för samma sak.',
        rows[32]['source_id']: 'Återger live som realtid i den tekniska videokontexten.',
    }
for index, row in enumerate(rows, start + 1):
    row['review_position'] = index
    row['target_before'] = row['target']
    row['target_after'] = changes.get(row['source_id'], row['target'])
    row['decision'] = 'change' if row['source_id'] in changes else 'keep'
    row['review_reason'] = notes.get(row['source_id'], 'Befintlig svensk text granskad mot källa, förekomster, grammatik, register, terminologi och platshållare; behålls.')
    if row['source_id'] in changes:
        # Avoid overwriting concurrent edits made after the snapshot.
        live = get(BASE + '/resource_translations/' + row['translation_id'])['data']['attributes']
        if (live.get('strings') or {}) != row['target_before']:
            raise RuntimeError('Live target changed since snapshot: ' + row['source_id'])
        if bool(live.get('reviewed')) != bool(row['reviewed']) or bool(live.get('proofread')) != bool(row['proofread']):
            raise RuntimeError('Review flags changed since snapshot: ' + row['source_id'])
        current = patch(row, row['target_after'])
        row['api_readback'] = True
        row['reviewed_after'] = current.get('reviewed')
        row['proofread_after'] = current.get('proofread')
    else:
        row['api_readback'] = False

# Check source and target placeholder sets in each reviewed row.
import re
placeholder = re.compile(r'%(?:\d+\$)?[a-zA-Z]|\{[^{}]+\}')
def tokens(value):
    return Counter(placeholder.findall(value))
for row in rows:
    for form, source in row['source'].items():
        if tokens(source) != tokens(row['target_after'].get(form, '')):
            raise RuntimeError('Placeholder mismatch at row %d form %s' % (row['review_position'], form))

result = {'project': 'Nextcloud', 'resource': 'memories', 'date': '2026-12-14', 'batch': batch, 'start_position': start + 1, 'end_position': start + len(rows), 'row_count': len(rows), 'changes': len(changes), 'review_decisions': len(rows), 'api_readbacks': sum(row['api_readback'] for row in rows), 'placeholder_mismatches': 0, 'rows': rows}
(OUT / ('memories-batch-%04d-reviewed.json' % batch)).write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
# Keep a cumulative row-level ledger for completed batches.
all_rows = {}
ledger = OUT / 'memories-reviewed.json'
if ledger.exists():
    all_rows.update({row['source_id']: row for row in json.loads(ledger.read_text()).get('rows', [])})
all_rows.update({row['source_id']: row for row in rows})
ordered = sorted(all_rows.values(), key=lambda row: row['review_position'])
ledger.write_text(json.dumps({'project': 'Nextcloud', 'resource': 'memories', 'date': '2026-12-14', 'row_count': len(ordered), 'rows': ordered}, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({key: result[key] for key in ('batch', 'start_position', 'end_position', 'row_count', 'changes', 'api_readbacks', 'placeholder_mismatches')}, ensure_ascii=False))
