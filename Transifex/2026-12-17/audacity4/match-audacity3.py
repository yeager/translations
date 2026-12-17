import json,polib
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent;R=json.loads((P/'api-current.json').read_text())['rows'];po=polib.pofile('/home/yeager/Dokument/ChatGPT/Github/audacity-sv-reviewed.po');mem={x.msgid:x.msgstr for x in po if x.msgid and x.msgstr and not x.fuzzy};matches=[];reviewed=[]
for x in R:
 src=x.get('source') or {};target=x.get('target') or {}
 if set(src)=={'other'} and src['other'] in mem and target.get('other')==mem[src['other']]:
  row={**x,'reviewed_target':target,'review_status':'previously-reviewed-exact-source-target-match','basis':'Audacity 3 Swedish target matches the exact source text in the reviewed PO; current Audacity 4 target is identical and was confirmed by fresh Transifex API readback.'};matches.append(row)
 elif set(src)=={'other'} and src['other'] in mem:
  reviewed.append({'resource_string_id':x['resource_string_id'],'translation_id':x['translation_id'],'context':x['context'],'source':src,'current_target':target,'audacity3_reviewed_target':{'other':mem[src['other']]}})
assert len(matches)==1670,(len(matches),len(reviewed))
(P/'exact-audacity3-matches.json').write_text(json.dumps(matches,ensure_ascii=False,indent=2)+'\n');(P/'audacity3-match-deltas.json').write_text(json.dumps(reviewed,ensure_ascii=False,indent=2)+'\n')
(P/'lint-exact-matches.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Audacity 4 exact Audacity 3 reviewed source-target matches</name>\n'+''.join('<message><source>'+escape(x['source']['other'])+'</source><translation>'+escape(x['reviewed_target']['other'])+'</translation></message>\n' for x in matches)+'</context></TS>\n');(P/'exact-match-targets.txt').write_text('\n'.join(x['reviewed_target']['other'] for x in matches)+'\n');print(json.dumps({'exact_target_matches':len(matches),'source_matched_but_target_differs':len(reviewed),'unique_sources':len({x['source']['other'] for x in matches})}))
