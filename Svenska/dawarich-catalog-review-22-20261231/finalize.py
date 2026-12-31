from pathlib import Path
import json,csv,polib,sys
p=Path(sys.argv[1]); prev=Path(sys.argv[2]); start,end=map(int,sys.argv[3:5])
rows=[json.loads(s) for s in (prev/'ledger.jsonl').read_text().splitlines()]
changes=list(csv.DictReader((p/'changes.tsv').open(),delimiter='\t'))
updated={(r['file'],r['key']):r['after'] for r in changes}
for i,r in enumerate(rows):
 if r['id']=='services.exports.create.unsupported_file_format':r['en']='Unsupported file format: %{file_format}'
 identity=(r['file'],r['id'])
 r['sv']=updated.get(identity,r['sv'])
 if start<=i<end:r['review']='context-reviewed'
(p/'ledger.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
sources={(r['file'],r['id']):r['en'] for r in rows}
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Project-Id-Version':'Dawarich Swedish review','PO-Revision-Date':'2026-12-31 00:00+0000','Last-Translator':'Swedish localization','Language-Team':'Swedish','MIME-Version':'1.0'}
for r in changes:po.append(polib.POEntry(msgctxt=r['key'],msgid=sources[(r['file'],r['key'])],msgstr=r['after']))
po.save(str(p/'review.po'))
(p/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
print('Reviewed',sum(r['review']=='context-reviewed' for r in rows),'changes',len(changes))
