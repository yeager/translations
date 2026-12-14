import json,pathlib,polib
p=pathlib.Path(__file__).parent
r=json.loads((p/'pantry-reviewed-batch-001.json').read_text()); orig={x['source_id']:x for x in json.load(open(p/'pantry-live-joined.json'))}
for c in r['changes']: c['old']=orig[c['source_id']]['target'].get('other')
(p/'pantry-reviewed-batch-001.json').write_text(json.dumps(r,ensure_ascii=False,indent=2)+'\n')
po=polib.POFile(); po.metadata={'Project-Id-Version':'Nextcloud Pantry','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in r['rows']:
 src=x['source'].get('other',''); tgt=x['target'].get('other','')
 po.append(polib.POEntry(msgid=src,msgstr=tgt,msgctxt=x['source_id'],comment=x.get('comment','')))
po.save(str(p/'pantry-reviewed-batch-001.sv.po'))
(p/'pantry-reviewed-batch-001.targets.txt').write_text('\n'.join(x['target'].get('other','') for x in r['rows'])+'\n')
print('saved PO and plain target corpus; changes',len(r['changes']))
