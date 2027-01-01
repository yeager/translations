from pathlib import Path
import requests,json,xml.etree.ElementTree as ET,re,collections
root=Path(__file__).resolve().parent
api='https://gitlab.com/api/v4/projects/fdroid%2Ffdroidclient/repository'
s=requests.Session()
def get(path,params=None):
 r=s.get(api+path,params=params,timeout=45);r.raise_for_status();return r
sha=get('/commits/master').json()['id']
def file(path):
 return get('/files/'+requests.utils.quote(path,safe='')+'/raw',{'ref':sha}).text
en=file('app/src/main/res/values/strings.xml')
sv=file('app/src/main/res/values-sv/strings.xml')
def parse(xml):
 return {(e.tag,e.get('name')):e for e in ET.fromstring(xml) if e.get('name') and e.get('translatable','true')!='false'}
a,b=parse(en),parse(sv)
missing=sorted(set(a)-set(b))
same=[]
for k in sorted(set(a)&set(b)):
 if ET.tostring(a[k],encoding='unicode').strip()==ET.tostring(b[k],encoding='unicode').strip():same.append(k)
def content(e):return ''.join(e.itertext())
identical=[{'type':k[0],'name':k[1],'value':content(a[k])} for k in sorted(set(a)&set(b)) if content(a[k])==content(b[k])]
def placeholders(t):return collections.Counter(re.findall(r'%(?:[0-9]+\$)?[-#+ 0,(]*[0-9]*(?:\.[0-9]+)?[a-zA-Z%]',t))
format_mismatches=[{'type':k[0],'name':k[1],'source':content(a[k]),'swedish':content(b[k])} for k in sorted(set(a)&set(b)) if placeholders(content(a[k]))!=placeholders(content(b[k]))]
result={'source_revision' :sha,'default_translatable_resources':len(a),'swedish_resources':len(b),'matching_keys':len(set(a)&set(b)),'missing_keys':[list(k) for k in missing],'identical_values':identical,'format_mismatches':format_mismatches,'note':'Resource presence does not establish Weblate translation percentage or semantic correctness.'}
(root/'audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v if not isinstance(v,list) else len(v) for k,v in result.items()}))
