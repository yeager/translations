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
ledger = OUT / 'memories-reviewed.json'
known_rows = json.loads(ledger.read_text()).get('rows', []) if ledger.exists() else []
known_ids = {row['source_id'] for row in known_rows}
by_id = {row['source_id']: row for row in snapshot['rows']}
plan_path = OUT / ('memories-batch-%04d-plan.json' % batch)
if plan_path.exists():
    planned_ids = json.loads(plan_path.read_text())['source_ids']
    missing = [sid for sid in planned_ids if sid not in by_id]
    if missing:
        raise RuntimeError('Planned source IDs absent from fresh snapshot: ' + ', '.join(missing))
    rows = [by_id[sid] for sid in planned_ids]
    start = json.loads(plan_path.read_text())['start_position'] - 1
else:
    rows = [row for row in snapshot['rows'] if row['source_id'] not in known_ids][:40]
    if not rows:
        raise RuntimeError('No unreviewed rows remain')
    start = len(known_rows)
    plan_path.write_text(json.dumps({'batch': batch, 'start_position': start + 1, 'source_ids': [row['source_id'] for row in rows]}, ensure_ascii=False, indent=2) + '\n')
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
elif batch == 17:
    def row_for_key(key):
        matches = [row for row in rows if row['key'] == key]
        if len(matches) != 1:
            raise RuntimeError('Expected one row for key ' + key + ', found ' + str(len(matches)))
        return matches[0]['source_id']
    changes = {
        row_for_key('Could not move {fileName}, target exists.'): {'other': 'Det gick inte att flytta {fileName} eftersom målfilen redan finns.'},
        row_for_key('Failed to remove {filename} from face.'): {'other': 'Det gick inte att ta bort {filename} från ansiktsgruppen.'},
        row_for_key('Failed to move {filename} from face.'): {'other': 'Det gick inte att flytta {filename} från ansiktsgruppen.'},
        row_for_key('This will not delete your original files.'): {'other': 'Dina originalfiler tas inte bort.'},
        row_for_key('Memories has been updated to {version}. Reload to get the new version.'): {'other': 'Memories har uppdaterats till {version}. Ladda om sidan för att använda den nya versionen.'},
    }
    notes = {
        row_for_key('Could not move {fileName}, target exists.'): 'Förtydligar att målfilen redan finns, inte att målkatalogen existerar.',
        row_for_key('Failed to remove {filename} from face.'): 'Avser att ta bort en fil från ansiktsgruppen; grupp är tydligare än från ansiktet.',
        row_for_key('Failed to move {filename} from face.'): 'Avser att flytta en fil från ansiktsgruppen; grupp är tydligare än från ansiktet.',
        row_for_key('This will not delete your original files.'): 'Gör den varaktiga uppgiften kort och naturlig på svenska.',
        row_for_key('Memories has been updated to {version}. Reload to get the new version.'): 'Återger reload som att ladda om sidan och bevarar versionsplatshållaren.',
    }
elif batch == 16:
    def row_for_key(key):
        matches = [row for row in rows if row['key'] == key]
        if len(matches) != 1:
            raise RuntimeError('Expected one row for key ' + key + ', found ' + str(len(matches)))
        return matches[0]['source_id']
    changes = {
        row_for_key('Bold'): {'other': 'Kraftfull'},
        row_for_key('Cool'): {'other': 'Sval'},
        row_for_key('Vivid Cool'): {'other': 'Livfull och sval'},
        row_for_key('Bold Cool'): {'other': 'Kraftfull och sval'},
        row_for_key('Fade'): {'other': 'Blekt'},
        row_for_key('Free'): {'other': 'Fri'},
        row_for_key('Shared by {user}'): {'other': 'Delat av {user}'},
        row_for_key('Could not copy {fileName}, target exists.'): {'other': 'Det gick inte att kopiera {fileName} eftersom målfilen redan finns.'},
    }
    notes = {
        row_for_key('Bold'): 'Bildpreseten hör ihop med Bold Warm och Bold Cool; kraftfull är samma svenska grundterm.',
        row_for_key('Cool'): 'Avser sval färgton i bildpreseten, inte låg fysisk temperatur.',
        row_for_key('Vivid Cool'): 'Återger färgtemperaturspresetet idiomatiskt och konsekvent.',
        row_for_key('Bold Cool'): 'Återger färgtemperaturspresetet idiomatiskt och konsekvent.',
        row_for_key('Fade'): 'Återger presetnamnet som en blekt bildstil, inte som en infinitiv uppmaning.',
        row_for_key('Free'): 'Fri är den etablerade etiketten för fri beskärning.',
        row_for_key('Shared by {user}'): 'Album är neutrum; platshållaren bevaras.',
        row_for_key('You can change this later in the device setup.'): 'Gör hänvisningen till enhetsinställningarna idiomatisk och följer tidigare termval.',
        row_for_key('Could not copy {fileName}, target exists.'): 'Förtydligar att målfilen redan finns, inte att målkatalogen existerar.',
    }
