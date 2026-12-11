import html,json,re
from pathlib import Path
D=Path(__file__).parent
TM=Path('/tmp/yeager-refresh-tm')
items=json.loads((D/'planetary-features-batch-008-api-readback.json').read_text())
def unesc(s): return html.unescape(s)
def ent(s): return html.escape(s,quote=False)
def update_master(path):
 text=path.read_text(encoding='utf-8'); seen=set()
 pat=re.compile(r'<tu(?:\s[^>]*)?>.*?</tu>',re.S)
 def repl(m):
  block=m.group(0)
  en=re.search(r'<tuv[^>]*xml:lang="en"[^>]*>\s*<seg>(.*?)</seg>',block,re.S)
  if not en:return block
  source=unesc(en.group(1))
  x=next((it for it in items if it['source']==source),None)
  if not x:return block
  seen.add(x['id'])
  sv=re.search(r'(<tuv[^>]*xml:lang="sv"[^>]*>\s*<seg>)(.*?)(</seg>\s*</tuv>)',block,re.S)
  if not sv: raise RuntimeError(f'missing Swedish segment for {source!r}')
  block=block[:sv.start(2)]+ent(x['target'])+block[sv.end(2):]
  if 'translation-id' not in block:
   marker='<prop type="project">yeager:stellarium</prop>'
   meta=(f'<prop type="translation-id">{ent(x["id"])}</prop>'
         f'<prop type="resource">stellarium-planetary-features (master)</prop>'
         '<prop type="verification-status">reviewed-and-read-back</prop>'
         '<prop type="verified-date">2026-12-11</prop>')
   block=block.replace(marker,marker+meta,1)
  return block
 new=pat.sub(repl,text)
 if seen!={x['id'] for x in items}:raise RuntimeError(f'{path.name}: matched {len(seen)} of {len(items)} batch entries')
 path.write_text(new,encoding='utf-8')
def append(path, rich=False):
 text=path.read_text(encoding='utf-8')
 existing={m.group(1) for m in re.finditer(r'<tu\s+tuid="([^"]+)"',text)}
 chunks=[]
 for x in items:
  if x['id'] in existing: continue
  src=ent(x['source']); tgt=ent(x['target']); tid=ent(x['id']); context=ent(x.get('context') or '')
  if rich:
   chunks.append(f'  <tu tuid="{tid}"><prop type="project">Stellarium</prop><prop type="resource">Planetary Features</prop><prop type="context">{context}</prop><prop type="key">{src}</prop><prop type="verification-status">reviewed-and-read-back</prop><prop type="verified-date">2026-12-11</prop><tuv xml:lang="en"><seg>{src}</seg></tuv><tuv xml:lang="sv"><seg>{tgt}</seg></tuv></tu>')
  else:
   chunks.append(f'  <tu tuid="{tid}"><prop type="project">Stellarium</prop><prop type="resource">stellarium-planetary-features (master)</prop><prop type="context">{context}</prop><prop type="key">{src}</prop><prop type="verification-status">reviewed-and-read-back</prop><prop type="verified-date">2026-12-11</prop><tuv xml:lang="en"><seg>{src}</seg></tuv><tuv xml:lang="sv"><seg>{tgt}</seg></tuv></tu>')
 if chunks:
  pos=text.rfind('</body>')
  if pos<0:raise RuntimeError(f'{path.name}: no body end tag')
  text=text[:pos]+'\n'.join(chunks)+'\n'+text[pos:]
  path.write_text(text,encoding='utf-8')
 return len(chunks)
update_master(TM/'sv-stellarium.tmx')
print('updated main project TM')
print('appended comprehensive:',append(TM/'sv-transifex-reviewed.tmx',rich=True))
print('appended dated:',append(TM/'sv-transifex-stellarium-20261211.tmx',rich=False))
