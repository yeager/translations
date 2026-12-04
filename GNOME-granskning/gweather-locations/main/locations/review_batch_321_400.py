import csv, json, re
from datetime import datetime, timezone
from pathlib import Path
import polib

base=Path(__file__).parent
po_path=base/'gweather-locations.main.sv.reviewed.po'
original_path=base/'gweather-locations.main.sv.original.po'
p=polib.pofile(str(po_path)); original=polib.pofile(str(original_path))
entries=[e for e in p if not e.obsolete and (e.msgid or e.msgid_plural)]
orig_entries=[e for e in original if not e.obsolete and (e.msgid or e.msgid_plural)]
assert len(entries)==len(orig_entries)==4927
changes={
 322: ('Ecuadors fastland','Källkommentaren skiljer Ecuadors fastland från Galápagosöarna; genitivformen är idiomatisk svenska.'),
 323: ('Galápagosöarna','Återställ den etablerade spanska accenten i Galápagos.'),
 328: ('Portugals fastland','Källkommentaren skiljer Portugals fastland från Azorerna; genitivformen är idiomatisk svenska.'),
 342: ('Spaniens fastland','Källkommentaren skiljer Spaniens fastland från Kanarieöarna; genitivformen är idiomatisk svenska.'),
 344: ('Stillahavstid','Etablerad svensk beteckning för Pacific Time i tidszonssammanhang.'),
 345: ('Bergstid','Etablerad svensk beteckning för Mountain Time i tidszonssammanhang.'),
 346: ('Bergstid, ingen sommartid (nordöstra British Columbia)','DST betyder sommartid; källkommentaren anger att regionen inte använder sommartid.'),
 348: ('Central tid, ingen sommartid (Saskatchewan)','DST betyder sommartid; källkommentaren anger att regionen inte använder sommartid.'),
 350: ('Östlig tid, ingen sommartid (Southampton Island med flera)','DST och etc. översätts; egennamnet Southampton Island behålls.'),
 351: ('Atlantisk tid, ingen sommartid (östra Québec)','DST och riktningen översätts; Quebec återges med den franska namnformen Québec.'),
 353: ('Hawaii–Aleutisk tid (Aleuterna)','Översätt tidszonsnamnet och använd den etablerade svenska geografiska namnformen Aleuterna.'),
 354: ('Hawaii–Aleutisk tid, ingen sommartid (Hawaii)','Översätt tidszonsnamnet och DST; egennamnet Hawaii behålls.'),
 355: ('Alaska-tid','Översätt den generiska tidszonsleden; Alaska är egennamn.'),
 356: ('Bergstid, ingen sommartid (Arizona)','Etablerad svensk tidszonsterm; DST betyder sommartid.'),
 376: ('Amapá','Återställ diakritiken i det brasilianska delstatsnamnet.'),
 379: ('Ceará','Återställ diakritiken i det brasilianska delstatsnamnet.'),
 382: ('Goiás','Återställ diakritiken i det brasilianska delstatsnamnet.'),
 387: ('Paraná','Återställ diakritiken i det brasilianska delstatsnamnet.'),
 389: ('Pará','Återställ diakritiken i det brasilianska delstatsnamnet.'),
 400: ('Tocantins','Upstream Locations.xml och den senaste POT har stavningen “Tocantis” i den här delstatsposten, men det officiella brasilianska delstatsnamnet är Tocantins; korrigera det uppenbara källfelet i måltexten.'),
}
lines=po_path.read_text(encoding='utf-8').splitlines(keepends=True)
audit_rows=[]; new_count=0; corrected_count=0
for i in range(321,401):
 e=entries[i-1]; before=orig_entries[i-1].msgstr; old=e.msgstr
 if i in changes:
  new,note=changes[i]
  assert old != new, (i,e.msgid,old,new)
  if before==e.msgid: new_count+=1; status='Ny översättning'
  else: corrected_count+=1; status='Rättad'
  start=e.linenum-1
  next_entry=entries[i] if i<len(entries) else None
  end=(next_entry.linenum-1) if next_entry else len(lines)
  hits=[j for j in range(start,end) if re.match(r'^msgstr\s+"',lines[j])]
  if len(hits)!=1: raise SystemExit(f'Expected one simple msgstr for entry {i}; got {hits}')
  escaped=new.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')
  lines[hits[0]]=f'msgstr "{escaped}"\n'
 else:
  new=old; note='Tidszons-, regions- eller ortnamnet kontrollerat mot aktuell POT-kommentar, upstream Locations.xml och manuellt kontrollerad svensk TM; egennamn behålls där svensk exonym saknas.'
  status='Granskad – oförändrad'
 audit_rows.append([str(i),e.msgctxt or '',e.msgid,old,new,status,note])
text=''.join(lines)
text=re.sub(r'"PO-Revision-Date: [^"\\]*(?:\\n)"',lambda m:'"PO-Revision-Date: '+datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M+0000')+'\\n"',text,count=1)
po_path.write_text(text,encoding='utf-8')
with (base/'review-audit-2026-12-04.tsv').open('a',encoding='utf-8',newline='') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(audit_rows)
review_path=base/'review-changes.json'; review=json.loads(review_path.read_text(encoding='utf-8'))
indices=set(review.get('reviewed_entry_indices',[]))|set(range(321,401))
review['reviewed_entry_indices']=sorted(indices); review['reviewed_unique_entries']=len(indices); review['remaining_entries']=4927-len(indices)
review['new_translations']=review.get('new_translations',0)+new_count
review['corrected_existing']=review.get('corrected_existing',0)+corrected_count
review['batch_321_400']={'reviewed_rows':80,'new_translations':new_count,'corrected_existing':corrected_count,'changed_indices':list(changes),'tm_matches_checked_manually':True,'source':'latest POT comments, upstream Locations.xml, Swedish official place-name references and manually checked Swedish TM'}
for i in changes:
 e=entries[i-1]; old=e.msgstr; new,note=changes[i]
 review['changes'].append({'index':i,'msgid':e.msgid,'context':e.msgctxt or None,'old':old,'new':new,'reason':note,'batch':'321-400'})
review_path.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'reviewed_rows':80,'new_translations':new_count,'corrected_existing':corrected_count,'batch_changes':len(changes),'reviewed_unique_entries':len(indices),'remaining_entries':4927-len(indices)},ensure_ascii=False))