elif batch == 15:
    def row_for_key(key):
        matches = [row for row in rows if row['key'] == key]
        if len(matches) != 1:
            raise RuntimeError('Expected one row for key ' + key + ', found ' + str(len(matches)))
        return matches[0]['source_id']
    changes = {
        row_for_key('You are now logged in to the server!'): {'other': 'Du är nu inloggad på servern!'},
        row_for_key('Grant permissions'): {'other': 'Ge behörighet'},
        row_for_key('Choose the folders on this device to show on your timeline.'): {'other': 'Välj vilka mappar på den här enheten som ska visas i tidslinjen.'},
        row_for_key('Memories can manage media on this device.'): {'other': 'Memories kan hantera mediefiler på den här enheten.'},
        row_for_key('You can always change this in settings. Note that this does not affect automatic uploading.'): {'other': 'Du kan alltid ändra det här i inställningarna. Observera att det inte påverkar automatisk uppladdning.'},
        row_for_key('Synchronizing local files ({n} done).'): {'other': 'Synkroniserar lokala filer ({n} klara).'},
        row_for_key('This may take a while. Do not close this window.'): {'other': 'Det kan ta en stund. Stäng inte det här fönstret.'},
        row_for_key('Highlights'): {'other': 'Högdagrar'},
        row_for_key('Vibrance'): {'other': 'Lyster'},
        row_for_key('Temperature'): {'other': 'Färgtemperatur'},
    }
    notes = {
        row_for_key('You are now logged in to the server!'): 'Återställer den utelämnade uppgiften om servern.',
        row_for_key('Grant permissions'): 'Använder en naturlig svensk knappuppmaning.',
        row_for_key('Choose the folders on this device to show on your timeline.'): 'Gör mappvalet idiomatiskt och följer den etablerade formen den här enheten.',
        row_for_key('Memories can manage media on this device.'): 'Använder mediefiler konsekvent med de intilliggande behörighetstexterna.',
        row_for_key('You can always change this in settings. Note that this does not affect automatic uploading.'): 'Följer naturlig svensk deiktisk form och undviker det stela detta.',
        row_for_key('Synchronizing local files ({n} done).'): 'Återger done som klara i det löpande statusmeddelandet; platshållaren bevaras.',
        row_for_key('This may take a while. Do not close this window.'): 'Använder idiomatisk hänvisning till det aktuella fönstret.',
        row_for_key('Highlights'): 'Använder etablerad fototerm för bildens ljusaste toner.',
        row_for_key('Vibrance'): 'Följer termbankens granskade motsvarighet Lyster.',
        row_for_key('Temperature'): 'Förtydligar att reglaget avser bildens färgtemperatur.',
    }
