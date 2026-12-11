import html,json,re
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path(__file__).parent
TM=Path('/home/yeager/Dokument/ChatGPT/l10n/.work-swedish-tm-main-20261208')
rows=json.loads((ROOT/'batch-0001-review.json').read_text(encoding='utf-8'))
read=json.loads((ROOT/'batch-0001-readback.json').read_text(encoding='utf-8'))
assert len(rows)==len(read)==40
by_read={x['translation_id']:x for x in read}
for x in rows:
 assert by_read[x['translation_id']]['target']==x['target'] and by_read[x['translation_id']]['target_matches']

def unescape(s):return html.unescape(s or '')
def escaped(s):return html.escape(s or '',quote=False)
def segments(tu):
 return {v.get('{http://www.w3.org/XML/1998/namespace}lang'):v.find('seg') for v in tu.findall('tuv') if v.find('seg') is not None}
def props(tu):return {p.get('type'):p.text or '' for p in tu.findall('prop')}

def update_master():
 p=TM/'sv-transifex-reviewed.tmx';text=p.read_text(encoding='utf-8');ET.parse(p)
 blocks=re.compile(r'<tu(?:\s[^>]*)?>.*?</tu>',re.S);known_ids=set();known_pairs=set();existing_by_id={}
 for m in blocks.finditer(text):
  b=m.group(0);idmatch=re.search(r'<prop type="translation-id">(.*?)</prop>',b,re.S)
  if idmatch:known_ids.add(unescape(idmatch.group(1)))
  tuid=re.search(r'<tu[^>]*\btuid="([^"]+)"',b)
  if tuid:existing_by_id[tuid.group(1)]=b
  en=re.search(r'<tuv[^>]*xml:lang="en"[^>]*>\s*<seg>(.*?)</seg>',b,re.S)
  sv=re.search(r'<tuv[^>]*xml:lang="sv"[^>]*>\s*<seg>(.*?)</seg>',b,re.S)
  if en and sv:known_pairs.add((unescape(en.group(1)),unescape(sv.group(1))))
 additions=[];added=set()
 for x in rows:
  tid=x['translation_id'];sid=tid.rsplit(':l:',1)[0]
  if tid in known_ids:continue
  pair=(x['source'],x['target'])
  if pair in known_pairs:continue
  if pair in added:continue
  additions.append('    <tu tuid="'+escaped(sid)+'">'
    '<prop type="project">OpenXcom Mods / XCF</prop>'
    '<prop type="resource">XCF</prop>'
    '<prop type="translation-id">'+escaped(tid)+'</prop>'
    '<prop type="verification-status">reviewed-and-read-back</prop>'
    '<prop type="verified-date">2026-12-11</prop>'
    '<tuv xml:lang="en"><seg>'+escaped(x['source'])+'</seg></tuv>'
    '<tuv xml:lang="sv"><seg>'+escaped(x['target'])+'</seg></tuv></tu>')
  added.add(pair)
 if additions:
  marker='  </body>'
  if text.count(marker)!=1:raise RuntimeError(f'expected one master body close, got {text.count(marker)}')
  text=text.replace(marker,'\n'.join(additions)+'\n'+marker,1)
 p.write_text(text,encoding='utf-8');ET.parse(p)
 return len(additions)

def write_resource():
 pairs={}
 for x in rows:
  sid=x['translation_id'].rsplit(':l:',1)[0];pairs.setdefault((x['source'],x['target']),[]).append((sid,x['translation_id']))
 root=ET.Element('tmx',version='1.4');ET.SubElement(root,'header',{'creationtool':'Codex','creationtoolversion':'2026-12-11','segtype':'sentence','o-tmf':'none','adminlang':'en','srclang':'en','datatype':'PlainText'});body=ET.SubElement(root,'body')
 for (src,dst),items in pairs.items():
  tu=ET.SubElement(body,'tu',tuid=items[0][0]);ET.SubElement(tu,'prop',{'type':'project'}).text='OpenXcom Mods';ET.SubElement(tu,'prop',{'type':'resource'}).text='XCF'
  for _,tid in items:ET.SubElement(tu,'prop',{'type':'translation-id'}).text=tid
  ET.SubElement(tu,'prop',{'type':'verification-status'}).text='reviewed-and-read-back';ET.SubElement(tu,'prop',{'type':'verified-date'}).text='2026-12-11'
  for lang,value in [('en',src),('sv',dst)]:
   tuv=ET.SubElement(tu,'tuv');tuv.set('{http://www.w3.org/XML/1998/namespace}lang',lang);ET.SubElement(tuv,'seg').text=value
 ET.indent(root,space='  ');p=TM/'sv-transifex-openxcom-mods-xcf.tmx';ET.ElementTree(root).write(p,encoding='utf-8',xml_declaration=True);ET.parse(p);return len(pairs)

print('new unique pairs in master TMX:',update_master())
print('resource TMX unique pairs:',write_resource())
