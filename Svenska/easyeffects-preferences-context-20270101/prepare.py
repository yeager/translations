from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'original.po'))
edits={
'Do not show the window when the application starts. In general this option should not be enabled. It is intended only as a workaround for systems that do not work well with the autostart of Easy Effects.':'Dölj fönstret när programmet startar. Normalt bör alternativet vara avstängt. Det är endast avsett som en lösning för system där automatisk start av Easy Effects fungerar dåligt.',
'Enable the output inactivity timeout':'Aktivera tidsgräns för inaktiv utgång',
'Enable the input inactivity timeout':'Aktivera tidsgräns för inaktiv ingång',
'Follows the loudest and the quieter bands within the minimum and maximum.':'Skalan följer det starkaste och de svagare frekvensbanden inom de angivna gränserna.',
}
focus=polib.POFile();focus.metadata=po.metadata;changes=[]
for s,v in edits.items():
 e=po.find(s);assert e and not e.obsolete and not e.fuzzy and e.msgstr!=v,s
 changes.append({'source':s,'context':e.msgctxt,'before':e.msgstr,'translation':v})
 e.msgstr=v
 focus.append(polib.POEntry(msgctxt=e.msgctxt,msgid=s,msgstr=v))
po.save(str(p/'submitted.po'));focus.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(edits.values())+'\n')
