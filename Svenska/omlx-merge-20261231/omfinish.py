import json,pathlib,collections
w=pathlib.Path('omlx-merge-work-20261231')
load=lambda p:json.loads(p.read_text())
en=load(w/'5/resolved.json'); sv=load(w/'6/ours')
extra=dict(x.rstrip('\n').split('|',1) for x in open('/tmp/omsv.txt'))
sv.update(extra);assert en.keys()<=sv.keys()
sv={k:sv[k] for k in en}
(w/'6/resolved.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
cs=load(w/'1/resolved.json'); ss=cs['strings']
fix={
'downloads.card.files.hint.checkpoint':'Filer som modellen behöver är markerade. Avmarkera de extra filer du inte vill ha.',
'quant.about.subtitle':'Jämförelse mellan oQ, oQe och oQh.',
'quant.about.table.header.use':'Välj för',
'quant.about.table.oq.use':'Snabba byggen med bredast kompatibilitet',
'quant.about.table.oqe.use':'Bättre kvalitet, fortfarande vanlig MLX',
'quant.enhanced.subtitle':'Används av oQe och oQh.',
'quant.enhanced.title':'Imatrix-kalibrering',
'integrations.splash.kv_format.sub':'int8 rymmer ungefär dubbelt så mycket kontext som bf16 i samma mängd minne. nvfp4 rymmer ungefär 1,7 gånger så mycket som int8 enbart på Qwen4-35B-A3B, som tränades med detta KV-format. Andra Splash-modeller använder fortsatt int8. Kräver Splash 1.8.0 eller senare.'
}
for k,v in fix.items():ss[k]['localizations']['sv']['stringUnit']['value']=v
byen=collections.defaultdict(set)
for k,v in en.items():byen[v].add(sv[k])
missing=[]
for k,v in ss.items():
 loc=v.setdefault('localizations',{})
 if 'sv' in loc:continue
 if not k:continue
 e=loc.get('en',{}).get('stringUnit',{}).get('value',k)
 if len(byen.get(e,[]))==1:
  loc['sv']={'stringUnit':{'state':'translated','value':next(iter(byen[e]))}}
 else:missing.append((k,e))
manual=dict(x.rstrip('\n').split('|',1) for x in open('/tmp/omxc.txt'))
assert set(manual)=={k for k,e in missing}
for k,v in manual.items():ss[k]['localizations']['sv']={'stringUnit':{'state':'translated','value':v}}
print('missing filled',len(missing))
for k,e in missing:print(k,'|',e)
(w/'1/resolved.json').write_text(json.dumps(cs,ensure_ascii=False,indent=2,separators=(',', ' : '))+'\n')
