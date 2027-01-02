import polib,json
from pathlib import Path
p=polib.pofile('original.po')
edits={
3657:'Om en server inte vill implementera serverstyrd innehållsförhandling, eller saknar möjlighet att göra det, och i stället vill kräva att användarna uttryckligen konfigurerar klienten för att välja önskad version, är det en konfiguration som stöds.',
3813:'Användning av epokvärden som inte är noll avråds. Paketeringssystem längre ned i distributionskedjan, där Python-paket kan behöva användas, saknar ofta stöd för sådana värden eller avråder från dem. Eftersom de används så sällan kan även stödet i Pythons paketeringsverktyg vara bristfälligt.',
3940:'Förutgåvor av alla slag, inklusive utvecklingsutgåvor, utesluts implicit från alla versionsangivelser, *såvida* de inte redan finns på systemet eller uttryckligen begärs av användaren, eller den enda tillgängliga version som uppfyller versionsangivelsen är en förutgåva.'
}
log=[];focused=polib.POFile()
for i,t in edits.items():
 e=p[i];log.append({'source':e.msgid,'old':e.msgstr,'new':t});e.msgstr=t;focused.append(e)
p.save('candidate.po');focused.save('focused.po')
Path('changes.json').write_text(json.dumps(log,ensure_ascii=False,indent=2))
Path('focused.txt').write_text('\n'.join(e.msgstr for e in focused))
