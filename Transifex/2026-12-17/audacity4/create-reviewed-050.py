import json
from pathlib import Path
from xml.sax.saxutils import escape

P = Path(__file__).parent
rows = json.loads((P / 'api-current.json').read_text())['rows']
registry = json.loads((P / 'reviewed-rows-all.json').read_text())
known = {x['resource_string_id'] for x in registry}
rest = [x for x in rows if x['resource_string_id'] not in known]
assert len(rest) >= 50, len(rest)
fixes = {
    1: 'Dina sparade ändringar blir synliga för allmänheten. Vi behöver också skapa en ny MP3-fil för offentlig uppspelning.',
    3: 'Låg uppspelningsfördröjning: %1\n',
    6: 'Ersätt det befintliga <a href="%1">partituret på nätet</a>',
    13: 'Uppdaterar förhandsgranskningen av ljudet i molnet…',
    25: 'Ändring av mappen för tillfälliga filer',
    28: 'För att förstå hur ofta Audacity används skapar vi ett slumpmässigt ID (UUID) för varje installation. Detta ID innehåller inga personuppgifter. Vill du veta mer? Läs vår <a href="%1">integritetspolicy</a>.',
    29: 'Flytta uppspelningsmarkören till markeringens början',
    33: 'Verktygsfält för tillägg',
    38: 'Vid en viss tidpunkt',
    41: 'Audacity kunde inte skriva till filen %1.\nDisken kan vara full eller skrivskyddad.\nKlicka på hjälpknappen för tips om hur du frigör utrymme.',
    50: 'Duckningens sluttid',
}
batch = []
for i, x in enumerate(rest[:50], 1):
    old = x['target']
    target = dict(old)
    if i in fixes:
        target['other'] = fixes[i]
    batch.append({
        'row': None,
        'queue_row': i,
        'resource_string_id': x['resource_string_id'],
        'translation_id': x['translation_id'],
        'resource': x['resource'],
        'context': x['context'],
        'source': x['source'],
        'old': old,
        'target': target,
        'review_status': 'reviewed-pending-api-readback',
        'review_basis': 'Individuell radgranskning av betydelse, gränssnittskontext, svenska termer, TM, platshållare och interpunktion.'
    })
idx = {x['resource_string_id']: i for i, x in enumerate(rows, 1)}
for x in batch:
    x['row'] = x['resource_row'] = idx[x['resource_string_id']]
(P / 'review-batch-050.json').write_text(json.dumps(batch, ensure_ascii=False, indent=2) + '\n')
(P / 'reviewed-050-strings.txt').write_text('\n'.join(x['target'].get('other', x['target'].get('one', '')) for x in batch) + '\n')
xml = ['<?xml version="1.0" encoding="utf-8"?>', '<TS version="2.1" language="sv_SE">', '<context><name>Audacity 4 reviewed batch 050</name>']
for x in batch:
    source = x['source'].get('other', x['source'].get('one', ''))
    target = x['target'].get('other', x['target'].get('one', ''))
    xml.append('<message><source>' + escape(source) + '</source><translation>' + escape(target) + '</translation></message>')
xml += ['</context>', '</TS>']
(P / 'lint-050.ts').write_text('\n'.join(xml) + '\n')
print(json.dumps({'batch': len(batch), 'changed': sum(x['old'] != x['target'] for x in batch), 'row_start': batch[0]['row'], 'row_end': batch[-1]['row']}))
