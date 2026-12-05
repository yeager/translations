from pathlib import Path
import json,subprocess
import polib
b=Path(__file__).parent; pfile=b/'gweather-locations.main.sv.reviewed.po'; po=polib.pofile(str(pfile))
fixes={2074:('Forlì','Forlì'),2076:('Genua','Genoa')}; changed=[]
for i in range(2001,2081):
 e=po[i-1]
 if i in fixes:
  new,src=fixes[i]; assert e.msgid==src
  old=e.msgstr; e.msgstr=new
  reason='Återställde italiensk diakritisk stavning.' if src=='Forli' else 'Använde etablerat svenskt ortnamn enligt EU-rådets Utländska namn på svenska.'
  changed.append({'index':i,'msgid':src,'context':e.msgctxt or None,'old':old,'new':new,'reason':reason})
po.metadata['PO-Revision-Date']='2026-12-05 02:40+0000'; po.save(str(pfile))
rp=b/'review-changes.json'; r=json.loads(rp.read_text(encoding='utf-8')); r['reviewed_entry_indices']=sorted(set(r['reviewed_entry_indices'])|set(range(2001,2081)))
r['reviewed_unique_entries']=2080;r['remaining_entries']=4927-2080;r['corrected_existing']+=len(changed);r['actual_changed_entries']+=len(changed);r['changed_entries']=r['actual_changed_entries']
r['changes'].extend([{**x,'batch':'2001-2080'} for x in changed]);r['reviewed_ranges'].append({'start':2001,'end':2080,'status':'radgranskad mot aktuell POT och upstream-data'})
r['batch_2001_2080']={'reviewed_rows':80,'new_translations':0,'corrected_existing':len(changed),'changed_indices':[x['index'] for x in changed],'tm_exact_matches':80,'tm_matches_reviewed_manually':True,'source':'latest POT, upstream Locations.xml, manually checked GNOME TM, EU Council Swedish toponyms guide'}
r['updated']='2026-12-05';rp.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (b/'gweather-locations.main.sv.review.diff').open('w',encoding='utf-8') as f:subprocess.run(['diff','-u','--label','original','--label','reviewed',str(b/'gweather-locations.main.sv.original.po'),str(pfile)],stdout=f,check=False)
notes={'2074':'Återställde accenten i italienska Forlì.','2076':'Använde svensk exonym Genua enligt EU-rådets Utländska namn på svenska.'}
with (b/'review-audit-2026-12-05.tsv').open('a',encoding='utf-8') as f:
 for i in range(2001,2081):
  e=po[i-1]; c=next((x for x in changed if x['index']==i),None); old=c['old'] if c else e.msgstr; state='Korrigerad' if c else 'Granskad – oförändrad'
  note=notes[str(i)] if str(i) in notes else 'Ortnamnet jämfört med aktuell POT, källkommentarer, upstream Locations.xml och manuellt kontrollerad GNOME-TM; lokal eller etablerad svensk namnform behålls.'
  f.write(f'{i}\t{e.msgid}\t{old}\t{e.msgstr}\t{state}\t{note}\n')
print(json.dumps({'batch':'2001-2080','reviewed_rows':80,'corrected_existing':len(changed),'changes':changed},ensure_ascii=False,indent=2))
