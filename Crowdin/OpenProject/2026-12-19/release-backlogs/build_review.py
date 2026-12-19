import json, xml.etree.ElementTree as ET
from pathlib import Path
import yaml

D=Path(__file__).parent
source_rows=json.loads((D/'source-rows.json').read_text())
target_rows=json.loads((D/'target-rows-before.json').read_text())
translations={
 1539521:'Burndown-diagram',
 1539523:'Skapade och lösta arbetspaket',
 1539527:'(%{percentage})',
 1539531:'Epikens framsteg',
 1539573:'Visa alla: %{heading}',
 1539579:'Arbetspaket i sprinten',
 1542547:'+%{added} %{divider} -%{removed}',
 1542549:'+%{added} %{divider} -%{removed} berättelsepoäng',
 1542551:'Uppskattad tid för slutfört arbete',
 1542553:'Slutförda berättelsepoäng',
 1543239:'Skapade',
 1543241:'Lösta',
 1554715:'kan inte startas om det planerade slutdatumet har passerat.',
 1554717:'Det planerade slutdatumet har passerat. Ändra sprintens datum först.',
 1555467:'Starttid:',
 1555469:'Diagrammet över epikens framsteg visas här när sprinten innehåller arbetspaket kopplade till en epik.',
 1561265:'Burndown-diagrammet visas här när sprinten innehåller öppna arbetspaket med uppskattad tid.',
 1561267:'Burndown-diagrammet visas här när sprinten har startat och innehåller öppna arbetspaket med uppskattad tid.',
 1561269:'Burnup-diagrammet visas här när sprinten innehåller arbetspaket med uppskattad tid.',
 1561271:'Burnup-diagrammet visas här när sprinten har startat och innehåller arbetspaket med uppskattad tid.',
 1561273:'Korten och diagrammen visar uppskattad tid.',
 1561275:'Uppskattad tid',
}
by={int(x['id']):x for x in source_rows};tb={int(x['stringId']):x for x in target_rows}
assert len(translations)==22
rows=[]
for sid,tr in translations.items():
 s=by[sid];assert s.get('isHidden') is False and not s.get('isDuplicate') and s.get('masterStringId') is None
 assert sid not in tb
 rows.append({'stringId':sid,'identifier':s['identifier'],'source':s['text'],'translation':tr,'kind':'new','revision':s['revision'],'context':s['context'],'hasPlurals':s.get('hasPlurals',False),'isIcu':s.get('isIcu',False)})
existing=[]
for s in source_rows:
 if s.get('isHidden') is False and int(s['id']) in tb:
  old=tb[int(s['id'])]
  existing.append({'stringId':int(s['id']),'identifier':s['identifier'],'source':s['text'],'translation':old['text'],'qaIssuesStatus':old.get('qaIssuesStatus'),'translationId':old.get('translationId'),'reviewed':'checked in context; translation retained','kind':'existing','hasPlurals':s.get('hasPlurals',False)})
assert len(existing)==7

# Patch exactly the 22 missing active scalar values into the full once-downloaded locale export.
raw=(D/'target-sv.yml').read_text(encoding='utf-8');root=yaml.compose(raw)
def get_node(node,parts):
 for part in parts:
  assert isinstance(node,yaml.MappingNode)
  node=next(v for k,v in node.value if k.value==part)
 return node
spans=[]
for x in rows:
 n=get_node(root,('sv',)+tuple(x['identifier'].split('.')))
 assert isinstance(n,yaml.ScalarNode) and n.value==x['source'],(x['identifier'],getattr(n,'value',None),x['source'])
 spans.append((n.start_mark.index,n.end_mark.index,json.dumps(x['translation'],ensure_ascii=False)))
