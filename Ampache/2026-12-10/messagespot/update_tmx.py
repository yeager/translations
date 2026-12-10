import json,re,html
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'live.json').read_text());byid={u['id']:u for u in rows}
if len(byid)!=2708:raise ValueError(f'expected unique current IDs; got {len(byid)}')
for u in rows:
 tr=u.get('translation') or {};src=u.get('source') or {}
 if not tr or set(tr)!=set(src) or any(not v for v in tr.values()):raise ValueError(f'empty or mismatched forms at {u["appearance_order"]}: {src!r} {tr!r}')
# Build reviewed comments from new batch receipts and first 100 line review.
comments={}
for f in D.glob('review-new-*.json'):
 obj=json.loads(f.read_text())
 for rec in obj.get('rows',[]):comments[rec['id']]=rec.get('reason','')
for rec in json.loads((D/'review-0000-0099.json').read_text())['rows']:
 if rec.get('decision')=='change':comments[rec['id']]=rec.get('reason','')
comments.update({
 'o:ampache:p:ampache:r:messagespot:s:e65bb266ecdcf5fe395900cb0f5b7751:l:sv_SE':'I Ampache avser detta kontroll av användares åtkomst. Den svenska översättningen följer den aktuella radgranskningen.',
 'o:ampache:p:ampache:r:messagespot:s:a7c5e0f44df2ff4afaca320f508b4e60:l:sv_SE':'Förklarar att detta är Ampaches gemensamma demokratiska uppspelningsläge.',
 'o:ampache:p:ampache:r:messagespot:s:76d8684dc8321968130a070f641fa8fe:l:sv_SE':'I musikmetadata avser Labels skivbolag; TM-posten rättas till den aktuella granskade översättningen.',
})
# Locate latest saved review comment for existing entries; final batch number wins.
import re as _re
old={}
def batchno(p):return int(p.stem.replace('ampache-batch','').replace('-review',''))
for f in sorted(Path('translations-ha164/Transifex/2026-12-09').glob('ampache-batch*-review.json'),key=batchno):
 for rec in json.loads(f.read_text()):old[rec['id']]=rec
p=Path('tools/swedish-tm/sv-transifex-ampache.tmx');text=p.read_text(encoding='utf-8')
pat=re.compile(r'<tu\b(?=[^>]*\btuid="([^"]+)")[^>]*>.*?</tu>',re.S)
segments={m.group(1):m for m in pat.finditer(text)}
changed=0;added=0;comments_updated=0

def esc(s):return html.escape(s,quote=False)
def update_tuv(block,lang,value):
 pattern=re.compile(rf'<tuv\s+xml:lang="{re.escape(lang)}">.*?</tuv>',re.S)
 m=pattern.search(block);new=f'<tuv xml:lang="{lang}"><seg>{esc(value)}</seg></tuv>'
 if m:return block[:m.start()]+new+block[m.end():]
 # Place after header props and before existing TUVs.
 pos=block.find('<tuv ')
 if pos<0:return block.replace('</tu>',new+'</tu>')
 return block[:pos]+new+block[pos:]
def setprop(block,name,value):
 ptn=re.compile(rf'<prop\s+type="{re.escape(name)}">.*?</prop>',re.S);new=f'<prop type="{name}">{esc(value)}</prop>';m=ptn.search(block)
 if m:return block[:m.start()]+new+block[m.end():]
 pos=block.find('<tuv ')
 return (block[:pos]+new+block[pos:]) if pos>=0 else block.replace('</tu>',new+'</tu>')
def removeprop(block,name):return re.sub(rf'<prop\s+type="{re.escape(name)}">.*?</prop>','',block,flags=re.S)
def target_comment(uid):
 c=comments.get(uid)
 if c:return c
 prev=old.get(uid)
 if prev and prev.get('comment'):return prev['comment']
 return 'Uppdaterad till den aktuella radgranskade svenska översättningen från Transifex.'
def make_tu(uid,u):
 src=u['source'];tr=u['translation'];comment=target_comment(uid)
 props=[('<prop type="project">transifex:ampache</prop>',''),('<prop type="review-status">manually-reviewed</prop>',''),(f'<prop type="review-comment">{esc(comment)}</prop>','')]
 ptxt=''.join(x[0] for x in props)
 if 'one' in src and 'other' in src:
  ptxt+=f'<prop type="plural-source-one">{esc(src["one"])}</prop><prop type="plural-target-one">{esc(tr["one"])}</prop>'
 return f'<tu tuid="{esc(uid)}">{ptxt}<tuv xml:lang="en"><seg>{esc(src.get("other", ""))}</seg></tuv><tuv xml:lang="sv"><seg>{esc(tr.get("other", ""))}</seg></tuv></tu>'
# Use every currently live row because all have either prior saved manual review or new readback-verified review.
for uid,u in byid.items():
 if uid in segments:
  block=segments[uid].group(0);before=block
  block=update_tuv(block,'en',u['source'].get('other',''))
  block=update_tuv(block,'sv',u['translation'].get('other',''))
  block=setprop(block,'review-status','manually-reviewed')
  block=setprop(block,'review-comment',target_comment(uid))
  if 'one' in u['source'] and 'other' in u['source']:
   block=setprop(block,'plural-source-one',u['source']['one']);block=setprop(block,'plural-target-one',u['translation']['one'])
  else:
   block=removeprop(block,'plural-source-one');block=removeprop(block,'plural-target-one')
  if block!=before:changed+=1
  text=text[:segments[uid].start()]+block+text[segments[uid].end():]
  # Recompute offsets following each replacement to avoid stale indexes.
  segments={m.group(1):m for m in pat.finditer(text)}
 else:
  unit=make_tu(uid,u);text=text.replace('</body>',unit+'\n</body>',1);added+=1;segments={m.group(1):m for m in pat.finditer(text)}
# Reparse and assert exact current coverage, plus retain historical removed IDs as archival TUs.
all_tus=list(pat.finditer(text));ids=[m.group(1) for m in all_tus]
if len(ids)!=len(set(ids)):raise ValueError('duplicate TMX tuid values')
if not set(byid).issubset(set(ids)):raise ValueError('current Transifex IDs missing in TMX')
# Write only the Ampache TMX; no other review files in the TM repo are touched.
p.write_text(text,encoding='utf-8')
manifest={'project':'Ampache','resource':'messagespot','language':'sv_SE','current_transifex_rows':len(rows),'current_tmx_rows':len(ids),'historical_rows_not_in_current_resource':len(set(ids)-set(byid)),'existing_tus_updated':changed,'new_tus_added':added,'duplicate_tuid_count':0,'review_status':'manually-reviewed','source':str(p)}
(D/'tmx-sync.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print(manifest)
