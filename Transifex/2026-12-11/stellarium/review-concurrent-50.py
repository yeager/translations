import gzip,json,subprocess
from pathlib import Path
import polib
repo='/tmp/yeager-refresh-translations'; root=Path(repo)/'Transifex/2026-12-11/stellarium'
base=json.loads(subprocess.check_output(['git','-C',repo,'show','origin/main:Transifex/2026-12-11/stellarium/planetary-features-reviewed-live-after-batch-007.json']))
seen={x['translation_id'] for x in base}; rows=json.load(gzip.open(root/'live-rows.json.gz','rt',encoding='utf-8'))
items=[r for r in rows if 'planetary' in r['resource'].lower() and r['reviewed'] and r['translation_id'] not in seen]
assert len(items)==50
fix={'Komi wood spirit.':'Skogsande i komiernas folktro.'}
out=[]; po=polib.POFile(); po.metadata={'Project-Id-Version':'Stellarium','PO-Revision-Date':'2026-12-11 15:10+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in items:
 src=r['source_forms'].get('other',''); tgt=r['target_forms'].get('other',''); new=fix.get(src,tgt)
 out.append({'translation_id':r['translation_id'],'resource_string_id':r['source_id'],'source':src,'previous_target':tgt,'target':new,'reviewed':True,'context':r.get('context','')})
 po.append(polib.POEntry(msgid=src,msgstr=new,comment='Context: '+(r.get('context') or '')))
(root/'planetary-features-concurrent-after-batch-008.sv.po').write_text(po.__unicode__())
(root/'planetary-features-concurrent-after-batch-008-review.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('reviewed',len(out),'corrections',sum(a['target']!=a['previous_target'] for a in out))
