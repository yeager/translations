import json,pathlib,hashlib,polib,re
r=pathlib.Path(__file__).parent
raw=(r/'original.json').read_bytes()
j=json.loads(raw)
fix={
'repairCenter.items.cover-artwork.summary':'Efter uppgraderingen beskärs omslag från tidigare versioner på nytt i bakgrunden enligt de nya reglerna. De ersätts med DVD-omslag av liknande kvalitet. Originalen säkerhetskopieras först.',
'repairCenter.items.fc2-studios.summary':'För FC2-titlar där säljaren angetts som produktionsbolag ändras bolaget till FC2-PPV. Säljaren står kvar som skapare.',
'repairCenter.items.want-acquired.summary':'Poster i önskelistan som markerats som införskaffade för att omslagsbilden kom först kopplas till videon eller återgår till statusen Söker.',
'repairCenter.items.tag-vocabulary.summary':'Utgångna och borttagna taggar samt taggar från äldre lokala NFO-importer får nya namn eller tas bort enligt den aktuella tagglistan.',
'repairCenter.items.interface-text.summary':'Beskrivningar och slutsatser i äldre uppgiftsposter lagras nu som koder så att de kan visas även i det engelska gränssnittet. Text som inte matchar någon kod behålls.',
 'tray.restart.newTrayServices':'Det nya programmet i systemfältet (PID {{pid}}) har startat men hanterar bara {{count}} undertjänster. Andra processer kan ha lagt beslag på portarna.',
}
def walk(obj,path):
 for k in path[:-1]:obj=obj[k]
 return obj,path[-1]
rows=[]
for k,v in fix.items():
 obj,key=walk(j,k.split('.'));old=obj[key]
 assert old!=v
 tokens=lambda s:sorted(re.findall(r'\{\{[^{}]+\}\}',s))
 assert tokens(old)==tokens(v)
 rows.append({'key':k,'before':old,'after':v});obj[key]=v
(r/'submitted.json').write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n')
(r/'baseline.sha256').write_text(hashlib.sha256(raw).hexdigest()+'\n')
(r/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(x['after'] for x in rows)+'\n')
src={e.msgctxt:e.msgid for e in polib.pofile(str(r.parent/'peach-server-full-qa-20261231/server.po')) if e.msgctxt}
q=polib.POFile();q.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Project-Id-Version':'Peach'}
for x in rows:q.append(polib.POEntry(msgctxt=x['key'],msgid=src[x['key']],msgstr=x['after']))
q.save(str(r/'catalog.po'))
