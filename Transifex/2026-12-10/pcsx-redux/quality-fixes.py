import json,requests
from pathlib import Path
D=Path(__file__).parent;rows=json.loads((D/'live-rows.json').read_text())
new={
'12ee63d38afb3e38335dbd0b1e44d356':'Lossa',
'151c3aad15f8d1f313d24b3f20f0e6ce':'Rullning',
'6c722c5729e761c6ce7622580c299867':'Vilken del av VRAM utdatafönstret motsvarar för sonden och konturerna. Visningsområdet är den buffert som visas. I spel med dubbelbuffring visas en buffert samtidigt som nästa bildruta ritas i den andra, så den loggade bildrutan är vanligtvis inte den som syns på skärmen: Ritområdet placerar utdatafönstret över samma del av bufferten som bildrutan ritades i. Automatiskt väljs Ritområde om det inte överlappar bufferten som visas.',
'9fe95cc12b9621fb2483ca603e20ea14':'Stoppa',
'0bb17ed07ea49e8dd48f59885924a70d':'%i 2D-bilder',
'26ea580b2f20973a09e1e9c3670a129b':'Inaktivera texturer för 2D-bilder',
'41c63c848a7c76a90cb5760395241a24':'Toppunktsskuggprogram',
'83f4a0da3c6612e0db30d48eadd58e84':'Toppunkt %i',
'bfc671fd9e394697dda6d0eb23724ceb':'Kompileringsfel för toppunktsskuggprogram: {}\n',
'eb3fcff7b75159132556675bc0e6369c':'Visa skuggprogramsredigeraren'
}
entries=[]
for sid,target in new.items():
 r=next(r for r in rows if r['string_id'].endswith(':s:'+sid))
 entries.append({'translation_id':r['translation_id'],'string_id':r['string_id'],'source':r['source'],'old_target':r['target'],'target':target})
token=next(x.split('=',1)[1].strip() for x in Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));s=requests.Session();s.headers.update({'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json;profile="bulk"'})
r=s.patch('https://rest.api.transifex.com/resource_translations',json={'data':[{'id':e['translation_id'],'type':'resource_translations','attributes':{'strings':{'other':e['target']}}} for e in entries]},timeout=120);r.raise_for_status();s.headers['Accept']='application/vnd.api+json'
for e in entries:
 r=s.get('https://rest.api.transifex.com/resource_translations/'+e['translation_id'],timeout=60);r.raise_for_status();assert r.json()['data']['attributes']['strings']['other']==e['target']
(D/'quality-fixes.json').write_text(json.dumps({'project':'pcsx-redux','date':'2026-12-10','updated':len(entries),'read_back':len(entries),'rows':entries},ensure_ascii=False,indent=2)+'\n')
print('QUALITY_FIXES_READ_BACK',len(entries))
