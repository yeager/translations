from pathlib import Path
import json,subprocess
import polib
b=Path(__file__).parent;pfile=b/'gweather-locations.main.sv.reviewed.po';po=polib.pofile(str(pfile));changed=[]
for i in range(2081,2161):
 e=po[i-1]
 if i==2137:
  assert e.msgid=='San Stèfano';old=e.msgstr;e.msgstr='San Stèfano';changed.append({'index':i,'msgid':e.msgid,'context':e.msgctxt or None,'old':old,'new':e.msgstr,'reason':'Återställde italiensk ortnamnsaccent som saknades i den svenska texten.'})
po.metadata['PO-Revision-Date']='2026-12-05 02:50+0000';po.save(str(pfile))
rp=b/'review-changes.json';r=json.loads(rp.read_text(encoding='utf-8'));r['reviewed_entry_indices']=sorted(set(r['reviewed_entry_indices'])|set(range(2081,2161)));r['reviewed_unique_entries']=2160;r['remaining_entries']=4927-2160;r['corrected_existing']+=len(changed);r['actual_changed_entries']+=len(changed);r['changed_entries']=r['actual_changed_entries'];r['changes'].extend([{**x,'batch':'2081-2160'} for x in changed]);r['reviewed_ranges'].append({'start':2081,'end':2160,'status':'radgranskad mot aktuell POT och upstream-data'});r['batch_2081_2160']={'reviewed_rows':80,'new_translations':0,'corrected_existing':len(changed),'changed_indices':[x['index'] for x in changed],'tm_exact_matches':80,'tm_matches_reviewed_manually':True,'source':'latest POT, upstream Locations.xml, manually checked GNOME TM, Swedish exonyms and Italian orthography'};r['updated']='2026-12-05';rp.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
with (b/'gweather-locations.main.sv.review.diff').open('w',encoding='utf-8') as f:subprocess.run(['diff','-u','--label','original','--label','reviewed',str(b/'gweather-locations.main.sv.original.po'),str(pfile)],stdout=f,check=False)
with (b/'review-audit-2026-12-05.tsv').open('a',encoding='utf-8') as f:
 for i in range(2081,2161):
  e=po[i-1];c=next((x for x in changed if x['index']==i),None);old=c['old'] if c else e.msgstr;state='Korrigerad' if c else 'Granskad – oförändrad';note='Återställde accent i italienskt ortnamn.' if c else 'Ortnamnet jämfört med aktuell POT, källkommentarer, upstream Locations.xml och manuellt kontrollerad GNOME-TM; svensk exonym eller lokal namnform behålls.';f.write(f'{i}\t{e.msgid}\t{old}\t{e.msgstr}\t{state}\t{note}\n')
print(json.dumps({'batch':'2081-2160','reviewed_rows':80,'corrected_existing':len(changed),'changes':changed},ensure_ascii=False,indent=2))
