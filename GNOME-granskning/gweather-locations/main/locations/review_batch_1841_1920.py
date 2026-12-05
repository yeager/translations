from pathlib import Path
import json, subprocess
import polib
base=Path(__file__).parent
pofile=base/'gweather-locations.main.sv.reviewed.po'
po=polib.pofile(str(pofile))
changes={'Bangalore':'Bengaluru','Benares':'Varanasi','Banjar Baru':'Banjarbaru'}
review=json.loads((base/'review-changes.json').read_text(encoding='utf-8'))
rows=[]
for i in range(1841,1921):
 e=po[i-1]; old=e.msgstr; new=changes.get(e.msgid,old)
 if new!=old:
  e.msgstr=new
  reason={'Bangalore':'Källkommentaren anger att Bengaluru är det nya namnet.','Benares':'Källkommentaren anger att Benares är det traditionella engelska namnet; aktuell form är Varanasi.','Banjar Baru':'Stadens officiella namn skrivs Banjarbaru, utan mellanrum.'}[e.msgid]
  rows.append({'index':i,'msgid':e.msgid,'context':e.msgctxt or None,'old':old,'new':new,'reason':reason})
po.metadata['PO-Revision-Date']='2026-12-05 02:20+0000'; po.save(str(pofile))
review['reviewed_entry_indices']=sorted(set(review['reviewed_entry_indices'])|set(range(1841,1921)))
review['reviewed_unique_entries']=1920; review['remaining_entries']=4927-1920
review['corrected_existing']=int(review['corrected_existing'])+len(rows)
review['actual_changed_entries']=int(review['actual_changed_entries'])+len(rows); review['changed_entries']=review['actual_changed_entries']
review['changes'].extend([{**x,'batch':'1841-1920'} for x in rows])
review['reviewed_ranges'].append({'start':1841,'end':1920,'status':'radgranskad mot aktuell POT och upstream-data'})
review['batch_1841_1920']={'reviewed_rows':80,'new_translations':0,'corrected_existing':len(rows),'changed_indices':[x['index'] for x in rows],'tm_exact_matches':80,'tm_matches_reviewed_manually':True,'source':'latest POT, upstream Locations.xml, manually checked GNOME TM, GNOME source comments and official municipal/government names'}
review['updated']='2026-12-05'
(base/'review-changes.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
subprocess.run(['diff','-u','--label','original','--label','reviewed',str(base/'gweather-locations.main.sv.original.po'),str(pofile)],stdout=(base/'gweather-locations.main.sv.review.diff').open('w',encoding='utf-8'),check=False)
notes={'Bangalore':'Källkommentaren anger Bengaluru som det nya namnet; aktuell namnform kontrollerad mot Karnataka-regeringens källa.','Benares':'Källkommentaren anger att Benares är ett traditionellt engelskt namn; Varanasi används av distriktets officiella webbplats.','Banjar Baru':'Officiella kommunala källor skriver namnet Banjarbaru i ett ord.'}
with (base/'review-audit-2026-12-05.tsv').open('a',encoding='utf-8') as f:
 for i in range(1841,1921):
  e=po[i-1]; ch=next((x for x in rows if x['index']==i),None); old=ch['old'] if ch else e.msgstr
  state='Korrigerad' if ch else 'Granskad – oförändrad'
  note=notes.get(e.msgid,'Ortnamnet jämfört med aktuell POT, källkommentarer, upstream Locations.xml och manuellt kontrollerad GNOME-TM; lokal eller etablerad svensk namnform behålls.')
  f.write(f'{i}\t{e.msgid}\t{old}\t{e.msgstr}\t{state}\t{note}\n')
print(json.dumps({'batch':'1841-1920','corrected_existing':len(rows),'changed_indices':[x['index'] for x in rows],'corrected':rows},ensure_ascii=False,indent=2))
