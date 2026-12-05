from pathlib import Path
import json,subprocess
import polib
b=Path(__file__).parent;pfile=b/'gweather-locations.main.sv.reviewed.po';po=polib.pofile(str(pfile));active=[e for e in po if not e.obsolete]
fixes={2649:('Água de Pena','Agua de Pena','Återställde portugisiskt diakritiskt tecken enligt källans ortnamn.'),2652:('Rafael Hernández','Rafael Hernandez','Återställde personnamnets spanska accent i ortnamnet.')};changed=[]
for i in range(2641,2721):
 e=active[i-1]
 if i in fixes:
  new,old,reason=fixes[i];assert e.msgstr==old,(i,e.msgid,e.msgstr);e.msgstr=new;changed.append({'index':i,'msgid':e.msgid,'context':e.msgctxt or None,'old':old,'new':new,'reason':reason})
po.metadata['PO-Revision-Date']='2026-12-05 04:45+0000';po.save(str(pfile))
rp=b/'review-changes.json';r=json.loads(rp.read_text());r['reviewed_entry_indices']=sorted(set(r['reviewed_entry_indices'])|set(range(2641,2721)));r['reviewed_unique_entries']=2720;r['remaining_entries']=4927-2720;r['corrected_existing']+=len(changed);r['actual_changed_entries']+=len(changed);r['changed_entries']=r['actual_changed_entries'];r['changes'].extend([{**x,'batch':'2641-2720'} for x in changed]);r['reviewed_ranges'].append({'start':2641,'end':2720,'status':'radgranskad mot aktuell POT och upstream-data'});r['batch_2641_2720']={'reviewed_rows':80,'new_translations':0,'corrected_existing':len(changed),'changed_indices':[x['index'] for x in changed],'tm_exact_matches':80,'tm_matches_reviewed_manually':True,'source':'latest POT, upstream Locations.xml and manually checked GNOME TM'};r['updated']='2026-12-05';rp.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
with (b/'gweather-locations.main.sv.review.diff').open('w',encoding='utf-8') as f:subprocess.run(['diff','-u','--label','original','--label','reviewed',str(b/'gweather-locations.main.sv.original.po'),str(pfile)],stdout=f,check=False)
with (b/'review-audit-2026-12-05.tsv').open('a',encoding='utf-8') as f:
 for i in range(2641,2721):
  e=active[i-1];c=next((x for x in changed if x['index']==i),None)
  if c:old,new,state,note=c['old'],c['new'],'Korrigerad',c['reason']
  else:old=new=e.msgstr;state='Granskad – oförändrad';note='Ortnamnet jämfört med aktuell POT, upstream-kommentarer och manuellt kontrollerad TM.'
  f.write(f'{i}\t{e.msgid}\t{old}\t{new}\t{state}\t{note}\n')
print(json.dumps({'batch':'2641-2720','reviewed_rows':80,'corrected_existing':len(changed),'changes':changed,'reviewed_total':2720,'remaining':2207},ensure_ascii=False,indent=2))
