import json, requests
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'batch-0022-current.json').read_text())
fixes={
1052:{'other':'Sökning med reguljärt uttryck:'},
1055:{'other':'Det gick inte att följa strömmen.'},
1056:{'other':'Fångstfilen är ogiltig.'},
1058:{'other':'Ingen %1-ström hittades i det valda paketet.'},
1061:{'other':'Det gick inte att skapa ett filter för den här strömmen.'},
1062:{'other':'Spara ströminnehållet som…'},
1063:{'one':'%Ln ström totalt.','other':'%Ln strömmar totalt.'},
1064:{'one':'Högsta ID för underströmmen i den valda strömmen: %Ln','other':'Högsta ID för underströmmen i den valda strömmen: %Ln'},
1070:{'other':'Deltatider för varje riktning'},
1077:{'other':'[Strömdata har kortats av]'},
1096:{'other':'Teckensnitt med fast bredd'},
1097:{'other':'Används i paketlistan, paketdetaljvyn, paketbytesvyn och andra textvyer.'},
1098:{'other':'%1 är inte ett teckensnitt med fast bredd. Hexadecimala byte och justerade kolumner kommer då inte att linjera.'},
1099:{'other':'Paketdetaljvyn understryker länkar och visar poster för inaktiverade färgregler i kursiv stil. Med ett kursivt teckensnitt markeras de endast med sina färger.'},
}
T=next(x.split('=',1)[1].strip().strip(chr(34)+chr(39)) for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session(); s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}); base='https://rest.api.transifex.com/'; review=[]; writes=0
for row in rows:
 sid=row['resource_string_id']; tid=row['translation_id']; q=s.get(base+'resource_strings/'+sid,timeout=45); q.raise_for_status(); src=q.json()['data']['attributes'].get('strings') or {}
 if src!=row['source']: raise RuntimeError('Source changed '+sid)
 before=row['target']; wanted=fixes.get(row['order'],before)
 if wanted!=before:
  r=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60); r.raise_for_status(); writes+=1
 q=s.get(base+'resource_translations/'+tid,timeout=45); q.raise_for_status(); target=q.json()['data']['attributes'].get('strings') or {}
 if target!=wanted: raise RuntimeError('Readback mismatch '+str(row['order']))
 review.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
 print('verified',row['order'],flush=True)
(D/'batch-0022-reviewed.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(r['changed'] for r in review),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
