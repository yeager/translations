import json,re,xml.etree.ElementTree as ET
from pathlib import Path
import yaml
D=Path(__file__).parent
src=json.loads((D/'source-rows.json').read_text())
target=json.loads((D/'target-rows-before.json').read_text())
translations={
 1552107:'Status vid',
 1588851:'Relaterad information',
 1589313:'Hierarkin har fällts ihop.',
 1589315:'Hierarkin har fällts ut.',
 1589317:'Relationerna i kolumnen %{column} har fällts ihop.',
 1589319:'Relationerna i kolumnen %{column} har fällts ut.',
 1230026:'Visa alla användare som arbetspaketet har delats med',
 1291830:'är om %{difference_in_days}.',
 1291832:'var för %{difference_in_days} sedan.',
 1351554:'Navigering mellan sidor',
 1351556:'Val av antal objekt per sida',
 1351558:'Duplicera alla markerade',
 1414090:'i %{difference_in_days}.',
}
by={int(x['id']):x for x in src};tb={int(x['stringId']):x for x in target}
assert len(translations)==13
rows=[]
for sid,tr in translations.items():
 s=by[sid];old=tb.get(sid,{}).get('text');kind='new' if old is None else 'correction'
 rows.append({'stringId':sid,'identifier':s['identifier'],'source':s['text'],'previous':old,'translation':tr,'kind':kind,'revision':s['revision']})
(D/'reviewed-changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
# Modify only scalar values in the complete Crowdin Swedish YAML export, preserving all other bytes and comments.
raw=(D/'target-sv.yml').read_text();root=yaml.compose(raw);spans=[]
def find(node,parts):
 for part in parts:
  assert isinstance(node,yaml.MappingNode)
  node=next(v for k,v in node.value if k.value==part)
 return node
for row in rows:
 node=find(root,('sv',)+tuple(row['identifier'].split('.')))
 assert isinstance(node,yaml.ScalarNode)
 old=node.value
 assert old==row['previous'] or (row['kind']=='new' and old==row['source']), (row['identifier'],old,row['previous'],row['source'])
 start,end=node.start_mark.index,node.end_mark.index
 spans.append((start,end,json.dumps(row['translation'],ensure_ascii=False)))
for start,end,value in sorted(spans,reverse=True):raw=raw[:start]+value+raw[end:]
(D/'reviewed-full-sv.yml').write_text(raw)
# User-facing newline-free diff with old and new values.
lines=[]
for x in rows:
 mark='+' if x['kind']=='new' else '~'
 lines.append(f"{mark} [{x['stringId']}] {x['identifier']}\n  EN: {x['source']}\n  SV: {x['translation']}"+(f"\n  OLD: {x['previous']}" if x['previous'] is not None else ''))
(D/'diff.txt').write_text('\n'.join(lines)+'\n')
# Small gettext catalog for format and lint checks.
def q(s):return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""','"Project-Id-Version: OpenProject 18.0.2\\n"','"PO-Revision-Date: 2026-12-19 18:35+0000\\n"','"Last-Translator: Swedish localization review\\n"','"Language-Team: Swedish\\n"','"Language: sv\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for x in rows:
 po += [f"#: {x['identifier']}",f"msgid {q(x['source'])}",f"msgstr {q(x['translation'])}",'']
(D/'reviewed-delta.po').write_text('\n'.join(po))
# Local TBX term list, project-specific and scoped to the current component.
terms=[('work package','arbetspaket'),('hierarchy','hierarki'),('collapse (hierarchy action)','fäll ihop'),('expand (hierarchy action)','fäll ut'),('work package state','status'),('related information','relaterad information'),('page navigation','navigering mellan sidor')]
root=ET.Element('tbx',{'type':'TBX-Basic','style':'dca'});hdr=ET.SubElement(root,'tbxHeader');fd=ET.SubElement(hdr,'fileDesc');sd=ET.SubElement(fd,'sourceDesc');ET.SubElement(sd,'p').text='OpenProject release/js-en.yml Swedish terminology review, 2026-12-19';text=ET.SubElement(root,'text');body=ET.SubElement(text,'body')
for i,(en,sv) in enumerate(terms,1):
 e=ET.SubElement(body,'termEntry',{'id':f'op-js-{i}'});ls=ET.SubElement(e,'langSec',{'{http://www.w3.org/XML/1998/namespace}lang':'en'});ET.SubElement(ls,'term').text=en;ls=ET.SubElement(e,'langSec',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'});ET.SubElement(ls,'term').text=sv
ET.indent(root,space='  ');ET.ElementTree(root).write(D/'terms.tbx',encoding='utf-8',xml_declaration=True)
# Exact TM lookup audit for candidate terminology: source strings from curated Crowdin/Weblate/TM pools.
searches=['Show all users with whom the work package has been shared with','State at','Related information','Hierarchy collapsed.','Hierarchy expanded.','%{column} relations collapsed.','%{column} relations expanded.','Pagination navigation','Items per page selection','Bulk duplicate']
files=[Path('/home/yeager/Dokument/ChatGPT/l10n/.ha-batch214-tm-main/sv-crowdin.tmx'),Path('/home/yeager/Dokument/ChatGPT/l10n/.ha-batch214-tm-main/sv-weblate.tmx'),Path('/home/yeager/Dokument/ChatGPT/l10n/.ha-batch214-tm-main/sv-tp.tmx')]
found={q:[] for q in searches}
for f in files:
 if not f.exists():continue
 for event,elem in ET.iterparse(f,events=('end',)):
  if elem.tag.endswith('tu'):
   vals={}
   for tuv in list(elem):
    lang=tuv.attrib.get('{http://www.w3.org/XML/1998/namespace}lang')
    seg=tuv.find('seg')
    if lang and seg is not None:vals[lang.split('-')[0]]= ''.join(seg.itertext())
   en=vals.get('en');sv=vals.get('sv')
   if en in found and sv:found[en].append({'sv':sv,'pool':f.name})
   elem.clear()
(D/'tm-audit.json').write_text(json.dumps({'tmVersion':'v1.1.35 (local source manifest 2026-12-15)','queriedPools':[p.name for p in files],'exactMatches':found,'decision':'No exact match was accepted automatically; translations were chosen from current OpenProject contexts and terminology.'},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'changes':len(rows),'new':sum(x['kind']=='new' for x in rows),'corrections':sum(x['kind']=='correction' for x in rows),'tmHits':{k:v for k,v in found.items() if v}},ensure_ascii=False,indent=2))