elif batch == 14:
    def row_for_key(key):
        matches = [row for row in rows if row['key'] == key]
        if len(matches) != 1:
            raise RuntimeError('Expected one row for key ' + key + ', found ' + str(len(matches)))
        return matches[0]['source_id']
    changes = {
        row_for_key('Mobile editor controls'): {'other': 'Verktygsfält för mobilredigeraren'},
        row_for_key('Reset adjustment'): {'other': 'Återställ justeringen'},
        row_for_key('Crop ratios'): {'other': 'Beskärningsproportioner'},
        row_for_key('Flip H'): {'other': 'Vänd vågrätt'},
        row_for_key('Flip V'): {'other': 'Vänd lodrätt'},
        row_for_key('Ratio'): {'other': 'Bildförhållande'},
        row_for_key('Editor sections'): {'other': 'Avsnitt i redigeraren'},
        row_for_key('Light'): {'other': 'Ljus'},
        row_for_key('Exit picture-in-picture'): {'other': 'Avsluta bild-i-bild-läget'},
        row_for_key('Enter picture-in-picture'): {'other': 'Aktivera bild-i-bild-läget'},
    }
    notes = {
        row_for_key('Mobile editor controls'): 'Komponentkontexten är EditorMobileBar; verktygsfält beskriver funktionen tydligare än reglage.',
        row_for_key('Reset adjustment'): 'Lägger till bestämd form för den aktuella justeringen.',
        row_for_key('Crop ratios'): 'Återger de tillgängliga beskärningsformatens sidförhållanden.',
        row_for_key('Flip H'): 'Skriver ut H som vågrät vändning i stället för en oklar bokstav.',
        row_for_key('Flip V'): 'Skriver ut V som lodrät vändning i stället för en oklar bokstav.',
        row_for_key('Ratio'): 'Samordnas med den intilliggande etiketten Aspect ratio.',
        row_for_key('Editor sections'): 'Ersätter det oidiomatiska sammansatta ordet med en tydlig fras.',
        row_for_key('Light'): 'Ljus är det naturliga substantivet för bildjusteringen.',
        row_for_key('Exit picture-in-picture'): 'Gör tydligt att knappen avslutar bild-i-bild-läget.',
        row_for_key('Enter picture-in-picture'): 'Gör tydligt att knappen aktiverar bild-i-bild-läget.',
    }
elif batch == 13:
    changes = {
        rows[3]['source_id']: {'other': 'Flytta åt vänster'},
        rows[4]['source_id']: {'other': 'Flytta åt höger'},
        rows[5]['source_id']: {'other': 'Okänd plats'},
        rows[13]['source_id']: {'other': 'Uppladdningen misslyckades'},
        rows[30]['source_id']: {'other': 'Utrymmesbesparande'},
    }
    notes = {
        rows[3]['source_id']: 'Svenskt riktningsuttryck kräver prepositionen åt.',
        rows[4]['source_id']: 'Svenskt riktningsuttryck kräver prepositionen åt.',
        rows[5]['source_id']: 'Använder idiomatisk svensk kartetikett för en plats som inte identifierats.',
        rows[13]['source_id']: 'Gör felstatusen naturlig som självständig etikett.',
        rows[30]['source_id']: 'Återger egenskapen space saving idiomatiskt i menyn över sparformat.',
    }
elif batch == 12:
    changes = {
        rows[20]['source_id']: {'other': 'Ladda upp några bilder och kontrollera att tidslinjens sökväg är konfigurerad'},
        rows[21]['source_id']: {'other': 'Markera bilder som favoriter så att du enkelt hittar dem'},
        rows[23]['source_id']: {'other': 'Recognize bearbetar fortfarande dina foton'},
        rows[24]['source_id']: {'other': 'Dina vänner kommer snart att visas här. Ha tålamod'},
        rows[30]['source_id']: {'other': 'Arkivera bilder som du inte vill se på tidslinjen'},
        rows[32]['source_id']: {'other': 'Lägg till taggar på bilderna så att du enkelt hittar dem'},
        rows[37]['source_id']: {'other': 'Markera personen i förhandsvisningen'},
    }
    notes = {
        rows[20]['source_id']: 'Återger timeline path som en sökväg och tar bort den obelagda termen källmapp.',
        rows[21]['source_id']: 'Gör innebörden av att märka som favorit tydlig och naturlig.',
        rows[23]['source_id']: 'Återger pågående bildbehandling utan att lägga till en obelagd specifik metod.',
        rows[24]['source_id']: 'Bevarar den inre meningsgränsen men tar bort slutpunkt som saknas i källan.',
        rows[30]['source_id']: 'Gör den possessiva tidslinjefrasen idiomatisk.',
        rows[32]['source_id']: 'Använder den tydliga svenska frasen lägga till taggar.',
        rows[37]['source_id']: 'Lägger till bestämd form för den aktuella personen och förhandsvisningen.',
    }
