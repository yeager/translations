import json
from pathlib import Path
import requests
root=Path(__file__).parent
snapshot_path=root/'current-rows.json';rows=json.loads(snapshot_path.read_text())
fixes={
 1160:('Angrip motståndare i närheten, prioritera angripare och jaga dem så länge de syns','Replaces anglicisms flagged by svlang and removes a full stop absent from the source.'),
 1161:('Angrip motståndare i närheten','Uses the same Swedish verb as the matching stance tooltip.'),
 1162:('Angrip motståndare i närheten, jaga dem en kort sträcka och återvänd sedan till ursprungspositionen','Replaces “attackera” and removes a full stop absent from the source.'),
 1163:('Fly om enheten blir angripen','Makes the unit the grammatical subject and removes a full stop absent from the source.'),
 1164:('Angrip motståndare inom räckhåll utan att röra sig','Replaces “attackera” and removes a full stop absent from the source.'),
 1188:('Klicka för att välja grupperade enheter, dubbelklicka för att centrera vyn på dem och högerklicka för att upplösa gruppen.','Replaces “soldater” with the source’s broader “units”, repairs syntax, and avoids “fokusera” flagged by svlang.'),
}
reviewfile=root/'line-review-1151-1200.json';review=json.loads(reviewfile.read_text());byrow={x['row']:x for x in review['rows']}
env={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')}
s=requests.Session();s.headers.update({'Authorization':'Bearer '+env['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
readback=[]
for i,(after,reason) in fixes.items():
 x=byrow[i];url='https://rest.api.transifex.com/resource_translations/'+x['translation_id']
 g=s.get(url,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];live=(a.get('strings') or {}).get('other','')
 old_after=x['after']
 if live==x['after']:
  pr=s.patch(url,json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':{'other':after},'reviewed':True}}},timeout=60);pr.raise_for_status()
 elif live!=after:raise RuntimeError(f"Current value conflict at row {i}: {live!r}")
 g=s.get(url,timeout=60);g.raise_for_status();a=g.json()['data']['attributes'];got=(a.get('strings') or {}).get('other','')
 if got!=after or a.get('reviewed') is not True:raise RuntimeError(f"Readback mismatch row {i}")
 rows[i-1]['target']={'other':got};rows[i-1]['reviewed_flag']=True
 x['after']=after;x['rationale']=reason;x['decision']='change'
 readback.append({'row':i,'translation_id':x['translation_id'],'before':x['before'],'superseded_iteration':old_after,'after':after,'readback':got,'verified':True,'reviewed_status_readback_verified':True,'rationale':reason})
review['changes_proposed']=sum(x['decision']=='change' for x in review['rows']);reviewfile.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
snapshot_path.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
readfile=root/'line-review-1151-1200-readback.json';d=json.loads(readfile.read_text());old={x['row']:x for x in d['changes']}
for x in readback:old[x['row']].update(x)
d['changes']=[old[i] for i in sorted(old)];d['rows_read_back']=len(d['changes']);d['verified']=len(d['changes']);d['reviewed_status_verified']=len(d['changes']);d['patches_sent']=21;d['patches_sent_in_initial_run']=15;d['patches_sent_in_refinement']=6
readfile.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
# Regenerate the plural-aware QA PO and checker input from final API readback values.
import polib
po=polib.POFile();po.metadata={'Project-Id-Version':'0 A.D.','Language':'sv_SE','Plural-Forms':'nplurals=2; plural=(n != 1);','PO-Revision-Date':'2026-12-17 00:00+0000','Last-Translator':'Swedish review team','Language-Team':'Swedish <sv@li.org>','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit'}
targets=[]
for i in range(1151,1201):
 r=rows[i-1];x=byrow[i];src=r.get('source') or {};tgt=r.get('target') or {}
 if len(src)>1:e=polib.POEntry(msgctxt=r['resource_string_id'],msgid=src['one'],msgid_plural=src['other'],msgstr_plural={0:tgt['one'],1:tgt['other']})
 else:e=polib.POEntry(msgctxt=r['resource_string_id'],msgid=src.get('other',''),msgstr=tgt.get('other',''))
 if '%(' in (src.get('other') or ''):e.flags.append('python-format')
 po.append(e)
 if x['decision']=='change':
  if len(src)>1:targets.extend(tgt[k] for k in ('one','other'))
  else:targets.append(tgt['other'])
po.save(str(root/'batch-1151-1200.sv.po'));(root/'batch-1151-targets.txt').write_text('\n'.join(targets)+'\n')
print(json.dumps({'refined_rows':len(readback),'final_corrected_rows':len(d['changes']),'readback_verified':len(readback),'reviewed_status_verified':len(readback)}))
