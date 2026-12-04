import csv,json,re
from datetime import datetime,timezone
from pathlib import Path
import polib
base=Path(__file__).parent; po_path=base/'gweather-locations.main.sv.reviewed.po'; orig_path=base/'gweather-locations.main.sv.original.po'
p=polib.pofile(str(po_path)); orig=polib.pofile(str(orig_path)); es=[e for e in p if not e.obsolete and (e.msgid or e.msgid_plural)]; oldes=[e for e in orig if not e.obsolete and (e.msgid or e.msgid_plural)]; assert len(es)==len(oldes)==4927
changes={608:('West Virginia','Delstatens officiella engelska namn är West Virginia; ”West Wirginia” är en felstavning. Utrikes namnbok anger att amerikanska delstatsnamn normalt behålls på engelska.')}
lines=po_path.read_text(encoding='utf-8').splitlines(keepends=True); audits=[]; new=corrected=0
for i in range(561,641):
 e=es[i-1]; before=oldes[i-1].msgstr; old=e.msgstr
 if i in changes:
  target,note=changes[i]; assert old!=target
  if before==e.msgid: new+=1; status='Ny översättning'
  else: corrected+=1; status='Rättad'
  start=e.linenum-1; end=es[i].linenum-1 if i<len(es) else len(lines); hits=[j for j in range(start,end) if re.match(r'^msgstr\s+"',lines[j])]
  if len(hits)!=1: raise SystemExit(f'Expected one simple msgstr for {i}: {hits}')
  lines[hits[0]]=f'msgstr "{target}"\n'
 else:
  target=old; note='Namnformen kontrollerad mot källkommentar, upstream Locations.xml och manuellt kontrollerad svensk TM; etablerad lokal eller svensk namnform behålls.'; status='Granskad – oförändrad'
 audits.append([str(i),e.msgctxt or '',e.msgid,old,target,status,note])
text=''.join(lines); text=re.sub(r'"PO-Revision-Date: [^"\\]*(?:\\n)"',lambda m:'"PO-Revision-Date: '+datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M+0000')+'\\n"',text,count=1); po_path.write_text(text,encoding='utf-8')
with (base/'review-audit-2026-12-05.tsv').open('a',encoding='utf-8',newline='') as f: csv.writer(f,delimiter='\t',lineterminator='\n').writerows(audits)
rp=base/'review-changes.json'; r=json.loads(rp.read_text()); indices=set(r['reviewed_entry_indices'])|set(range(561,641)); r.update({'reviewed_entry_indices':sorted(indices),'reviewed_unique_entries':len(indices),'remaining_entries':4927-len(indices),'new_translations':r.get('new_translations',0)+new,'corrected_existing':r.get('corrected_existing',0)+corrected,'updated':'2026-12-05'}); r['batch_561_640']={'reviewed_rows':80,'new_translations':new,'corrected_existing':corrected,'changed_indices':list(changes),'tm_matches_checked_manually':True,'source':'latest POT, upstream Locations.xml, Swedish foreign-name guidance and manually checked Swedish TM'}
for i in changes:
 e=es[i-1]; old=e.msgstr; target,note=changes[i]; r['changes'].append({'index':i,'msgid':e.msgid,'context':e.msgctxt or None,'old':old,'new':target,'reason':note,'batch':'561-640'})
rp.write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n'); print(json.dumps({'reviewed_rows':80,'new_translations':new,'corrected_existing':corrected,'reviewed_unique_entries':len(indices),'remaining_entries':4927-len(indices)},ensure_ascii=False))
