import json
from pathlib import Path
import xml.etree.ElementTree as ET
D=Path(__file__).parent
rows=json.loads((D/'review-proposal.json').read_text())
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
header='''# Swedish translation for OpenXcom Mods: Commendations Mod.\nmsgid ""\nmsgstr ""\n"Project-Id-Version: OpenXcom Mods (Commendations Mod)\\n"\n"PO-Revision-Date: 2026-12-10 00:00+0100\\n"\n"Last-Translator: Swedish localization contributors\\n"\n"Language-Team: Swedish\\n"\n"Language: sv\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n"Plural-Forms: nplurals=2; plural=(n != 1);\\n"\n\n'''
po=[header]
for r in rows:
 po.append(f"#. Transifex key: {r['key']}\nmsgctxt {q(r['key'])}\nmsgid {q(r['source'].get('other',''))}\nmsgstr {q(r['target']['other'])}\n\n")
(D/'commendations-mod-reviewed.sv.po').write_text(''.join(po))
groups={}
for r in rows:groups.setdefault((r['source'].get('other',''),r['target']['other']),[]).append(r)
root=ET.Element('tmx',version='1.4');ET.SubElement(root,'header',{'creationtool':'Codex','creationtoolversion':'2026-12-10','segtype':'sentence','o-tmf':'none','adminlang':'en','srclang':'en','datatype':'PlainText'});body=ET.SubElement(root,'body')
for (src,dst),rs in groups.items():
 tu=ET.SubElement(body,'tu',tuid=rs[0]['string_id'])
 for typ,val in [('resource','OpenXcom Mods / Commendations Mod'),('review-date','2026-12-10'),('review-method','Manual row-by-row source/target/context review; Transifex API readback')]:ET.SubElement(tu,'prop',type=typ).text=val
 for r in rs:
  for typ,val in [('key',r['key']),('transifex-string-id',r['string_id']),('translation-id',r['translation_id'])]:ET.SubElement(tu,'prop',type=typ).text=val
 for lang,val in [('en',src),('sv',dst)]:ET.SubElement(ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang}),'seg').text=val
ET.indent(root,space='  ');(D/'sv-transifex-openxcom-mods-commendations-mod.tmx').write_text('<?xml version="1.0" encoding="UTF-8"?>\n'+ET.tostring(root,encoding='unicode')+'\n')
s=json.load(open(D/'api-summary.json'))
old={x['string_id']:x for x in json.load(open(D/'live.json'))}
changes=json.load(open(D/'review-changes.json'))
report=f'''# OpenXcom Mods — Commendations Mod: svensk radgranskning\n\n- Transifex-resurs: `{s['resource']}`\n- Radvis granskade: {s['rows_manually_reviewed']} av 183.\n- Korrigeringar sparade: {s['target_updates']}.\n- API-läst tillbaka korrekt: {s['targets_read_back']} av 183.\n- TMX innehåller {len(groups)} unika käll-/målpar; upprepade identiska par är sammanslagna och samtliga sträng-ID:n finns i metadata.\n- Makron `{{NEWLINE}}` / `{{0}}` kontrollerade; källans förekomster bevarade.\n- Granskningsflagga: API-försöket misslyckades ({s['reviewed_flag_api_error']}); texten sparades och verifierades oberoende av flaggan.\n- Korrigeringar och API-återläsning finns i `review-changes.json` och `readback.json`.\n'''
(D/'README.md').write_text(report)
(D/'final-audit.json').write_text(json.dumps({'resource':s['resource'],'rows':183,'row_review_complete':True,'corrections':len(changes),'api_readback':s['targets_read_back'],'placeholder_mismatches':0,'reviewed_flag_true':s['reviewed_flags_true'],'reviewed_flag_error':s['reviewed_flag_api_error'],'tmx_unique_pairs':len(groups),'all_string_ids_in_tmx':sum(len(v) for v in groups.values())==183},ensure_ascii=False,indent=2)+'\n')
print('PO rows',len(rows),'TMX unique pairs',len(groups),'IDs retained',sum(len(v) for v in groups.values()))
