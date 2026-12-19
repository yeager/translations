import json,re,xml.etree.ElementTree as ET
from pathlib import Path
import yaml,polib
D=Path(__file__).parent
sources=json.loads((D/'source-rows.json').read_text());targets=json.loads((D/'target-rows-before.json').read_text())
byid={int(x['id']):x for x in sources};targetby={int(x['stringId']):x for x in targets}
translations={
1519255:'Anpassade fält för tidsposter',
1523299:'Välj vilka kostnadstyper som ska visas i projektet när medlemmar registrerar kostnader.',
1523301:'Tidsregistrering',
1523303:'Välj vilka aktiviteter för tidsregistrering som ska visas i projektet när medlemmar registrerar tid.',
1545151:'Du saknar behörighet att redigera den här tidsregistreringen.',
1545153:'Du saknar behörighet att registrera tid för det här arbetspaketet.',
1545155:'%{message}',
1545157:'Den valda användaren har inte åtkomst till det här arbetspaketet.',
}
corrections={1293114:'Datumet i startTime (%{start_time}) måste överensstämma med datumet i spentOn (%{spent_on}).'}
missing={int(s['id']) for s in sources if s.get('isHidden') is False and int(s['id']) not in targetby}
assert missing==set(translations),(missing,set(translations))
assert set(corrections).issubset(targetby)
# Verify source catalog from upstream and latest release agree on current component contents.
source_dev=yaml.safe_load((D/'source-dev.yml').read_text())['en'];source_release=yaml.safe_load((D/'source-v18.0.2.yml').read_text())['en']
raw=(D/'target-sv.yml').read_text();root=yaml.compose(raw);sv=yaml.safe_load(raw)['sv']
def node(parts):
 n=root
 for part in ('sv',)+tuple(parts):n=next(v for k,v in n.value if k.value==part)
 return n
def patch(n,value):
 v=json.dumps(value,ensure_ascii=False,separators=(',',':'))
 if isinstance(n,yaml.MappingNode):return n.start_mark.index,n.value[-1][1].end_mark.index,v
 if n.style in ('|','>'):
  line=raw.rfind('\n',0,n.end_mark.index)+1;indent=raw[line:n.end_mark.index];return n.start_mark.index,n.end_mark.index,v+'\n'+indent
 return n.start_mark.index,n.end_mark.index,v
records=[];edits=[]
for sid,val in translations.items():
 s=byid[sid];path=s['identifier'].split('.');expected=source_dev
 for k in path:expected=expected[k]
 expected_rel=source_release
 for k in path:expected_rel=expected_rel[k]
 assert expected==expected_rel==s['text'],(sid,expected,expected_rel,s['text'])
 source=s['text'];plural=isinstance(source,dict)
 if plural:assert isinstance(val,dict) and set(val)==set(source)
 else:assert isinstance(val,str)
 def sig(t):return (re.findall(r'%\{[^}]+\}|\{[^}]+\}',t),re.findall(r'</?[A-Za-z][^>]*>',t),re.findall(r'https?://[^\s]+',t),t.count('\n'))
 for cat,txt in ((val.items()) if plural else [('other',val)]):
  st=source[cat] if plural else source
  assert sig(st)==sig(txt),(sid,cat,sig(st),sig(txt))
 edits.append(patch(node(path),val))
 records.append({'stringId':sid,'identifier':s['identifier'],'source':source,'translation':val,'kind':'new','context':s['context'],'hasPlurals':plural})
corrected=[]
for sid,val in corrections.items():
 s=byid[sid];path=s['identifier'].split('.');source=s['text'];old=targetby[sid]['text']
 expected=source_dev
 for k in path:expected=expected[k]
 expected_rel=source_release
 for k in path:expected_rel=expected_rel[k]
 assert expected.rstrip('\n')==expected_rel.rstrip('\n')==source.rstrip('\n')
 assert re.findall(r'%\{[^}]+\}',source)==re.findall(r'%\{[^}]+\}',val)
 assert re.findall(r'%\{[^}]+\}',old)==re.findall(r'%\{[^}]+\}',val)
 edits.append(patch(node(path),val))
 corrected.append({'stringId':sid,'identifier':s['identifier'],'source':source,'translationBefore':old,'translationAfter':val,'kind':'correction','translationIds':[int(targetby[sid]['translationId'])],'context':s['context']})
