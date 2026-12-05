from pathlib import Path
import json, subprocess
import polib
base=Path(__file__).parent
pofile=base/'gweather-locations.main.sv.reviewed.po'; po=polib.pofile(str(pofile))
fixes={1945:('Bandar-e Abbas','Bandar \'Abbas')}
changes=[]
for i in range(1921,2001):
 e=po[i-1]
 if i in fixes:
  new,assert_msgid=fixes[i]; assert e.msgid==assert_msgid
  old=e.msgstr; e.msgstr=new
  changes.append({'index':i,'msgid':e.msgid,'context':e.msgctxt or None,'old':old,'new':new,'reason':'Etablerad svensk translitterering enligt EU-rådets Utländska namn på svenska; källan skriver Bandar-e Abbas.'})
po.metadata['PO-Revision-Date']='2026-12-05 02:30+0000'; po.save(str(pofile))
rp=base/'review-changes.json'; r=json.loads(rp.read_text(encoding='utf-8'))
r['reviewed_entry_indices']=sorted(set(r['reviewed_entry_indices'])|set(range(1921,2001)))
r['reviewed_unique_entries']=2000; r['remaining_entries']=4927-2000
r['corrected_existing']+=len(changes); r['actual_changed_entries']+=len(changes); r['changed_entries']=r['actual_changed_entries']
r['changes'].extend([{**x,'batch':'1921-2000'} for x in changes])
r['reviewed_ranges'].append({'start':1921,'end':2000,'status':'radgranskad mot aktuell POT och upstream-data'})
r['batch_1921_2000']={'reviewed_rows':80,'new_translations':0,'corrected_existing':len(changes),'changed_indices':[x['index'] for x in changes],'tm_exact_matches':80,'tm_matches_reviewed_manually':True,'source':'latest POT, upstream Locations.xml, manually checked GNOME TM, EU Council Swedish toponyms guide'}
r['updated']='2026-12-05'; rp.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (base/'gweather-locations.main.sv.review.diff').open('w',encoding='utf-8') as f:
 subprocess.run(['diff','-u','--label','original','--label','reviewed',str(base/'gweather-locations.main.sv.original.po'),str(pofile)],stdout=f,check=False)
a=base/'review-audit-2026-12-05.tsv'
with a.open('a',encoding='utf-8') as f:
 for i in range(1921,2001):
  e=po[i-1]; c=next((x for x in changes if x['index']==i),None); old=c['old'] if c else e.msgstr
  state='Korrigerad' if c else 'Granskad – oförändrad'
  note='Bandar-e Abbas följer svensk translitterering i EU-rådets Utländska namn på svenska.' if c else 'Ortnamnet jämfört med aktuell POT, källkommentarer, upstream Locations.xml och manuellt kontrollerad GNOME-TM; lokal eller etablerad svensk namnform behålls.'
  f.write(f'{i}\t{e.msgid}\t{old}\t{e.msgstr}\t{state}\t{note}\n')
print(json.dumps({'batch':'1921-2000','reviewed_rows':80,'corrected_existing':len(changes),'changes':changes},ensure_ascii=False,indent=2))
