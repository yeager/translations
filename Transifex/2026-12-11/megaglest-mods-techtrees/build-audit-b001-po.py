import json,pathlib
D=pathlib.Path(__file__).parent;rows=json.load(open(D/'audit-b001-review.json'))
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
out=['msgid ""','msgstr ""','"Project-Id-Version: MegaGlest Mods Techtrees\\n"','"PO-Revision-Date: 2026-12-11 21:30+0100\\n"','"Last-Translator: Yeager\\n"','"Language-Team: Swedish\\n"','"Language: sv\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 out.extend(['#. '+r['comment'],'#: '+r['key'],'msgctxt '+q(r['translation_id']),'msgid '+q(r['source_forms'].get('other','')),'msgstr '+q(r['reviewed_target']),''])
(D/'audit-b001.sv.po').write_text('\n'.join(out),encoding='utf-8')
(D/'audit-b001-targets.txt').write_text('\n'.join(r['reviewed_target'] for r in rows)+'\n')
