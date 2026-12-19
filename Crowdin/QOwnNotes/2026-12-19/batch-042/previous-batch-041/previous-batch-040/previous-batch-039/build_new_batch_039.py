import json, re
from pathlib import Path
from xml.sax.saxutils import escape

D = Path(__file__).parent
catalog = json.loads((D / 'catalog.json').read_text())
decisions = json.loads((D / 'decisions-new-batch-039.json').read_text())
by_id = {str(e['stringId']): e for e in catalog['entries']}
edits = []
issues = []
placeholder = re.compile(r'%(?:\d+|n|L\d+|USERPROFILE%)')
markup = re.compile(r'<[^>]+>')

for decision in decisions:
    sid = str(decision['stringId'])
    entry = by_id.get(sid)
    if not entry:
        issues.append({'stringId': sid, 'issue': 'not in latest catalog'})
        continue
    if entry.get('translation') is not None or entry.get('pluralTranslations'):
        issues.append({'stringId': sid, 'issue': 'already translated in latest catalog'})
        continue
    edit = {
        'stringId': sid,
        'source': entry['source'],
        'target': decision.get('target'),
        'plural': decision.get('plural'),
        'context': entry.get('context', ''),
        'note': decision.get('note', ''),
    }
    sources = edit['source'] if isinstance(edit['source'], dict) else {'other': edit['source']}
    targets = edit['plural'] if edit.get('plural') else {'other': edit['target']}
    if edit.get('plural') and set(edit['plural']) != {'one', 'other'}:
        issues.append({'stringId': sid, 'issue': 'plural categories must be one and other'})
    for form, src in sources.items():
        tgt = targets.get(form, targets.get('other', ''))
        if not isinstance(tgt, str) or not tgt:
            issues.append({'stringId': sid, 'form': form, 'issue': 'missing target'})
            continue
        for label, rx in [('placeholders', placeholder), ('markup', markup)]:
            if sorted(rx.findall(src)) != sorted(rx.findall(tgt)):
                issues.append({'stringId': sid, 'form': form, 'issue': label,
                               'source': rx.findall(src), 'target': rx.findall(tgt)})
        if src.count('&') != tgt.count('&'):
            issues.append({'stringId': sid, 'form': form, 'issue': 'accelerator/ampersand count'})
        if src.count('\n') != tgt.count('\n'):
            issues.append({'stringId': sid, 'form': form, 'issue': 'line breaks'})
        if bool(src[:1].isspace()) != bool(tgt[:1].isspace()) or bool(src[-1:].isspace()) != bool(tgt[-1:].isspace()):
            issues.append({'stringId': sid, 'form': form, 'issue': 'boundary whitespace'})
    edits.append(edit)

if len(edits) != len(decisions) or issues:
    raise SystemExit(json.dumps({'entryCount': len(edits), 'decisionCount': len(decisions), 'issues': issues}, ensure_ascii=False))

def po_quote(value):
    value = str(value).replace('\\', '\\\\').replace('"', '\\"')
    value = value.replace('\t', '\\t').replace('\r', '\\r').replace('\n', '\\n')
    return '"' + value + '"'

header = (
    'msgid ""\nmsgstr ""\n'
    '"Project-Id-Version: QOwnNotes\\n"\n'
    '"Language: sv\\n"\n'
    '"Language-Team: Swedish <sv@li.org>\\n"\n'
    '"Last-Translator: Swedish localization contributors\\n"\n'
    '"PO-Revision-Date: 2026-12-19 00:00+0000\\n"\n'
    '"MIME-Version: 1.0\\n"\n'
    '"Content-Type: text/plain; charset=UTF-8\\n"\n'
    '"Content-Transfer-Encoding: 8bit\\n"\n'
    '"Plural-Forms: nplurals=2; plural=(n != 1);\\n"\n\n'
)
po = [header]
payload = []
for edit in edits:
    po.append(f"#: Crowdin string ID {edit['stringId']}\n")
    po.extend('#: ' + line + '\n' for line in edit['context'].splitlines())
    po.append('msgctxt ' + po_quote('Crowdin:' + edit['stringId']) + '\n')
    if edit.get('plural'):
        src = edit['source']
        po.extend([
            'msgid ' + po_quote(src['one']) + '\n',
            'msgid_plural ' + po_quote(src['other']) + '\n',
            'msgstr[0] ' + po_quote(edit['plural']['one']) + '\n',
            'msgstr[1] ' + po_quote(edit['plural']['other']) + '\n\n',
        ])
        for category in ('one', 'other'):
            payload.append({'stringId': edit['stringId'], 'languageId': 'sv-SE',
                            'text': edit['plural'][category], 'pluralCategoryName': category})
    else:
        po.extend(['msgid ' + po_quote(edit['source']) + '\n',
                   'msgstr ' + po_quote(edit['target']) + '\n\n'])
        payload.append({'stringId': edit['stringId'], 'languageId': 'sv-SE', 'text': edit['target']})

(D / 'new-batch-039-review.json').write_text(json.dumps(edits, ensure_ascii=False, indent=2) + '\n')
(D / 'new-batch-039-proposed.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n')
(D / 'new-batch-039-delta.po').write_text(''.join(po), encoding='utf-8')
(D / 'structural-check-new-batch-039.json').write_text(json.dumps(
    {'entries': len(edits), 'forms': len(payload), 'issues': issues, 'passed': not issues},
    ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'entries': len(edits), 'translationForms': len(payload),
                  'pluralEntries': sum(bool(e.get('plural')) for e in edits), 'issues': issues}, ensure_ascii=False))
