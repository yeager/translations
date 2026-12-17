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
    15: 'Klipp ut och stäng mellanrummet (per klipp)',
    19: 'Spelades in i %1',
    22: 'Audacity kunde inte öppna en fil i %1.',
    26: 'Ta bort och stäng mellanrummet',
    28: 'Markera från uppspelningsmarkören till en vald tidpunkt',
    30: 'Förhandsgranskning av hur ljudklipp visas med den valda visningsstilen',
    33: 'Talformat',
    34: 'FFmpeg-bibliotekets version:',
    38: 'FFmpeg: FEL – Det går inte att reservera någon buffert för att läsa in data från ljud-FIFO:n.',
    41: 'Publicera ändringar på nätet?',
    42: 'Ange en sekvens av kortkommandon',
    50: 'Dela stereospår till vänster- och högermonospår',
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
(P / 'review-batch-052.json').write_text(json.dumps(batch, ensure_ascii=False, indent=2) + '\n')
(P / 'reviewed-052-strings.txt').write_text('\n'.join(x['target'].get('other', x['target'].get('one', '')) for x in batch) + '\n')
xml = ['<?xml version="1.0" encoding="utf-8"?>', '<TS version="2.1" language="sv_SE">', '<context><name>Audacity 4 reviewed batch 052</name>']
for x in batch:
    source = x['source'].get('other', x['source'].get('one', ''))
    target = x['target'].get('other', x['target'].get('one', ''))
    xml.append('<message><source>' + escape(source) + '</source><translation>' + escape(target) + '</translation></message>')
xml += ['</context>', '</TS>']
(P / 'lint-052.ts').write_text('\n'.join(xml) + '\n')
print(json.dumps({'batch': len(batch), 'changed': sum(x['old'] != x['target'] for x in batch), 'row_start': batch[0]['row'], 'row_end': batch[-1]['row']}))
