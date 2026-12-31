from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-inclusion-policy-review-20261231/website-docs.sv.po'))
rules={
1166:[('erbjuda alla funktioner som beskrivs i beskrivningen','ha alla funktioner som anges i beskrivningen')],
1167:[('omsluter en webbplats','fungerar som ett skal runt en webbplats')],
1169:[('meningsfulla förbättringar','väsentliga förbättringar')],
1171:[('Det har visats att appen har användare','Det har visats att appen har åtminstone några användare')],
1175:[('__Unikt ID__','__Unikt ID:__')],
1176:[('__Din domän__','__Din domän:__')],
1177:[('__Förgreningar__','__Förgreningar:__')],
1178:[('__Hantering av beroenden__','__Hantering av beroenden:__')],
1179:[('__Automatiska kontroller__','__Automatiska kontroller:__')],
1180:[('__Manuell granskning__','__Manuell granskning:__')],
1188:[('oanmälda anti-funktioner','oredovisade anti-funktioner')],
1193:[('skapa och underhålla','skapa och underhålla'),('För en fullständig byggserver, se','För att driva en fullständig byggserver, se')]
}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if before==e.msgstr: continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-docs.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(1166,1205)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
