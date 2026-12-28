import requests,polib,json,time
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
base='https://hosted.weblate.org/api/translations/musacad/musacad/sv/units/'
fix=[
 ('ATTSYNC block','ATTSYNC block %1? [Yes/No] <Yes>: ','Synkronisera attribut för blocket %1 med ATTSYNC? [Ja/Nej] <Ja>: '),
 ('Use current origin','[Use current origin/Set new origin/Default to boundary extents] <Use current origin>: ','[Behåll nuvarande origo/Ange nytt origo/Utgå från gränsernas utbredning] <Behåll nuvarande origo>: '),
 ('Center ____ _','Center ____ _ ____ _','Centrumlinje ____ _ ____ _')]
out=[];p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for query,src,new in fix:
 r=s.get(base,params={'q':'source:"'+query+'"','page_size':100},timeout=60);r.raise_for_status()
 matches=[x for x in r.json()['results'] if x['context']=='Messages' and x['source']==[src]]
 assert len(matches)==1,(query,len(matches))
 x=matches[0];assert x['target']==[src],x['target']
 out.append({'url':x['url'],'context':'Messages','source':src,'before':src,'after':new})
 p.append(polib.POEntry(msgctxt='Messages',msgid=src,msgstr=new));time.sleep(2)
p.save('musacad-336-qa.po');json.dump(out,open('musacad-336-plan.json','w'),ensure_ascii=False,indent=2)