for a,b,v in sorted(spans,reverse=True):raw=raw[:a]+v+raw[b:]
(D/'reviewed-full-sv.yml').write_text(raw,encoding='utf-8')
(D/'reviewed-changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(D/'existing-translations-reviewed.json').write_text(json.dumps(existing,ensure_ascii=False,indent=2)+'\n')

# PO delta and full active-component review projection.
def q(s):return json.dumps(s,ensure_ascii=False)
def po_header():
 lines=['msgid ""','msgstr ""']
 for x in ['Project-Id-Version: OpenProject / Backlogs','PO-Revision-Date: 2026-12-19 20:05+0000','Language-Team: Swedish','Last-Translator: OpenAI localization review','Language: sv','MIME-Version: 1.0','Content-Type: text/plain; charset=UTF-8','Content-Transfer-Encoding: 8bit','Plural-Forms: nplurals=2; plural=(n != 1);']:
  lines.append(q(x+'\n'))
 return lines+['']
def render_po(records):
 lines=po_header()
 for x in records:
  lines += [f"#: {x['identifier']}",f"msgctxt {q(x['identifier'])}",f"msgid {q(x['source'])}",f"msgstr {q(x['translation'])}",'']
 return '\n'.join(lines)
(D/'reviewed-delta.po').write_text(render_po(rows),encoding='utf-8')
full_records=existing+rows
(D/'reviewed-full-visible.po').write_text(render_po(full_records),encoding='utf-8')
(D/'diff.txt').write_text('\n'.join(f"+ [{x['stringId']}] {x['identifier']}\n  EN: {x['source']}\n  SV: {x['translation']}" for x in rows)+'\n',encoding='utf-8')

# Project TBX terminology scoped to backlog reports and agile metrics.
terms=[('work package','arbetspaket'),('sprint','sprint'),('epic','epik'),('story points','berättelsepoäng'),('burndown chart','Burndown-diagram'),('burnup chart','Burnup-diagram'),('estimated time','uppskattad tid'),('backlog bucket','backlogggrupp'),('created (work package chart series)','skapade'),('resolved (work package chart series)','lösta')]
tbx=ET.Element('tbx',{'type':'TBX-Basic','style':'dca'});h=ET.SubElement(tbx,'tbxHeader');fd=ET.SubElement(h,'fileDesc');sd=ET.SubElement(fd,'sourceDesc');ET.SubElement(sd,'p').text='OpenProject release/backlogs/config/locales/en.yml Swedish terminology review, 2026-12-19';body=ET.SubElement(ET.SubElement(tbx,'text'),'body')
for i,(en,sv) in enumerate(terms,1):
 e=ET.SubElement(body,'termEntry',{'id':f'op-backlogs-{i}'})
 for lang,term in [('en',en),('sv',sv)]:
  sec=ET.SubElement(e,'langSec',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(sec,'term').text=term
ET.indent(tbx,space='  ');ET.ElementTree(tbx).write(D/'terms.tbx',encoding='utf-8',xml_declaration=True)

# Record source-key and full-target structure correspondence.
source_en=yaml.safe_load((D/'source-en-v18.0.2.yml').read_text())['en'];current_target=yaml.safe_load((D/'reviewed-full-sv.yml').read_text())['sv']
def at(doc,path):
 n=doc
 try:
  for key in path.split('.'):n=n[key]
  return n
 except (KeyError,TypeError):return None
ctx=[]
for x in rows:
 upstream=at(source_en,x['identifier']); reviewed=at(current_target,x['identifier'])
 assert upstream==x['source'] and reviewed==x['translation']
 ctx.append({'stringId':x['stringId'],'identifier':x['identifier'],'crowdinSource':x['source'],'upstreamReleaseSource':upstream,'reviewedSwedish':reviewed,'sourceMatchesUpstream':True})
(D/'source-context-check.json').write_text(json.dumps(ctx,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'activeSourceRows':sum(x.get('isHidden') is False for x in source_rows),'existingRows':len(existing),'newRows':len(rows),'changedYamlScalars':sum(x['source']!=x['translation'] for x in rows),'sameAsSourceButValidSwedish':[x['identifier'] for x in rows if x['source']==x['translation']]},ensure_ascii=False,indent=2))
