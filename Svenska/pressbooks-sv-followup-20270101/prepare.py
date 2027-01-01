import polib,json
from pathlib import Path
p=polib.pofile('current.po')
u=[e for e in p if not e.msgstr and not e.msgid_plural and len(e.msgid)<48 and '\n' not in e.msgid]
changes=[];focus=polib.POFile();focus.metadata=p.metadata
for line in Path('targets.tsv').read_text().splitlines():
 i,target=line.split('\t',1);e=u[int(i)]
 assert not e.msgstr
 changes.append({'source':e.msgid,'context':e.msgctxt,'target':target})
 e.msgstr=target;focus.append(e)
v=[e for e in p if e.msgid_plural and not any(e.msgstr_plural.values())]
for line in Path('plurals.tsv').read_text().splitlines():
 i,singular,plural=line.split('\t');e=v[int(i)]
 e.msgstr_plural={0:singular,1:plural}
 changes.append({'source':e.msgid,'plural':e.msgid_plural,'context':e.msgctxt,'target':singular,'target_plural':plural})
 focus.append(e)
p.save('pressbooks-sv_SE.po');focus.save('focused.po')
Path('changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
Path('text.txt').write_text('\n'.join(c['target'] for c in changes)+'\n')
print('Translated',len(p.translated_entries()),'of',len(p),'new',len(changes))
