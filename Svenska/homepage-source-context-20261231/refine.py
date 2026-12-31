from pathlib import Path
import json,polib
r=Path(__file__).resolve().parent
load=lambda n:json.loads((r/n).read_text())
save=lambda n,v:(r/n).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
fix={
'widget.raw_error':'Ursprungligt felmeddelande',
'changedetectionio.totalObserved':'Övervakade objekt',
'changedetectionio.diffsDetected':'Upptäckta ändringar',
'technitium.totalNoError':'Lyckade svar',
'technitium.totalNxDomain':'Obefintliga domäner (NXDOMAIN)',
'technitium.totalRefused':'Nekade frågor',
'technitium.totalAuthoritative':'Auktoritativa svar',
'technitium.totalRecursive':'Rekursiva svar',
'technitium.totalCached':'Svar från cache',
'technitium.totalDropped':'Bortkastade frågor',
'evcc.grid_power':'Näteleffekt',
'evcc.home_power':'Förbrukning i hemmet',
'evcc.charge_power':'Laddeffekt',
'beszel.battery':'Batterinivå',
'opendtu.relativePower':'Relativ effekt',
'booklore.reading':'Pågående läsning',
'booklore.finished':'Färdiglästa',
'bookorbit.reading':'Pågående läsning',
'bookorbit.finished':'Färdiglästa',
'qbittorrent.complete':'Slutförda',
'transmission.seed':'Slutförda',
'deluge.seed':'Slutförda',
'downloadstation.seed':'Slutförda',
'qui.seed':'Delar ut / slutförda',
'radarr.wanted':'Önskade filmer',
'lidarr.wanted':'Önskade album',
'readarr.wanted':'Önskade böcker',
'mylar.wanted':'Önskade nummer',
'medusa.wanted':'Kommande och saknade avsnitt',
'sportarr.wanted':'Önskade evenemang',
'slskd.updateStatus':'Uppdateringsstatus',
'stocks.open':'USA-marknaden är öppen',
'stocks.closed':'USA-marknaden är stängd',
}
for w in ['fritzbox','rutorrent','transmission','qbittorrent','qui','deluge','downloadstation','speedtest','myspeed','flood']:
 fix[w+'.download']='Nedladdningshastighet'
 fix[w+'.upload']='Uppladdningshastighet'
fix['flood.seed']='Slutförda'
for w in ['transmission','qbittorrent','deluge','downloadstation']:
 fix[w+'.leech']='Ofullständiga'
ledger=load('base-ledger.json');out=load('base-common.json');source=load('source-en.json')
rows={x['key']:x for x in ledger};changes=[]
for key,new in fix.items():
 parts=key.split('.');node=out;en=source
 if parts[0] not in source or parts[-1] not in source[parts[0]]:continue
 for part in parts[:-1]:node=node[part];en=en[part]
 old=node[parts[-1]]
 if old==new:continue
 node[parts[-1]]=new
 if key in rows:rows[key]['after']=new
 else:
  # Source paths containing dots are handled by the existing ledger convention.
  rows[key]={'key':key,'source':en[parts[-1]],'before':old,'after':new};ledger.append(rows[key])
 changes.append({'key':key,'source':en[parts[-1]],'before':old,'after':new})
save('ledger.json',ledger);save('sv-common.json',out);save('changes.json',changes)
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for x in changes:p.append(polib.POEntry(msgctxt=x['key'],msgid=x['source'],msgstr=x['after']))
p.save(str(r/'catalog.po'));(r/'text.txt').write_text('\n'.join(x['after'] for x in changes)+'\n')
print('Ändringar',len(changes))