elif batch == 11:
    changes = {
        rows[22]['source_id']: {'other': 'Du har inte behörighet att dela filen: {name}'},
    }
    notes = {
        rows[22]['source_id']: 'Bevarar källans kolon före filnamnet och tar bort den obefogade avslutande punkten.',
    }
elif batch == 10:
    changes = {
        rows[23]['source_id']: {'other': 'Recognize bearbetar fortfarande dina foton'},
        rows[24]['source_id']: {'other': 'Dina vänner kommer snart att visas här. Ha tålamod'},
        rows[32]['source_id']: {'other': 'Lägg till taggar på bilder så att du enkelt hittar dem'},
        rows[35]['source_id']: {'other': 'Ansikten som inte har tilldelats'},
        rows[37]['source_id']: {'other': 'Markera personen i förhandsvisningen'},
    }
    notes = {
        rows[23]['source_id']: 'Gör systemets pågående bildbehandling naturlig utan att lägga till en obelagd specifik analysmetod.',
        rows[32]['source_id']: 'Återger tag photos med den tydliga svenska frasen lägga till taggar på bilder.',
        rows[35]['source_id']: 'Gör den korta listetiketten tydlig och naturlig.',
        rows[37]['source_id']: 'Lägger till bestämd form för person och förhandsvisning i det aktuella arbetsflödet.',
    }
elif batch == 9:
    changes = {
        rows[2]['source_id']: {'other': 'Ogiltigt albumnamn. Namnet får inte innehålla några snedstreck.'},
        rows[13]['source_id']: {'one': 'Togs bort från {n} album', 'other': 'Togs bort från {n} album totalt'},
        rows[14]['source_id']: {'other': 'Det gick inte att läsa in albuminformationen för {name}:'},
        rows[15]['source_id']: {'other': 'Dela albumet'},
        rows[16]['source_id']: {'other': 'Albumets namn'},
        rows[17]['source_id']: {'other': 'Spara medarbetarna för albumet.'},
        rows[19]['source_id']: {'other': 'Det senaste datumet är äldre än det tidigaste'},
        rows[38]['source_id']: {'other': 'Ta bort platsen'},
        rows[39]['source_id']: {'other': 'Sök efter en plats eller ett landmärke'},
    }
    notes = {
        rows[2]['source_id']: 'Gör listan över otillåtna tecken uttrycklig och grammatisk.',
        rows[13]['source_id']: 'Skiljer antal-albumens pluraltext från singular utan att hitta på den felaktiga böjningen albumer.',
        rows[14]['source_id']: 'Gör albuminfo idiomatiskt, placerar namnplatshållaren före kolon och bevarar källans kolon som inledning till felorsak.',
        rows[15]['source_id']: 'Lägger till bestämd form eftersom det gäller det aktuella albumet.',
        rows[16]['source_id']: 'Gör etiketten naturligare som fältetikett.',
        rows[17]['source_id']: 'Tydliggör att albumets medarbetare sparas.',
        rows[19]['source_id']: 'Tar bort upprepning och följer källans interpunktion utan avslutande punkt.',
        rows[38]['source_id']: 'Källan avser att ta bort själva platsuppgiften ur metadata; platsdata var otydligt.',
        rows[39]['source_id']: 'Lägger till artikel och gör sökfältets alternativ idiomatiska.',
    }
