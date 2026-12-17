import json
from pathlib import Path
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
P=Path(__file__).parent
terms={'Computer tree':'LDAP-träd för datorer','computer tree':'LDAP-träd för datorer','Group tree':'LDAP-träd för grupper','group tree':'LDAP-träd för grupper','User tree':'LDAP-träd för användare','user tree':'LDAP-träd för användare','Computer group tree':'LDAP-träd för datorgrupper','computer group tree':'LDAP-träd för datorgrupper'}
allr=json.loads((P/'reviewed-rows-all.json').read_text());targets={}
for x in allr:
 if x.get('context')=='LdapConfigurationPage' and x.get('source',{}).get('other') in terms and (x.get('resource','').endswith((':veyon_4_10',':veyon_4_11'))):
  targets[x['translation_id']]={'translation_id':x['translation_id'],'resource_string_id':x['resource_string_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'target':{'other':terms[x['source']['other']]},'old':x.get('reviewed_target')}
mem=json.loads((P/'review-batch-129.json').read_text())
for x in mem:
 if x['context']=='LdapConfigurationPage' and x['source'].get('other') in terms:
  x['target']={'other':terms[x['source']['other']]};x['matched_target']=x['target'];x['changed']=x['old']!=x['target'];targets[x['translation_id']]={'translation_id':x['translation_id'],'resource_string_id':x['resource_string_id'],'resource':x['resource'],'context':x['context'],'source':x['source'],'target':x['target'],'old':x['old'],'batch':'129'}
(P/'review-batch-129.json').write_text(json.dumps(mem,ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-129-strings.txt').write_text('\n'.join(x['target'].get('other','') for x in mem)+'\n')
from xml.sax.saxutils import escape
(P/'lint-129.ts').write_text('<?xml version="1.0" encoding="utf-8"?>\n<TS version="2.1" language="sv_SE">\n<context><name>Veyon 5.0 reused reviewed memory</name>\n'+''.join('<message><source>'+escape(x['source'].get('other',''))+'</source><translation>'+escape(x['target'].get('other',''))+'</translation></message>\n' for x in mem)+'</context></TS>\n')
E={line.split('=',1)[0]:line.split('=',1)[1].strip().strip('"\'') for line in (Path.home()/'.config/l10n/transifex.env').read_text().splitlines() if '=' in line and not line.startswith('#')};s=requests.Session();s.headers.update({'Authorization':'Bearer '+E['TRANSIFEX_TOKEN'],'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'});s.mount('https://',HTTPAdapter(max_retries=Retry(total=4,connect=4,read=3,status=3,backoff_factor=1,status_forcelist=(429,500,502,503,504),allowed_methods=frozenset(('GET','PATCH')),respect_retry_after_header=True)));B='https://rest.api.transifex.com';before=[];patched=[];read=[]
for x in targets.values():
 t=s.get(B+'/resource_translations/'+x['translation_id'],timeout=60);t.raise_for_status();ta=t.json()['data']['attributes'];got=ta.get('strings') or {};q=s.get(B+'/resource_strings/'+x['resource_string_id'],timeout=60);q.raise_for_status();src=q.json()['data']['attributes'].get('strings') or {};assert src==x['source'],x['translation_id'];x['api_old']=got;before.append({'translation_id':x['translation_id'],'resource_string_id':x['resource_string_id'],'source':src,'target':got})
 if got!=x['target']:
  r=s.patch(B+'/resource_translations/'+x['translation_id'],json={'data':{'type':'resource_translations','id':x['translation_id'],'attributes':{'strings':x['target']}}},timeout=60);r.raise_for_status();patched.append(x['translation_id'])
for x in targets.values():
 t=s.get(B+'/resource_translations/'+x['translation_id'],timeout=60);t.raise_for_status();got=t.json()['data']['attributes'].get('strings') or {};assert got==x['target'],x['translation_id'];read.append({'translation_id':x['translation_id'],'resource_string_id':x['resource_string_id'],'source':x['source'],'target':got})
for x in allr:
 z=targets.get(x.get('translation_id'))
 if z:
  x['reviewed_target']=z['target'];x['api_readback']=z['target'];x['review_status']='corrected-and-readback-confirmed';x['basis']='Retroactive terminology correction: LDAP search trees are named by the object type they contain.'
(P/'reviewed-rows-all.json').write_text(json.dumps(allr,ensure_ascii=False,indent=2)+'\n')
(P/'ldap-tree-terms-api.json').write_text(json.dumps({'preflight':before,'patched':len(patched),'readback':read,'confirmed':len(read)},ensure_ascii=False,indent=2)+'\n')
# Update canonical TMX entries for every retroactively corrected source/target pair.
import xml.etree.ElementTree as ET
TM=Path('/home/yeager/.codex/worktrees/0ad-review/swedish-tm/sv-transifex-veyon.tmx');ET.register_namespace('xml','http://www.w3.org/XML/1998/namespace');tree=ET.parse(TM);root=tree.getroot();body=root.find('.//body');by={u.get('tuid'):u for u in root.findall('.//tu')};ns={'xml':'http://www.w3.org/XML/1998/namespace'}
for x in targets.values():
 uid=x['resource_string_id']+':l:sv';tu=by.get(uid)
 if tu is None:tu=ET.SubElement(body,'tu',{'tuid':uid});by[uid]=tu
 for typ,val in [('project','Transifex:Veyon'),('resource',x['resource'].rsplit(':',1)[-1]),('source-string-id',x['resource_string_id']),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-17')]:
  prop=next((a for a in tu.findall('prop') if a.get('type')==typ),None)
  if prop is None:prop=ET.SubElement(tu,'prop',{'type':typ})
  prop.text=val
 se=tu.find("tuv[@xml:lang='en']/seg",ns);te=tu.find("tuv[@xml:lang='sv']/seg",ns)
 if se is None:se=ET.SubElement(ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'en'}),'seg')
 if te is None:te=ET.SubElement(ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':'sv'}),'seg')
 se.text=x['source'].get('other','');te.text=x['target'].get('other','')
tree.write(TM,encoding='utf-8',xml_declaration=True)
pr=json.loads((P/'review-progress.json').read_text());pr['api_readback_confirmed_corrections']+=len(patched);pr['last_updated']='2026-12-17';(P/'review-progress.json').write_text(json.dumps(pr,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'rows':len(targets),'patched':len(patched),'confirmed':len(read)}))
