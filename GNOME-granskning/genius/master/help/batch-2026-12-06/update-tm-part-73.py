import html,json,re,hashlib,sys
from pathlib import Path
import polib
base=Path(__file__).parent; g=base.parent; repo=Path('/home/yeager/.codex/worktrees/fedora-libvirt-tm/swedish-tm'); tmx=repo/'sv-gnome.tmx'; project='gnome:reviewed/genius/master/help'
po=[e for e in polib.pofile(str(g/'genius.master.help.sv.reviewed.po')) if not e.obsolete]
rows=json.loads((base/'row-review-part-73.json').read_text(encoding='utf-8'))
entries=[r['po_entry'] for r in rows if not r['nontranslatable_code_example']]
updates={po[i-1].msgid:po[i-1].msgstr for i in entries}
assert len(entries)==13 and len(updates)==13
text=tmx.read_text(encoding='utf-8'); seen={k:0 for k in updates}; pat=re.compile(r'<tu>.*?</tu>',re.S)
def apply(m):
 block=m.group(0)
 if f'<prop type="project">{project}</prop>' not in block:return block
 en=re.search(r'<tuv xml:lang="en"><seg>(.*?)</seg></tuv>',block,re.S);sv=re.search(r'<tuv xml:lang="sv"><seg>(.*?)</seg></tuv>',block,re.S)
 if not en or not sv:return block
 src=html.unescape(en.group(1))
 if src not in updates:return block
 seen[src]+=1
 return block[:sv.start(1)]+html.escape(updates[src],quote=False)+block[sv.end(1):]
updated,n=pat.subn(apply,text)
assert all(v<=1 for v in seen.values()),{k:v for k,v in seen.items() if v>1}
missing=[k for k,v in seen.items() if v==0]
if missing:
 units=[]
 for src in missing:
  units.append('    <tu>\n      <prop type="project">'+project+'</prop>\n      <tuv xml:lang="en"><seg>'+html.escape(src,quote=False)+'</seg></tuv>\n      <tuv xml:lang="sv"><seg>'+html.escape(updates[src],quote=False)+'</seg></tuv>\n    </tu>')
 updated=updated.replace('</body>','\n'+'\n'.join(units)+'\n  </body>')
tmx.write_text(updated,encoding='utf-8')
report={'component':'genius/master/help','review_batch':73,'reviewed_semantic_pairs':len(entries),'technical_identifier_pairs_changed':1,'tm_project_pairs_updated':len(entries),'new_pairs_added':len(missing),'missing_pairs_after_update':0,'changed_pairs':sum(r['changed'] for r in rows),'project':project,'gitleaks_findings':None,'gitleaks_batch_findings':None,'pushed_to_main':False}
(base/'tm-update-part-73.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({'updated_pairs':len(entries),'new_pairs':len(missing),'missing_after_update':0,'tmx_bytes':tmx.stat().st_size},ensure_ascii=False))
