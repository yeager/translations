from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-pages.sv.po'))
replacements={
'Safe and Trusted: Apps are checked for security problems before they are added.':'Säkert och tillförlitligt: Appar kontrolleras för säkerhetsproblem innan de läggs till.',
'Exploring privacy/security metrics to help us improve services and communicate impact':'Undersöka mätvärden för integritet och säkerhet för att förbättra tjänsterna och visa vilket genomslag arbetet har',
'[Release Channels and Signing Keys](Release_Channels_and_Signing_Keys) These are the various channels that F-Droid software are released on, with info to verify them based on signing keys.':'[Utgivningskanaler och signeringsnycklar](Release_Channels_and_Signing_Keys) Här beskrivs kanalerna där F-Droid-program ges ut och hur utgåvorna kan verifieras med signeringsnycklar.'
}
prior={x['source']:x for x in json.loads((p/'changes.json').read_text())} if (p/'changes.json').exists() else {}
focus=polib.POFile();focus.metadata=po.metadata;changes=[]
for e in po:
 if e.msgid not in replacements:continue
 new=replacements[e.msgid]
 old=prior[e.msgid]['before'] if e.msgstr==new and e.msgid in prior else e.msgstr
 assert old!=new and not e.fuzzy
 changes.append(dict(source=e.msgid,before=old,after=new))
 e.msgstr=new;focus.append(e)
assert len(changes)==3
po.save(str(p/'candidate.po'));focus.save(str(p/'focused.po'))
(p/'text.txt').write_text('\n'.join(e.msgstr for e in focus)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
