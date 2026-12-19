import json, requests
from pathlib import Path
T=next(x.split('=',1)[1].strip().strip('"\'') for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'})
base='https://rest.api.transifex.com/'
rows=json.loads(Path(__file__).with_name('batch-0005-current.json').read_text())
fixes={
205:{'other':'Den här fångstfilen innehåller kommentarer.'},
206:{'other':'Filformatet du valde stöder inte kommentarer. Vill du spara fångsten i ett format som stöder kommentarer, eller ta bort kommentarerna och spara i det valda formatet?'},
207:{'other':'Ta bort kommentarer och spara'},
209:{'other':'Inget filformat som kan användas för att spara filen stöder kommentarer. Vill du ta bort kommentarerna och spara i det valda formatet?'},
214:{'other':'Start / förfluten tid:'},
216:{'other':'Identifiera filtypen automatiskt'},
220:{'other':'Lägg till paket först'},
221:{'other':'Infoga paket från den valda filen före den aktuella filen. Pakettidsstämplarna ignoreras.'},
224:{'other':'Lägg till paket sist'},
225:{'other':'Infoga paket från den valda filen efter den aktuella filen. Pakettidsstämplarna ignoreras.'},
233:{'other':'Okänd filtyp från dialogrutan Spara som.'},
234:{'other':'Rapportera detta som ett Wireshark-ärende på https://gitlab.com/wireshark/wireshark/-/issues.'},
238:{'one':'%1, fel efter %Ln datapost','other':'%1, fel efter %Ln dataposter'},
245:{'other':'Egenskaper för fångstfil'},
250:{'other':'Hashvärde (SHA-256)'},
}
review=[]
for row in rows:
    order=row['order']; tid=row['translation_id']; before=row['target']; wanted=fixes.get(order)
    if wanted is not None:
        resp=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60); resp.raise_for_status()
    r=s.get(base+'resource_translations/'+tid,timeout=45); r.raise_for_status(); target=r.json()['data']['attributes'].get('strings') or {}
    if wanted is not None and target != wanted: raise RuntimeError(f'API readback mismatch row {order}: {target}')
    review.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
out=Path(__file__).with_name('batch-0005-reviewed.json'); out.write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(x['changed'] for x in review),'api_readback':len(review),'review_flags_set':0},ensure_ascii=False))
