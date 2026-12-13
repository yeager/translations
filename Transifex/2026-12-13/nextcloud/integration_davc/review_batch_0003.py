import json,re
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'integration_davc-live.json').read_text())['rows'];r=live[120];src=r['source'];target=r['target'];assert src=={'other':'Connected as {0} to {1}'} and target=={'other':'Ansluten som {0} till {1}'}
assert sorted(re.findall(r'\{[^{}]+\}',src['other']))==sorted(re.findall(r'\{[^{}]+\}',target['other']))
row={**r,'position':121,'target_before':target,'target_after':target,'decision':'keep','reason':'Radgranskad mot källtext och sammanhang; den befintliga översättningen är korrekt.'}
(b/'integration_davc-batch-0003-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'integration_davc','date':'2026-12-13','batch':'121-121','row_count':1,'rows':[row]},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud DAV Connector\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','',f"#: {r['source_id']}",f"msgctxt {q('other')}",f"msgid {q(src['other'])}",f"msgstr {q(target['other'])}",'']
(b/'integration_davc-batch-0003.sv.po').write_text('\n'.join(lines))
print(json.dumps({'reviewed_rows':1,'changed_rows':0},ensure_ascii=False))
