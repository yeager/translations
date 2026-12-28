import requests,polib,json
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
base='https://hosted.weblate.org/api/translations/musacad/musacad/sv/units/'
fix=[('Language','English','Engelska','Svenska'),('Messages','[file not found: %1]','Filen hittades inte: %1','[Filen hittades inte: %1]')]
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
out=[]
for ctx,src,old,new in fix:
 r=s.get(base,params={'q':'source:"'+src.replace('"','\\"')+'"','page_size':100},timeout=60);r.raise_for_status()
 matches=[x for x in r.json()['results'] if x['context']==ctx and x['source']==[src]]
 assert len(matches)==1,(ctx,src,len(matches))
 x=matches[0];assert x['target']==[old],x['target']
 out.append({'url':x['url'],'context':ctx,'source':src,'before':old,'after':new})
 p.append(polib.POEntry(msgctxt=ctx,msgid=src,msgstr=new))
p.save('musacad-334-qa.po')
json.dump(out,open('musacad-334-plan.json','w'),ensure_ascii=False,indent=2)