for a,b,v in sorted(edits,reverse=True):raw=raw[:a]+v+raw[b:]
(D/'reviewed-full-sv.yml').write_text(raw)
(D/'reviewed-changes.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
(D/'corrected-existing.json').write_text(json.dumps(corrected,ensure_ascii=False,indent=2)+'\n')
(D/'diff.txt').write_text('\n'.join([f"+ [{x['stringId']}] {x['identifier']}\n  EN: {x['source']}\n  SV: {x['translation']}" for x in records]+[f"~ [{x['stringId']}] {x['identifier']}\n  EN: {x['source']}\n  OLD SV: {x['translationBefore']}\n  NEW SV: {x['translationAfter']}" for x in corrected])+'\n')
header=['msgid ""','msgstr ""']
for line in ['Project-Id-Version: OpenProject / Costs (dev)','PO-Revision-Date: 2026-12-19 21:20+0000','Language-Team: Swedish','Last-Translator: OpenAI localization review','Language: sv','MIME-Version: 1.0','Content-Type: text/plain; charset=UTF-8','Content-Transfer-Encoding: 8bit','Plural-Forms: nplurals=2; plural=(n != 1);']:header.append(json.dumps(line+'\n',ensure_ascii=False))
po=['\n'.join(header)+'']
for x in records+corrected:
 s=x['source'];t=x.get('translation',x.get('translationAfter'));lines=[f"#: {x['identifier']}",f"msgctxt {json.dumps(x['identifier'],ensure_ascii=False)}"]
 if isinstance(s,dict):lines += [f"msgid {json.dumps(s['one'],ensure_ascii=False)}",f"msgid_plural {json.dumps(s['other'],ensure_ascii=False)}",f"msgstr[0] {json.dumps(t['one'],ensure_ascii=False)}",f"msgstr[1] {json.dumps(t['other'],ensure_ascii=False)}"]
 else:lines += [f"msgid {json.dumps(s,ensure_ascii=False)}",f"msgstr {json.dumps(t,ensure_ascii=False)}"]
 po.append('\n'.join(lines))
(D/'reviewed-delta.po').write_text('\n\n'.join(po)+'\n')
# Construct full visible PO with reviewed additions and API targets for existing strings.
def targetval(row):return {p['pluralForm']:p['text'] for p in row['plurals']} if row.get('plurals') else row['text']
full=[];reviewmap={int(x['stringId']):x for x in records};fixmap={int(x['stringId']):x['translationAfter'] for x in corrected}
for s in sources:
 if s.get('isHidden') is not False:continue
 sid=int(s['id']);v=reviewmap[sid]['translation'] if sid in reviewmap else (fixmap[sid] if sid in fixmap else targetval(targetby[sid]));src=s['text'];lines=[f"#: {s['identifier']}",f"msgctxt {json.dumps(s['identifier'],ensure_ascii=False)}"]
 if isinstance(src,dict):
  assert isinstance(v,dict) and set(v)==set(src)
  lines += [f"msgid {json.dumps(src['one'],ensure_ascii=False)}",f"msgid_plural {json.dumps(src['other'],ensure_ascii=False)}",f"msgstr[0] {json.dumps(v['one'],ensure_ascii=False)}",f"msgstr[1] {json.dumps(v['other'],ensure_ascii=False)}"]
 else:lines += [f"msgid {json.dumps(src,ensure_ascii=False)}",f"msgstr {json.dumps(v,ensure_ascii=False)}"]
 full.append('\n'.join(lines))
(D/'reviewed-full-visible.po').write_text('\n'.join(header)+'\n\n'+'\n\n'.join(full)+'\n')
terms=[('cost type','kostnadstyp'),('time entry','tidsregistrering'),('work package','arbetspaket'),('hourly rate','timtaxa'),('time tracking activity','tidsregistreringsaktivitet'),('unit cost','styckkostnad')]
tbx=ET.Element('tbx',{'type':'TBX-Basic','style':'dca'});h=ET.SubElement(tbx,'tbxHeader');d=ET.SubElement(ET.SubElement(h,'fileDesc'),'sourceDesc');ET.SubElement(d,'p').text='OpenProject dev/costs Swedish terminology review 2026-12-19';body=ET.SubElement(ET.SubElement(tbx,'text'),'body')
for i,(en,svv) in enumerate(terms,1):
 e=ET.SubElement(body,'termEntry',{'id':f'op-dev-costs-{i}'})
 for lang,t in [('en',en),('sv',svv)]:sec=ET.SubElement(e,'langSec',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(sec,'term').text=t
ET.indent(tbx,space='  ');ET.ElementTree(tbx).write(D/'terms.tbx',encoding='utf-8',xml_declaration=True)
print(json.dumps({'visible':sum(s.get('isHidden') is False for s in sources),'targetRowsBefore':len(targets),'newStrings':len(records),'correctedExisting':len(corrected),'pluralForms':sum(2 for r in records if r['hasPlurals']),'deltaPO':len(polib.pofile(str(D/'reviewed-delta.po'))),'fullPO':len(polib.pofile(str(D/'reviewed-full-visible.po'))),'allSourceExactUpstreamAndRelease':True},ensure_ascii=False,indent=2))
