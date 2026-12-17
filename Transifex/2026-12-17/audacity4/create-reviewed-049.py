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
    6: 'Försök igen senare eller få hjälp med problemet på audio.com.',
    11: 'FFmpeg måste vara korrekt konfigurerat för att du ska kunna fortsätta.\nDu kan konfigurera FFmpeg under Inställningar > Allmänt.',
    16: 'Ta bort och stäng mellanrummet (per klipp)',
    17: 'Förhandsvisning av arbetsytans layout',
    23: 'Sträck ut med tempoändringar',
    24: 'Välj vad som ska hända när du gör plats för inklistrat ljud',
    47: 'Sträck ut objekten åt vänster',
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
(P / 'review-batch-049.json').write_text(json.dumps(batch, ensure_ascii=False, indent=2) + '\n')
(P / 'reviewed-049-strings.txt').write_text('\n'.join(x['target'].get('other', x['target'].get('one', '')) for x in batch) + '\n')
xml = ['<?xml version="1.0" encoding="utf-8"?>', '<TS version="2.1" language="sv_SE">', '<context><name>Audacity 4 reviewed batch 049</name>']
for x in batch:
    source = x['source'].get('other', x['source'].get('one', ''))
    target = x['target'].get('other', x['target'].get('one', ''))
    xml.append('<message><source>' + escape(source) + '</source><translation>' + escape(target) + '</translation></message>')
xml += ['</context>', '</TS>']
(P / 'lint-049.ts').write_text('\n'.join(xml) + '\n')
print(json.dumps({'batch': len(batch), 'changed': sum(x['old'] != x['target'] for x in batch), 'row_start': batch[0]['row'], 'row_end': batch[-1]['row']}))
