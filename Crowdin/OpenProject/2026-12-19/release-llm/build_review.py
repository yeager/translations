import json, re, xml.etree.ElementTree as ET
from pathlib import Path
import yaml

D=Path(__file__).parent
source_rows=json.loads((D/'source-rows.json').read_text())
translations={
 1544193:'Verktygsanrop',
 1544195:'Resonemang',
 1544197:'Strukturerad utdata',
 1544199:'Bildförståelse',
 1544201:'Manuellt tillagd',
 1544203:'Metadata',
 1544205:'Miljövariablerna anger den här modellen som standard, så den kan inte tas bort eller byta namn här.',
 1544207:'Det går bara att ta bort modeller som har lagts till manuellt. LLM-servern hanterar modellerna den rapporterar.',
 1544209:'Anslut OpenProject till en LLM-server och granska vilka modeller den erbjuder.',
 1544215:'Textassistent',
 1588125:'OpenProject slutar skicka en API-nyckel till den här servern. Funktionerna fortsätter bara att fungera om servern inte kräver autentisering. Du kan när som helst ange en ny nyckel.',
 1588127:'Ta bort den sparade API-nyckeln?',
 1588129:'Ta bort API-nyckel',
 1588131:'API-nyckeln har tagits bort.',
 1588133:'Ta bort API-nyckel',
 1588143:'Redigera ”%{title}”',
 1588145:'Ny inferensleverantör',
 1588157:'Ta bort nyckeln',
}
by={int(x['id']):x for x in source_rows}
assert len(translations)==18
rows=[]
for sid,tr in translations.items():
 s=by[sid]
 assert s.get('isHidden') is False and not s.get('isDuplicate') and s.get('masterStringId') is None
 rows.append({'stringId':sid,'identifier':s['identifier'],'source':s['text'],'translation':tr,'kind':'new','revision':s['revision'],'context':s['context'],'hasPlurals':s.get('hasPlurals',False),'isIcu':s.get('isIcu',False)})

# Apply only changed YAML scalar spans to the complete current Crowdin Swedish export.
full_path=D/'target-sv.yml'; raw=full_path.read_text(encoding='utf-8'); root=yaml.compose(raw)
def get_node(node,parts):
 for part in parts:
  assert isinstance(node,yaml.MappingNode),f'not a mapping at {part}'
  node=next(v for k,v in node.value if k.value==part)
 return node
spans=[]
for x in rows:
 n=get_node(root,('sv',)+tuple(x['identifier'].split('.')))
 assert isinstance(n,yaml.ScalarNode) and n.value==x['source'],(x['identifier'],getattr(n,'value',None),x['source'])
 spans.append((n.start_mark.index,n.end_mark.index,json.dumps(x['translation'],ensure_ascii=False)))
for start,end,val in sorted(spans,reverse=True): raw=raw[:start]+val+raw[end:]
(D/'reviewed-full-sv.yml').write_text(raw,encoding='utf-8')

# A minimal delta catalog with source identifiers as context for format/lint tools.
def poq(s): return json.dumps(s,ensure_ascii=False)
po=['msgid ""','msgstr ""']
for value in ['Project-Id-Version: OpenProject / LLM','PO-Revision-Date: 2026-12-19 19:30+0000','Language-Team: Swedish','Language: sv','MIME-Version: 1.0','Content-Type: text/plain; charset=UTF-8','Content-Transfer-Encoding: 8bit','Plural-Forms: nplurals=2; plural=(n != 1);']:
 po.append(poq(value+'\n'))
po.append('')
for x in rows: po += [f"#: {x['identifier']}",f"msgctxt {poq(x['identifier'])}",f"msgid {poq(x['source'])}",f"msgstr {poq(x['translation'])}",'']
(D/'reviewed-delta.po').write_text('\n'.join(po),encoding='utf-8')
(D/'reviewed-changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

# Project TBX terms explicitly evaluated for this component.
terms=[('Tool calling','verktygsanrop'),('Reasoning','resonemang'),('Structured output','strukturerad utdata'),('Vision (model capability)','bildförståelse'),('Entered by hand (model source)','manuellt tillagd'),('inference provider','inferensleverantör'),('text assistant','textassistent'),('API key','API-nyckel'),('LLM server','LLM-server')]
tbx=ET.Element('tbx',{'type':'TBX-Basic','style':'dca'});h=ET.SubElement(tbx,'tbxHeader');fd=ET.SubElement(h,'fileDesc');sd=ET.SubElement(fd,'sourceDesc');ET.SubElement(sd,'p').text='OpenProject release/llm/config/locales/en.yml Swedish terminology review, 2026-12-19'
body=ET.SubElement(ET.SubElement(tbx,'text'),'body')
for i,(en,sv) in enumerate(terms,1):
 e=ET.SubElement(body,'termEntry',{'id':f'op-llm-{i}'})
 for lang,term in [('en',en),('sv',sv)]:
  ls=ET.SubElement(e,'langSec',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(ls,'term').text=term
ET.indent(tbx,space='  ');ET.ElementTree(tbx).write(D/'terms.tbx',encoding='utf-8',xml_declaration=True)

# Byte-level review diff of only changed translations.
diff=[]
for x in rows:
 diff += [f"+ [{x['stringId']}] {x['identifier']}",f"  EN: {x['source']}",f"  SV: {x['translation']}"]
(D/'diff.txt').write_text('\n'.join(diff)+'\n',encoding='utf-8')

# Source context checks against actual English values in the current Crowdin export and upstream source.
source_dev=yaml.safe_load((D/'source-en-dev.yml').read_text())['en']
source_release=yaml.safe_load((D/'source-en-v18.0.2.yml').read_text())['en']
reviewed=yaml.safe_load((D/'reviewed-full-sv.yml').read_text())['sv']
def traverse(doc,path):
 node=doc
 try:
  for part in path.split('.'): node=node[part]
  return node
 except (KeyError,TypeError):return None
ctx=[]
for x in rows:
 path=x['identifier']; dev=traverse(source_dev,path); rel=traverse(source_release,path); sv=traverse(reviewed,path)
 ctx.append({'stringId':x['stringId'],'identifier':path,'crowdinSource':x['source'],'upstreamDevSource':dev,'upstreamReleaseSource':rel,'reviewedSwedish':sv,'crowdinSourceMatchesUpstream':x['source'] in (dev,rel)})
(D/'source-context-check.json').write_text(json.dumps(ctx,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
assert all(x['reviewedSwedish']==next(r['translation'] for r in rows if r['stringId']==x['stringId']) for x in ctx)
print(json.dumps({'newTranslations':len(rows),'changedExisting':0,'untranslatedActive':len(rows),'targetYamlPatches':len(spans),'unmatchedCurrentUpstreamContexts':[x['identifier'] for x in ctx if not x['crowdinSourceMatchesUpstream']]},ensure_ascii=False,indent=2))
