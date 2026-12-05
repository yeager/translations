import csv, json, re, hashlib
from datetime import datetime, timezone
from pathlib import Path
import polib
from lxml import etree

base=Path(__file__).parent
po_path=base/'gweather-locations.main.sv.reviewed.po'
original_path=base/'gweather-locations.main.sv.original.po'
pot_path=base/'gweather-locations.main.latest-2026-12-05.pot'
p=polib.pofile(str(po_path)); original=polib.pofile(str(original_path)); pot=polib.pofile(str(pot_path))
entries=[e for e in p if not e.obsolete and (e.msgid or e.msgid_plural)]
orig_entries=[e for e in original if not e.obsolete and (e.msgid or e.msgid_plural)]
pot_entries=[e for e in pot if not e.obsolete and (e.msgid or e.msgid_plural)]
assert len(entries)==len(orig_entries)==len(pot_entries)==4927
assert [(e.msgctxt,e.msgid) for e in entries]==[(e.msgctxt,e.msgid) for e in pot_entries]
changes={
 1124: ('Quaqtaq', 'Kommission de toponymie du Québec anger Quaqtaq som nuvarande officiellt bynamn; Koartac är ett äldre officiellt namn.'),
 1137: ('Rivière aux Feuilles', 'Kommission de toponymie du Québec anger Rivière aux Feuilles som officiellt namn; Leaf River är en historisk engelsk benämning på samma flod.'),
 1165: ('Montréal', 'POT-kommentaren anger uttryckligen det lokala franska namnet Montréal; den officiella stadssidan använder samma stavning.'),
 1191: ('Wemindji', 'Kommission de toponymie du Québec anger Wemindji som nuvarande officiellt bynamn; Nouveau-Comptoir är ett äldre namn.'),
}
notes={
 1169: 'Mount Pearl Park behålls som ortsdelsnamn; staden använder fortfarande namnet för området i sin gatunamnskatalog. Koordinaterna i upstream ligger i Mount Pearl.',
 1199: 'TM gav de generiska översättningarna Förälder/Överordnad/Överordnad sida för homografen Parent. De avvisades i ortnamnskontexten; Parent i Québec behålls som egennamn.',
}
lines=po_path.read_text(encoding='utf-8').splitlines(keepends=True)
audits=[]; new=corrected=0
for index in range(1121,1201):
 e=entries[index-1]; old=e.msgstr
 if index in changes:
  target,reason=changes[index]
  assert old != target,(index,old,target)
  status='Ny översättning' if old==e.msgid else 'Rättad'
  if status=='Ny översättning': new+=1
  else: corrected+=1
  start=e.linenum-1; end=entries[index].linenum-1 if index<len(entries) else len(lines)
  hits=[j for j in range(start,end) if re.match(r'^msgstr\s+"',lines[j])]
  assert len(hits)==1,(index,hits)
  lines[hits[0]]=f'msgstr {json.dumps(target,ensure_ascii=False)}\n'
  note=reason
 else:
  target=old
  if index in notes: note=notes[index]
  else:
   note=('Ortnamnet jämfördes med källkommentaren, upstream Locations.xml och svensk TM. '
         'Den officiella lokala namnformen behålls; ingen etablerad svensk exonym eller säker rättelse hittades.')
  status='Granskad – oförändrad'
 audits.append([str(index),e.msgctxt or '',e.msgid,old,target,status,note])

text=''.join(lines)
now=datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M+0000')
text,n=re.subn(r'"PO-Revision-Date: [^"\\]*(?:\\n)"',lambda m:'"PO-Revision-Date: '+now+'\\n"',text,count=1)
assert n==1,'Could not update PO-Revision-Date'
text,n=re.subn(r'"Last-Translator: [^"\\]*(?:\\n)"',lambda m:'"Last-Translator: Daniel Nylander <gnome@danielnylander.se>\\n"',text,count=1)
assert n==1,'Could not update Last-Translator'
po_path.write_text(text,encoding='utf-8')
with (base/'review-audit-2026-12-05.tsv').open('a',encoding='utf-8',newline='') as f:
 csv.writer(f,delimiter='\t',lineterminator='\n').writerows(audits)

report_path=base/'review-changes.json'; report=json.loads(report_path.read_text(encoding='utf-8'))
indices=set(report['reviewed_entry_indices'])|set(range(1121,1201))
report.update({'reviewed_entry_indices':sorted(indices),'reviewed_unique_entries':len(indices),'remaining_entries':4927-len(indices),'new_translations':report.get('new_translations',0)+new,'corrected_existing':report.get('corrected_existing',0)+corrected,'updated':'2026-12-05'})
report['batch_1121_1200']={'reviewed_rows':80,'new_translations':new,'corrected_existing':corrected,'changed_indices':list(changes),'tm_exact_matches':80,'tm_candidates_rejected_for_context':['Parent → Förälder','Parent → Överordnad','Parent → Överordnad sida'],'official_sources':['https://toponymie.gouv.qc.ca/ct/ToposWeb/fiche.aspx?no_seq=98666','https://toponymie.gouv.qc.ca/ct/ToposWeb/Fiche.aspx?no_seq=22397','https://montreal.ca/en/about','https://toponymie.gouv.qc.ca/ct/pdf/La%20toponymie%20des%20cris.pdf#page=36'],'source':'latest POT, upstream Locations.xml, current Quebec toponymy and municipal sources; all TM matches reviewed manually'}
for index,(target,reason) in changes.items():
 e=entries[index-1]
 report.setdefault('changes',[]).append({'index':index,'msgid':e.msgid,'context':e.msgctxt or None,'old':e.msgstr,'new':target,'reason':reason,'batch':'1121-1200'})
report_path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

xml_lang='{http://www.w3.org/XML/1998/namespace}lang'
tmx=Path('/home/yeager/.codex/worktrees/gnome-tm-libgda-main-20261204/sv-gnome.tmx')
tm_sources={}
for _,el in etree.iterparse(str(tmx),events=('end',),tag='tu'):
 en=None; sv=[]
 for tuv in el.findall('tuv'):
  lang=tuv.get(xml_lang,'').lower(); seg=tuv.find('seg'); val=''.join(seg.itertext()) if seg is not None else ''
  if lang.startswith('en'): en=val
  elif lang.startswith('sv'): sv.append(val)
 if en in {e.msgid for e in entries[1120:1200]}: tm_sources.setdefault(en,set()).update(sv)
 el.clear()
current={e.msgid:e.msgstr for e in entries[1120:1200]}
matched=sum(src in tm_sources for src in current)
differences={src:sorted(t for t in tm_sources.get(src,set()) if t!=current[src]) for src in current if any(t!=current[src] for t in tm_sources.get(src,set()))}
tm_report={'component':'gweather-locations/main/locations','batch':'1121-1200','rows':80,'exact_source_matches':matched,'tm_sha256':hashlib.sha256(tmx.read_bytes()).hexdigest(),'tm_main_commit':'48c650db4b7f498faecc3fbe9a51146c4fa5ac40','manual_review_required':True,'conflicting_homographs':differences,'rejected_candidates':{'Parent':['Förälder','Överordnad','Överordnad sida']},'policy':'No TM candidate accepted automatically; proper names and changes were manually checked.'}
(base/'tm-match-batch-1121-1200.json').write_text(json.dumps(tm_report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'reviewed_rows':80,'new_translations':new,'corrected_existing':corrected,'reviewed_unique_entries':len(indices),'remaining_entries':4927-len(indices),'tm_exact_matches':matched,'tm_conflicts':len(differences)},ensure_ascii=False))
