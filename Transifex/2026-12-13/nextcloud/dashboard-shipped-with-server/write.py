import json,os,urllib.request,urllib.error,xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent; data=json.load(open(D/'review-decisions.json')); rows=data['rows']; TOKEN=next(x.split('=',1)[1].strip().strip('"\'') for x in open(os.path.expanduser('~/.config/l10n/transifex.env')) if x.startswith('TRANSIFEX_TOKEN=')); H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}; verified=0; blocked=0
for r in rows:
 if r['write_status']!='pending-write': continue
 url='https://rest.api.transifex.com/resource_translations/'+r['id']; body=json.dumps({'data':{'id':r['id'],'type':'resource_translations','attributes':{'strings':r['target_after']}}}).encode(); req=urllib.request.Request(url,data=body,headers=H,method='PATCH')
 try:
  with urllib.request.urlopen(req) as res: live=json.load(res)['data']['attributes']['strings']
  r['live_target_after']=live; r['write_status']='readback-verified' if live==r['target_after'] else 'readback-mismatch'; verified+=r['write_status']=='readback-verified'
 except urllib.error.HTTPError as e:
  r['error']=e.read().decode(errors='replace'); r['write_status']='blocked-reviewed-lock' if e.code==403 and 'reviewed' in r['error'].lower() else f'http-{e.code}'; blocked+=1
  with urllib.request.urlopen(urllib.request.Request(url,headers=H)) as res: r['live_target_after']=json.load(res)['data']['attributes']['strings']
 if not r.get('live_target_after'): r['live_target_after']=r['target_before']
data.update({'changed':sum(r['decision']=='change' for r in rows),'readback_verified':verified,'blocked_corrections':blocked,'reviewer_flag':'unchanged'}); (D/'reviewed-2026-12-13.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n"\n"')+'"'
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Daniel Nylander\\n"','"Language-Team: Swedish\\n"','"Language: sv\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for r in rows:
 for f,s in r['source'].items(): po += [f'#: {r["resource_string_id"]}','msgctxt '+q(r['resource_string_id']+'|'+f),'msgid '+q(s),'msgstr '+q(r['target_after'][f]),'']
(D/'nextcloud-dashboard-shipped-with-server.sv.po').write_text('\n'.join(po)); (D/'targets.txt').write_text('\n'.join(v for r in rows for v in r['target_after'].values())+'\n')
root=ET.Element('tmx',version='1.4'); ET.SubElement(root,'header',{'creationtool':'l10n-review','creationtoolversion':'1.0','segtype':'sentence','adminlang':'en','srclang':'en','datatype':'PlainText'}); body=ET.SubElement(root,'body')
for r in rows:
 for f,s in r['source'].items():
  tu=ET.SubElement(body,'tu',tuid=r['id']+':'+f); ET.SubElement(tu,'prop',type='x-project').text='Nextcloud'; ET.SubElement(tu,'prop',type='x-resource').text='core'; ET.SubElement(tu,'prop',type='x-review-date').text='2026-12-13'; ET.SubElement(tu,'prop',type='x-reviewed').text='true'; ET.SubElement(tu,'prop',type='x-write-status').text=r['write_status']
  for l,v in [('en',s),('sv',r['target_after'][f])]: ET.SubElement(ET.SubElement(tu,'tuv',{'xml:lang':l}),'seg').text=v
ET.indent(root,space='  '); ET.ElementTree(root).write(D/'sv-transifex-nextcloud-dashboard-shipped-with-server-20261213.tmx',encoding='UTF-8',xml_declaration=True)
(D/'README.md').write_text(f'# Nextcloud Dashboard — dashboard review\n\nGranskade {len(rows)} rader. {data["changed"]} ändringar föreslogs, {verified} readback-verifierade; {blocked} låsta. Reviewer-status orörd. Per-rad beslut och pluralformer finns i JSON.\n')
print('reviewed',len(rows),'changed',data['changed'],'verified',verified,'blocked',blocked)
