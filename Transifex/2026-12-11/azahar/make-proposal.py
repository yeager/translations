import gzip,json
from pathlib import Path
D=Path(__file__).parent
with gzip.open(D/'live-rows.json.gz','rt',encoding='utf-8') as f:live=json.load(f)
empty=[x for x in live if not x['target']]
translations={
 'o:azahar:p:azahar:r:android:s:08fa7efb82875248fe817b76b88eccc0:l:sv':'Obs! Surroundljud kräver mer processorkraft än stereo- eller monoljud.',
 'o:azahar:p:azahar:r:qt:s:3483302ee52357a9c4f61d5877aec93e:l:sv':'Ljudutmatningsläge',
 'o:azahar:p:azahar:r:qt:s:f201a995d768ce92fd5e7b1a66d4bdbd:l:sv':'Mono',
 'o:azahar:p:azahar:r:qt:s:e0af2355b6a99f9aad63ace64600f5fb:l:sv':'Stereo',
 'o:azahar:p:azahar:r:qt:s:363703c88bb1791cbaa274eab151e333:l:sv':'Surround',
 'o:azahar:p:azahar:r:qt:s:ae23aaa6bc799f808b3c783803a79f69:l:sv':'Obs! Surroundljud kräver mer processorkraft än stereo- eller monoljud.',
}
assert len(empty)==6 and {x['translation_id'] for x in empty}==set(translations)
for x in empty:x.update(before=x['target'],target=translations[x['translation_id']])
(D/'review-proposal.json').write_text(json.dumps(empty,ensure_ascii=False,indent=2)+'\n')
for x in empty:print(x['resource'],x['source'],'→',x['target'])
