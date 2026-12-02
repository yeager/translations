import json,re,html,hashlib
from pathlib import Path
D=Path(__file__).parent
manifest=json.loads((D/'tmx-import-manifest.json').read_text())
report='https://github.com/yeager/translations/tree/main/Home-Assistant/Lokalise/2026-12-02-reviewed-core-uncovered-0353-next-120'
root=Path('/home/yeager/Dokument/ChatGPT/l10n/.swedish-tm-main-20261201b')
targets=[root/'sv-home-assistant-core-lokalise-verified-canonical-2026-12-02.tmx',Path('/home/yeager/Dokument/ChatGPT/l10n/.translations-main-20261201/Home-Assistant/sv-home-assistant-core-lokalise-verified-canonical-2026-12-02.tmx')]
props=lambda x: ''.join(f'<prop type="{name}">{html.escape(str(value),quote=False)}</prop>' for name,value in x.items())
def unit(x):
 p={'source':report,'core-source-key':x['key'],'lokalise-key-id':x['key_id'],'lokalise-project-id':'130246255a974bd3b5e8a1.51616605','verification-method':'Lokalise live API read; row-by-row source/context/reference review; source translation readback','status':x['status'],'verified-date':x['verified_date'],'source-revision':x['source_revision'],'review-history':'2026-12-02 batch 0353: source/context/references reviewed; current target live-read; correction saved and read back' if x['status']=='saved-and-read-back' else '2026-12-02 batch 0353: source/context/references reviewed; current target live-read'}
 return f'<tu tuid="lokalise:{x["translation_id"]}">{props(p)}<tuv xml:lang="en"><seg>{html.escape(x["en"],quote=False)}</seg></tuv><tuv xml:lang="sv"><seg>{html.escape(x["sv"],quote=False)}</seg></tuv></tu>'
ids={'lokalise:'+x['translation_id'] for x in manifest}; keys={x['key'] for x in manifest}
pattern=re.compile(r'<tu\b.*?</tu>',re.S)
for path in targets:
 s=path.read_text(encoding='utf-8');matches=list(pattern.finditer(s));out=[];cursor=0;removed=0
 for m in matches:
  block=m.group(0);head=block.partition('>')[0];tuid=head.split('tuid="')[-1].split('"')[0]
  found=re.search(r'<prop type="(?:core-source-key|source-key|lokalise-key)">(.*?)</prop>',block,re.S)
  key=html.unescape(found.group(1)) if found else None
  out.append(s[cursor:m.start()])
  if tuid in ids or key in keys: removed+=1
  else: out.append(block)
  cursor=m.end()
 out.append(s[cursor:]);cleaned=''.join(out)
 assert '</body>' in cleaned
 fresh='\n    '+'\n    '.join(unit(x) for x in manifest)+'\n'
 cleaned=cleaned.replace('</body>',fresh+'</body>',1)
 path.write_text(cleaned,encoding='utf-8')
 print(path.name,'removed',removed,'added',len(manifest),'sha256',hashlib.sha256(path.read_bytes()).hexdigest())
