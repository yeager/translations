import base64,json,re,subprocess,urllib.request,urllib.error,xml.etree.ElementTree as ET
from pathlib import Path
ROOT=Path('/home/yeager/Dokument/ChatGPT/Github/translations'); B=ROOT/'Transifex/2026-12-13/nextcloud'; REPO='yeager/swedish-tm'; FILE='sv-transifex-nextcloud.tmx'; token=subprocess.check_output(['gh','auth','token'],text=True).strip(); api=f'https://api.github.com/repos/{REPO}'; headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.github+json','X-GitHub-Api-Version':'2022-11-28','User-Agent':'yeager-l10n-review','Content-Type':'application/json'}
def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers=headers),timeout=120) as r:return r.read()
def post(url,obj,method='POST'):
 data=json.dumps(obj,ensure_ascii=False).encode();q=urllib.request.Request(url,data=data,headers=headers,method=method)
 with urllib.request.urlopen(q,timeout=240) as r:return json.loads(r.read())
# Fetch the authoritative remote blob by raw URL, then patch only the 24 affected TU blocks.
ref=json.loads(get(api+'/git/ref/heads/main'));parent=ref['object']['sha'];commit=json.loads(get(api+'/git/commits/'+parent));entry=json.loads(get(api+'/contents/'+FILE+'?ref=main'));raw=urllib.request.Request(entry['download_url'],headers={'Authorization':'Bearer '+token,'User-Agent':'yeager-l10n-review'})
with urllib.request.urlopen(raw,timeout=180) as r: text=r.read().decode('utf-8')
root=ET.fromstring(text);before_count=len(root.find('body').findall('tu'));updates=[];replaced=0;added=0
for resource in ('android-common','auto_groups'):
 data=json.loads((B/resource/f'{resource}-reviewed.json').read_text())
 for row in data['rows']:
  for form,source in row['source'].items():
   tid=row['source_id']+':'+form;tu=ET.Element('tu',{'tuid':tid,'creationdate':'20261213T000000Z'})
   for typ,val in [('x-project','Nextcloud'),('x-resource',resource),('x-review-date','2026-12-13'),('x-reviewed','true'),('x-form',form)]:ET.SubElement(tu,'prop',{'type':typ}).text=val
   for lang,target in [('en',source),('sv-SE',row['target_after'][form])]:
    tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=target
   frag='    '+ET.tostring(tu,encoding='unicode')
   pattern=re.compile(r'<tu\b(?=[^>]*\btuid="'+re.escape(tid)+r'")[^>]*>.*?</tu>',re.S)
   text2,n=pattern.subn(frag,text,count=1)
   if n: text=text2;replaced+=1
   else: text=text.replace('</body>',frag+'\n</body>',1);added+=1
   updates.append(tid)
check=ET.fromstring(text);after_count=len(check.find('body').findall('tu'))
if after_count != before_count+added:raise SystemExit(('TMX unit count mismatch',before_count,after_count,added))
# Verify all 24 updated target forms in resulting XML.
by={x.attrib.get('tuid'):x for x in check.find('body').findall('tu')}
for resource in ('android-common','auto_groups'):
 data=json.loads((B/resource/f'{resource}-reviewed.json').read_text())
 for row in data['rows']:
  for form,source in row['source'].items():
   tu=by[row['source_id']+':'+form]; sv=tu.find("tuv[@xml:lang='sv-SE']",{'xml':'http://www.w3.org/XML/1998/namespace'}); en=tu.find("tuv[@xml:lang='en']",{'xml':'http://www.w3.org/XML/1998/namespace'})
   if sv is None or ''.join(sv.itertext())!=row['target_after'][form] or en is None or ''.join(en.itertext())!=source:raise SystemExit(('TMX readback mismatch',row['source_id'],form,repr(''.join(sv.itertext()) if sv is not None else None),repr(row['target_after'][form]),repr(''.join(en.itertext()) if en is not None else None),repr(source)))
content=text.encode('utf-8');blob=post(api+'/git/blobs',{'content':base64.b64encode(content).decode(),'encoding':'base64'});tree=post(api+'/git/trees',{'base_tree':commit['tree']['sha'],'tree':[{'path':FILE,'mode':'100644','type':'blob','sha':blob['sha']}]});new=post(api+'/git/commits',{'message':'Update reviewed Nextcloud Android translation memory','tree':tree['sha'],'parents':[parent]});post(api+'/git/refs/heads/main',{'sha':new['sha'],'force':False},'PATCH')
# Save exact remote result to translations backup; it will be copied to yeager/translations separately.
(ROOT/'tools/swedish-tm').mkdir(parents=True,exist_ok=True);(ROOT/'tools/swedish-tm'/FILE).write_bytes(content)
(B/'remote-tmx-reconciliation.json').write_text(json.dumps({'repo':REPO,'branch':'main','commit':new['sha'],'file':FILE,'units_before':before_count,'units_after':after_count,'updated_existing_tus':replaced,'added_tus':added,'reviewed_forms':len(updates),'verified':True},ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'repo':REPO,'commit':new['sha'],'before':before_count,'after':after_count,'updated':replaced,'added':added,'verified_forms':len(updates)},ensure_ascii=False))
