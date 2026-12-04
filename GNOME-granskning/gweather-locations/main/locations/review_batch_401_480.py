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
 413: ('Yukon','Upstreamkommentaren säger uttryckligen att namnet ska ändras till Yukon; även Kanadas aktuella officiella namn är Yukon, inte Yukon Territory.'),
 415: ('Peking','Utrikes namnbok anger den etablerade svenska exonymen Peking för Beijing; posten gäller den kinesiska delstatskommunen med samma namn.'),
}
lines=po_path.read_text(encoding='utf-8').splitlines(keepends=True)
audit_rows=[]; new_count=0; corrected_count=0
for i in range(401,481):
 e=entries[i-1]; before=orig_entries[i-1].msgstr; old=e.msgstr
 if i in changes:
  new,note=changes[i]; assert old!=new,(i,e.msgid,old,new)
  if before==e.msgid: new_count+=1; status='Ny översättning'
  else: corrected_count+=1; status='Rättad'
  start=e.linenum-1; nxt=entries[i] if i<len(entries) else None; end=nxt.linenum-1 if nxt else len(lines)
  hits=[j for j in range(start,end) if re.match(r'^msgstr\s+"',lines[j])]
  if len(hits)!=1: raise SystemExit(f'Expected one simple msgstr for entry {i}; got {hits}')
  escaped=new.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n')
  lines[hits[0]]=f'msgstr "{escaped}"\n'
 else:
  new=old; note='Ort- eller regionnamnet kontrollerat mot POT-kommentar, upstream Locations.xml och manuellt kontrollerad TM; lokalt namn eller etablerad svensk form behålls.'; status='Granskad – oförändrad'
 audit_rows.append([str(i),e.msgctxt or '',e.msgid,old,new,status,note])
text=''.join(lines)
text=re.sub(r'"PO-Revision-Date: [^"\\]*(?:\\n)"',lambda m:'"PO-Revision-Date: '+datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M+0000')+'\\n"',text,count=1)
po_path.write_text(text,encoding='utf-8')
with (base/'review-audit-2026-12-05.tsv').open('a',encoding='utf-8',newline='') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(audit_rows)
review_path=base/'review-changes.json'; review=json.loads(review_path.read_text(encoding='utf-8'))
indices=set(review.get('reviewed_entry_indices',[]))|set(range(401,481))
review['reviewed_entry_indices']=sorted(indices); review['reviewed_unique_entries']=len(indices); review['remaining_entries']=4927-len(indices)
review['new_translations']=review.get('new_translations',0)+new_count; review['corrected_existing']=review.get('corrected_existing',0)+corrected_count
review['batch_401_480']={'reviewed_rows':80,'new_translations':new_count,'corrected_existing':corrected_count,'changed_indices':list(changes),'tm_matches_checked_manually':True,'source':'latest GNOME POT, upstream Locations.xml, Utrikes namnbok and official Government of Canada naming guidance'}
for i in changes:
 e=entries[i-1]; old=e.msgstr; new,note=changes[i]
 review['changes'].append({'index':i,'msgid':e.msgid,'context':e.msgctxt or None,'old':old,'new':new,'reason':note,'batch':'401-480'})
review['updated']='2026-12-05'
review_path.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'reviewed_rows':80,'new_translations':new_count,'corrected_existing':corrected_count,'batch_changes':len(changes),'reviewed_unique_entries':len(indices),'remaining_entries':4927-len(indices)},ensure_ascii=False))
