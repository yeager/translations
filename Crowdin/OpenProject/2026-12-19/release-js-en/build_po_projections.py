import json
from pathlib import Path
D=Path(__file__).parent
src=json.loads((D/'source-rows.json').read_text());targets=json.loads((D/'target-rows-before.json').read_text());changes=json.loads((D/'reviewed-changes.json').read_text())
change={x['stringId']:x['translation'] for x in changes};by={int(x['stringId']):x for x in targets}
def quote(s):return json.dumps(s,ensure_ascii=False)
def header():return ['msgid ""','msgstr ""','"Project-Id-Version: OpenProject 18.0.2\\n"','"PO-Revision-Date: 2026-12-19 18:35+0000\\n"','"Last-Translator: Swedish localization review\\n"','"Language-Team: Swedish\\n"','"Language: sv\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
def render(rows,name):
 out=header()
 for s in rows:
  sid=int(s['id']);tgt=by.get(sid,{});ref=f"Crowdin string {sid} [{s['identifier']}]"+(' [hidden duplicate]' if s.get('isHidden') else '')
  out.append(f"#: {ref}");out.append(f"msgctxt {quote(str(sid))}")
  if isinstance(s.get('text'),dict):
   source=s['text'];plurals={p['pluralForm']:p.get('text','') for p in tgt.get('plurals',[])}
   # Existing localized plural rows are retained; fallback source remains empty if truly untranslated.
   out.extend([f"msgid {quote(source.get('one',''))}",f"msgid_plural {quote(source.get('other',''))}",f"msgstr[0] {quote(plurals.get('one',''))}",f"msgstr[1] {quote(plurals.get('other',''))}",''])
  else:
   translation=change.get(sid,tgt.get('text',''))
   out.extend([f"msgid {quote(s['text'])}",f"msgstr {quote(translation)}",''])
 (D/name).write_text('\n'.join(out))
render(src,'reviewed-full-api.po')
render([x for x in src if not x.get('isHidden')],'reviewed-full-visible.po')
def translation_for(s):
 sid=int(s['id']);tgt=by.get(sid,{})
 if sid in change:return change[sid]
 if isinstance(s.get('text'),dict):return ' '.join(x.get('text','') for x in tgt.get('plurals',[]))
 return tgt.get('text','')
(D/'hunspell-full-api-input.txt').write_text('\n'.join(translation_for(s) for s in src if translation_for(s))+'\n')
(D/'hunspell-visible-input.txt').write_text('\n'.join(translation_for(s) for s in src if not s.get('isHidden') and translation_for(s))+'\n')
print('API rows',len(src),'visible',sum(not x.get('isHidden') for x in src),'target rows',len(targets),'source plurals',sum(isinstance(x.get('text'),dict) for x in src),'empty translation rows',sum(1 for s in src if not translation_for(s)))
