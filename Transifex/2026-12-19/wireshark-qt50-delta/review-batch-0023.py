import json,requests
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'batch-0023-current.json').read_text())
fixes={
1110:{'other':'Visa endast teckensnitt med &fast breddsteg'},
1112:{'other':'Flygande bäckasiner söka hwila på mjuka tuvor'},
1113:{'other':'Yxmördaren Julia Blomqvist på fäktning i Schweiz'},
1120:{'other':'<html><head/><body><p>Skriv in lite text eller ett reguljärt uttryck. Det kommer att markeras ovan.</p></body></html>'},
1128:{'other':'Snaplängd'},
1132:{'other':'Förfluten tid'},
1139:{'other':'Returresultat'},
1140:{'other':'Totalt antal returresultat'},
1141:{'other':'Genomsnittligt antal returresultat per sekund'},
1142:{'other':'Totalt antal byte för returresultat'},
1143:{'other':'Genomsnittligt antal byte per returresultat'},
1144:{'other':'Totalsummor'},
1147:{'other':'Totalt antal byte för GSM MAP-meddelanden'},
1149:{'other':'Tillåt markering när pekaren hålls över'},
}
T=next(x.split('=',1)[1].strip().strip(chr(34)+chr(39)) for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
s=requests.Session();s.headers.update({'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});base='https://rest.api.transifex.com/';review=[];writes=0
for row in rows:
 sid=row['resource_string_id'];tid=row['translation_id'];q=s.get(base+'resource_strings/'+sid,timeout=45);q.raise_for_status();src=q.json()['data']['attributes'].get('strings') or {}
 if src!=row['source']:raise RuntimeError('Source changed '+sid)
 before=row['target'];wanted=fixes.get(row['order'],before)
 if wanted!=before:
  x=s.patch(base+'resource_translations/'+tid,json={'data':{'type':'resource_translations','id':tid,'attributes':{'strings':wanted}}},timeout=60);x.raise_for_status();writes+=1
 q=s.get(base+'resource_translations/'+tid,timeout=45);q.raise_for_status();target=q.json()['data']['attributes'].get('strings') or {}
 if target!=wanted:raise RuntimeError('Readback mismatch '+str(row['order']))
 review.append({**row,'before':before,'target':target,'changed':before!=target,'reviewed':True,'transifex_reviewed_flag':False})
 print('verified',row['order'],flush=True)
(D/'batch-0023-reviewed.json').write_text(json.dumps(review,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'reviewed':len(review),'corrected':sum(r['changed'] for r in review),'api_writes_verified':writes,'review_flags_set':0},ensure_ascii=False))