elif batch == 8:
    changes = {
        rows[19]['source_id']: {'other': 'Det gick inte att kopiera länken till urklipp'},
        rows[0]['source_id']: {'other': 'Ladda alltid in bilder i hög upplösning (rekommenderas inte för HEIC/TIFF)'},
        rows[1]['source_id']: {'other': 'Standardbeteende för automatisk videouppspelning i fotovisaren.'},
        rows[2]['source_id']: {'other': 'Användare kan åsidosätta den här inställningen om det inte har förbjudits.'},
        rows[5]['source_id']: {'other': 'Tillåt inte automatisk videouppspelning'},
        rows[7]['source_id']: {'other': 'Delat'},
                rows[20]['source_id']: {'other': 'Lägg till personer eller grupper som kan redigera albumet'},
        rows[22]['source_id']: {'other': 'Sök efter personer eller grupper'},
        rows[24]['source_id']: {'other': 'Inga medarbetare tillgängliga'},
        rows[28]['source_id']: {'other': 'Kopiera den offentliga länken'},
        rows[30]['source_id']: {'other': 'Dela via en offentlig länk'},
        rows[33]['source_id']: {'other': 'Redigera albumets uppgifter'},
        rows[36]['source_id']: {'other': 'Ta bort albumet'},
        rows[37]['source_id']: {'other': 'Lämna albumet'},
        rows[38]['source_id']: {'other': 'Är du säker på att du vill ta bort albumet ”{name}” permanent?'},
        rows[39]['source_id']: {'other': 'Är du säker på att du vill lämna det delade albumet ”{name}”?'},
    }
    notes = {
        rows[0]['source_id']: 'Gör uppmaningen idiomatisk och anger tydligt att bilderna läses in i hög upplösning.',
        rows[1]['source_id']: 'Återger behavior som beteende och använder den granskade termen fotovisare.',
        rows[2]['source_id']: 'Återger unless disallowed utan att hitta på att den automatiska uppspelningen specifikt förbjudits.',
        rows[5]['source_id']: 'Återger den negativa inställningsetiketten tydligt och naturligt.',
        rows[7]['source_id']: 'Använder neutrumformen som motsvarar underförstått delat album i albumväljaren.',
        rows[19]['source_id']: 'Tar bort punkt som källsträngen saknar; interpunktionskontrollen flaggade avvikelsen.',
        rows[20]['source_id']: 'Återger can edit som kan redigera, inte får redigera.',
        rows[22]['source_id']: 'Gör sökverbets mål tydligt med preposition.',
        rows[24]['source_id']: 'Kort och naturlig tomstatusfras i listan över möjliga medarbetare.',
        rows[28]['source_id']: 'Samordnar med de andra knapparna som använder den offentliga länken.',
        rows[30]['source_id']: 'Lägger till obestämd artikel som krävs i svensk fras.',
        rows[33]['source_id']: 'Återger details som uppgifter i redigeringsdialogen.',
        rows[36]['source_id']: 'Handlingen i dialogen gäller borttagning av det specifika albumet.',
        rows[37]['source_id']: 'Handlingen i dialogen gäller att lämna det specifika albumet.',
        rows[38]['source_id']: 'Naturlig frågeform med svenska typografiska citattecken; platshållaren bevaras.',
        rows[39]['source_id']: 'Naturlig frågeform med svenska typografiska citattecken; platshållaren bevaras.',
    }
