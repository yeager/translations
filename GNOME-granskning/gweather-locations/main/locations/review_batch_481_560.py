import csv, json, re
from datetime import datetime, timezone
from pathlib import Path
import polib

base=Path(__file__).parent
po_path=base/'gweather-locations.main.sv.reviewed.po'; original_path=base/'gweather-locations.main.sv.original.po'
p=polib.pofile(str(po_path)); original=polib.pofile(str(original_path))
entries=[e for e in p if not e.obsolete and (e.msgid or e.msgid_plural)]; orig_entries=[e for e in original if not e.obsolete and (e.msgid or e.msgid_plural)]
assert len(entries)==len(orig_entries)==4927
changes={
 507: ('Michoacán','Återställ accenten i det mexikanska delstatsnamnet.'),
 523: ('Yucatán','Återställ accenten i det mexikanska delstatsnamnet.'),
 536: ('Kyjiv','Tillämpa Isofs aktuella svenska rekommendation för Ukrainas huvudstad; den äldre formen Kiev ersätts av Kyjiv.'),
 537: ('Kyjiv oblast','Tillämpa svensk translitterering av det ukrainska namnet Kyiv; Isof rekommenderar Kyjiv.'),
 541: ('Odesa oblast','Tillämpa Isofs aktuella svenska rekommendation Odesa i stället för den äldre formen Odessa.'),
}
lines=po_path.read_text(encoding='utf-8').splitlines(keepends=True); audits=[]; new=0; corrected=0
for i in range(481,561):
 e=entries[i-1]; before=orig_entries[i-1].msgstr; old=e.msgstr
 if i in changes:
  target,note=changes[i]; assert old!=target,(i,e.msgid,old,target)
  if before==e.msgid: new+=1; status='Ny översättning'
  else: corrected+=1; status='Rättad'
  start=e.linenum-1; nxt=entries[i] if i<len(entries) else None; end=nxt.linenum-1 if nxt else len(lines)
  hits=[j for j in range(start,end) if re.match(r'^msgstr\s+"',lines[j])]
  if len(hits)!=1: raise SystemExit(f'Expected one simple msgstr for entry {i}; got {hits}')
  escaped=target.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n'); lines[hits[0]]=f'msgstr "{escaped}"\n'
 else:
  target=old; note='Namnformen kontrollerad mot aktuell POT-kommentar, upstream Locations.xml och manuellt kontrollerad svensk TM; etablerad svensk form eller officiell lokal stavning behålls.'; status='Granskad – oförändrad'
 audits.append([str(i),e.msgctxt or '',e.msgid,old,target,status,note])
text=''.join(lines); text=re.sub(r'"PO-Revision-Date: [^"\\]*(?:\\n)"',lambda m:'"PO-Revision-Date: '+datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M+0000')+'\\n"',text,count=1); po_path.write_text(text,encoding='utf-8')
with (base/'review-audit-2026-12-05.tsv').open('a',encoding='utf-8',newline='') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(audits)
rp=base/'review-changes.json'; review=json.loads(rp.read_text(encoding='utf-8')); indices=set(review.get('reviewed_entry_indices',[]))|set(range(481,561)); review['reviewed_entry_indices']=sorted(indices);review['reviewed_unique_entries']=len(indices);review['remaining_entries']=4927-len(indices);review['new_translations']=review.get('new_translations',0)+new;review['corrected_existing']=review.get('corrected_existing',0)+corrected
review['batch_481_560']={'reviewed_rows':80,'new_translations':new,'corrected_existing':corrected,'changed_indices':list(changes),'tm_matches_checked_manually':True,'source':'latest POT, upstream Locations.xml, Isof Swedish place-name recommendations, and manually checked Swedish TM'}
for i in changes:
 e=entries[i-1]; old=e.msgstr; target,note=changes[i]; review['changes'].append({'index':i,'msgid':e.msgid,'context':e.msgctxt or None,'old':old,'new':target,'reason':note,'batch':'481-560'})
review['updated']='2026-12-05'; rp.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'reviewed_rows':80,'new_translations':new,'corrected_existing':corrected,'batch_changes':len(changes),'reviewed_unique_entries':len(indices),'remaining_entries':4927-len(indices)},ensure_ascii=False))
