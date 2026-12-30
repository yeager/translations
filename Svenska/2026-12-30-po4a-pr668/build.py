from pathlib import Path
import polib,json
p=Path(__file__).parent
raw=(p/'base.po').read_text()
a=polib.pofile(raw)
pairs=[
('Detta är ett verktyg som utvecklats av KDE-teamet för att hantera DocBook ',
 'Det här är verktyget som KDE:s utvecklare tog fram för att hantera DocBook '),
('XML. Såvitt jag vet var detta det första programmet som extraherade strängar',
 'XML. Såvitt jag vet var det först med att extrahera strängar'),
('felsökningsutskrifter i kontextmodulen. Om C<msgid> till exempel innehåller ',
 'felsökningsutskrifter i kontextmodulen. Om C<msgid> till exempel innehåller '),
('C<’> (ett högerriktat enkelt citattecken), innehåller värdet som skickas ',
 'C<’> (ett högerriktat enkelt citattecken), får värdet som skickas '),
('till subrutinen C<get_msgctxt> i stället C<\\\\x{2019}>.',
 'till subrutinen C<get_msgctxt> i stället innehålla C<\\\\x{2019}>.'),
]
for old,new in pairs:
 assert old in raw,old
 raw=raw.replace(old,new,1)
(p/'sv.po').write_text(raw)
b=polib.pofile(raw);old={(e.msgctxt,e.msgid):e for e in a}
d=polib.POFile();d.metadata={'Project-Id-Version':'po4a','PO-Revision-Date':'2026-12-30 21:00+0000','Last-Translator':'Swedish team','Language-Team':'Swedish','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Language':'sv'}
changes=[]
for e in b:
 prev=old[e.msgctxt,e.msgid]
 if e.msgstr!=prev.msgstr:
  changes.append({'source':e.msgid,'before':prev.msgstr,'after':e.msgstr})
  d.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=e.msgstr))
d.save(str(p/'review.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(e.msgstr for e in d)+'\n')
print('Ändrade poster',len(changes))
