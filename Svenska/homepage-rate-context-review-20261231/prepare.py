from pathlib import Path
import json,copy,polib
r=Path(__file__).parent
read=lambda f:json.loads((r/f).read_text())
write=lambda f,v:(r/f).write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
fix={
 'fritzbox.down':'Nedladdning',
 'fritzbox.up':'Uppladdning',
 'fritzbox.maxDown':'Maximal nedladdningshastighet',
 'fritzbox.maxUp':'Maximal uppladdningshastighet',
 'romm.states':'Sparade tillstånd',
 'diskstation.volumeAvailable':'Ledigt volymutrymme',
 'azuredevops.myPrs':'Mina pullförfrågningar',
 'azuredevops.totalPrs':'Totalt antal pullförfrågningar',
 'backrest.num_success_latest':'Senaste körningar som lyckades',
 'backrest.num_failure_latest':'Senaste körningar som misslyckades',
 'octoprint.job_completion':'Utskriftens förlopp',
 'unraid.poolUsed':'Använt i {{pool}}',
 'unraid.poolFree':'Ledigt i {{pool}}',
}
ledger=read('base-ledger.json');out=read('base-common.json');rows=[]
for x in ledger:
 k=x['key']
 if k not in fix:continue
 old=x['after'];new=fix[k]
 if old==new:continue
 rows.append({'key':k,'source':x['source'],'before':old,'after':new})
 x['after']=new
 node=out
 for part in k.split('.')[:-1]:node=node[part]
 node[k.split('.')[-1]]=new
assert {x['key'] for x in rows}==set(fix)
for change in read('rate-changes.json'):
 k=change['key']
 row=next(x for x in ledger if x['key']==k)
 assert row['after']==change['before'],k
 row['after']=change['after']
 node=out
 for part in k.split('.')[:-1]:node=node[part]
 node[k.split('.')[-1]]=change['after']
write('ledger.json',ledger);write('sv-common.json',out);write('followup.json',rows)
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Project-Id-Version':'Homepage'}
for x in rows:p.append(polib.POEntry(msgctxt=x['key'],msgid=x['source'],msgstr=x['after']))
p.save(str(r/'catalog.po'))
(r/'text.txt').write_text('\n'.join(x['after'] for x in rows)+'\n')
print(len(rows))