elif batch == 7:
    changes = {
        rows[0]['source_id']: {'other': 'Hårdvaruaccelerering'},
        rows[5]['source_id']: {'other': 'Du måste först se till att rätt drivrutiner är installerade innan du konfigurerar hårdvaruaccelerering.'},
        rows[6]['source_id']: {'other': 'Testa hårdvaruaccelereringen med olika alternativ när den har aktiverats.'},
        rows[7]['source_id']: {'other': 'Aktivera inte flera typer av hårdvaruaccelerering samtidigt.'},
        rows[8]['source_id']: {'other': 'Intel-processorer med stöd för Quick Sync Video (QSV) samt vissa AMD-grafikprocessorer kan användas för omkodning med VA-API-accelerering.'},
        rows[10]['source_id']: {'other': 'Aktivera hårdvaruaccelerering med VA-API'},
        rows[14]['source_id']: {'other': 'Beroende på vilka versioner av SDK:t och ffmpeg som är installerade måste du ange vilken skalare som ska användas'},
        rows[21]['source_id']: {'other': 'På grund av ett fel i vissa hårdvarudrivrutiner kan videor visas med fel orientering vid strömning. I vissa fall kan problemet lösas genom att låta acceleratorn rotera videon.'},
        rows[22]['source_id']: {'other': 'Vissa drivrutiner, till exempel för AMD och äldre Intel, stöder inte hårdvaruaccelererad rotation. I sådana fall kan du försöka tvinga fram programvarubaserad transponering.'},
        rows[24]['source_id']: {'other': 'Aktivera transponeringslösningen för strömning'},
        rows[25]['source_id']: {'other': 'Tvinga fram transponering i programvara'},
        rows[30]['source_id']: {'other': 'Memories använder omkodaren go-vod. Du kan köra go-vod externt (till exempel i en separat Docker-behållare för hårdvaruaccelerering) eller använda den inbyggda omkodaren. Om du vill använda en extern omkodare aktiverar du följande alternativ och följer anvisningarna i dokumentationen:'},
        rows[37]['source_id']: {'other': 'Standardbeteende för inläsning av högupplösta bilder i fotovisaren.'},
        rows[38]['source_id']: {'other': 'Konfigurationen här gäller även för delningar med offentliga länkar.'},
        rows[39]['source_id']: {'other': 'Användare kan åsidosätta den här inställningen.'},
    }
    notes = {
        rows[0]['source_id']: 'Använder termbankens föredragna hårdvaruaccelerering konsekvent i hela inställningsavsnittet.',
        rows[5]['source_id']: 'Gör den obligatoriska förberedelsen tydlig utan dubbel konstruktion med först och innan.',
        rows[6]['source_id']: 'Följer samma hårdvaruaccelereringsterm som inställningsrubriken.',
        rows[7]['source_id']: 'Följer samma hårdvaruaccelereringsterm som inställningsrubriken.',
        rows[8]['source_id']: 'Följer termbanken för VA-API-accelerering; behåller produktnamn och betydelse.',
        rows[10]['source_id']: 'Gör det tydligt att VA-API används för hårdvaruaccelerering.',
        rows[14]['source_id']: 'Rättar svensk nominalfras och kongruens för versionspluralen.',
        rows[21]['source_id']: 'Följer samma terminologi och uttrycker att acceleratorn utför rotationen.',
        rows[22]['source_id']: 'Följer samma maskinvaruterminologi och gör force idiomatiskt.',
        rows[24]['source_id']: 'Gör etiketten kompakt och idiomatisk för en inställningsväxel.',
        rows[25]['source_id']: 'Återger force som tvinga fram och bevarar programvaruformen.',
        rows[30]['source_id']: 'Använder omkodare/omkodning konsekvent och samma svenska term för hardware acceleration.',
        rows[37]['source_id']: 'Samordnas med den tidigare granskade terminologin för inläsning och beteende.',
        rows[38]['source_id']: 'Gör public link shares tydligt som delningar med offentliga länkar.',
        rows[39]['source_id']: 'Följer svensk skrivpolicy för deiktiska uttryck och naturlig stil.',
    }
# If a proposed correction already matches the freshly fetched live value, record it as a keep.
for row in rows:
    desired = changes.get(row['source_id'])
    if desired is not None and row['target'] == desired:
        changes.pop(row['source_id'])
        notes.pop(row['source_id'], None)

# Validate all placeholder forms before making any API writes.
import re
placeholder = re.compile(r'%(?:\d+\$)?[a-zA-Z]|\{[^{}]+\}')
def tokens(value):
    return Counter(placeholder.findall(value))
for row in rows:
    for form, source in row['source'].items():
        if tokens(source) != tokens(changes.get(row['source_id'], row['target']).get(form, '')):
            raise RuntimeError('Placeholder mismatch at row %d form %s' % (start + rows.index(row) + 1, form))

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
