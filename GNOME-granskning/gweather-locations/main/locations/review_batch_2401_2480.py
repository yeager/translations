from pathlib import Path
import json, subprocess
import polib
b=Path(__file__).parent
pfile=b/'gweather-locations.main.sv.reviewed.po'
po=polib.pofile(str(pfile))
fixes={2416:('Fès','Fes','Svenskt namn enligt EU-rådets Utländska namn på svenska.'),2418:('Meknès','Meknes','Svensk stavning enligt EU-rådets Utländska namn på svenska.'),2420:('Nouaceur','Nouaseur','Rättade källans felstavning av ortnamnet Nouaceur.'),2421:('Ouarzazate','Ouarzazat','Rättade källans förkortade stavning till ortens korrekta namn.'),2424:('Tanger','Tangier','Använde lokal och svensk ortnamnsform; upstream-kommentaren anger uttryckligen Tanger.'),2425:('Tétouan','Tetouan','Svensk stavning enligt EU-rådets Utländska namn på svenska.'),2433:('Yangon','Rangoon','Använde ortens aktuella namn i stället för det engelska historiska namnet; upstream-kommentaren anger Yangon som lokalt namn.'),2473:('Haag','The Hague','Använde etablerat svenskt namn på staden.')}
changed=[]
for i in range(2401,2481):
 e=po[i-1]
 if i in fixes:
  new,old,reason=fixes[i]
  assert e.msgstr==old,(i,e.msgid,e.msgstr,old)
  e.msgstr=new
  changed.append({'index':i,'msgid':e.msgid,'context':e.msgctxt or None,'old':old,'new':new,'reason':reason})
po.metadata['PO-Revision-Date']='2026-12-05 04:00+0000'
po.save(str(pfile))
rp=b/'review-changes.json'
r=json.loads(rp.read_text(encoding='utf-8'))
r['reviewed_entry_indices']=sorted(set(r['reviewed_entry_indices'])|set(range(2401,2481)))
r['reviewed_unique_entries']=2480
r['remaining_entries']=4927-2480
r['corrected_existing']+=len(changed)
r['actual_changed_entries']+=len(changed)
r['changed_entries']=r['actual_changed_entries']
r['changes'].extend([{**x,'batch':'2401-2480'} for x in changed])
r['reviewed_ranges'].append({'start':2401,'end':2480,'status':'radgranskad mot aktuell POT och upstream-data'})
r['batch_2401_2480']={'reviewed_rows':80,'new_translations':0,'corrected_existing':len(changed),'changed_indices':[x['index'] for x in changed],'tm_exact_matches':77,'tm_matches_reviewed_manually':True,'source':'latest POT, upstream Locations.xml, manually checked GNOME TM, EU Council Swedish toponyms guide and current place-name forms'}
r['updated']='2026-12-05'
rp.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (b/'gweather-locations.main.sv.review.diff').open('w',encoding='utf-8') as f:
 subprocess.run(['diff','-u','--label','original','--label','reviewed',str(b/'gweather-locations.main.sv.original.po'),str(pfile)],stdout=f,check=False)
with (b/'review-audit-2026-12-05.tsv').open('a',encoding='utf-8') as f:
 for i in range(2401,2481):
  e=po[i-1];c=next((x for x in changed if x['index']==i),None)
  if c: old,new,state,note=c['old'],c['new'],'Korrigerad',c['reason']
  else: old=new=e.msgstr;state='Granskad – oförändrad';note='Ortnamnet jämfört med aktuell POT, upstream-kommentarer, manuellt kontrollerad GNOME-TM och svensk ortnamnspraxis.'
  f.write(f'{i}\t{e.msgid}\t{old}\t{new}\t{state}\t{note}\n')
print(json.dumps({'batch':'2401-2480','reviewed_rows':80,'corrected_existing':len(changed),'changes':changed,'reviewed_total':2480,'remaining':2527-80},ensure_ascii=False,indent=2))
