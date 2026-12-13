import json,os,urllib.request,urllib.error,xml.etree.ElementTree as ET,subprocess
from pathlib import Path
D=Path(__file__).parent; batch=json.load(open(D/'live-batch.json')); rows=[]
changes={
 '3c6ef633cda7cc05fc207635eff4eabc':('Delning med användare på fjärrservrar är inte tillåten.','”Fjärranvändare” är otydligt; källan avser remote users i federation. Explicit formulering klargör räckvidden.'),
 '4d053dfb4071972e57dd7bcb0f1693f4':('Kontogränsen för den här instansen har nåtts.','Kortare, naturlig svenska med bibehållen betydelse.'),
 '68a06503965c364b9ac7097d3f56b70e':('Din administratör har infört en policy som gör att delningar upphör att gälla efter %d dagar.','Lättare meningsbyggnad; %d bevarad.'),
 '62b961d049d3b149b37c9035b7738b9a':('Elektroniskt bokdokument','Svensk beskrivande term i MIME-typ-listan.'),
 '9f2ebb6f609da9b75c46d15c53cadbf7':('Web Open Font Format-teckensnitt','Produkt-/formatnamnet bibehålls.'),
}
for a in batch['rows']:
 sid=a['source_id']; key=sid.rsplit(':s:',1)[1]; before=a['target']; after=dict(before); status='unchanged'
 if key in changes:
  after['other'],reason=changes[key]; status='pending-write'
 else: reason='Radgranskad mot källtext, occurrences och närliggande delnings-/filtypsterminologi; befintlig svenska behålls.'
 rows.append({'id':a['translation_id'],'resource_string_id':sid,'source':a['source'],'target_before':before,'target_after':after,'live_target_after':before,'context':a['context'],'developer_comment':a['developer_comment'],'occurrences':a['occurrences'],'reviewed_before':a['reviewed'],'write_status':status,'decision':'change' if after!=before else 'keep','reason':reason})
TOKEN=next(x.split('=',1)[1].strip().strip('"\'') for x in open(os.path.expanduser('~/.config/l10n/transifex.env')) if x.startswith('TRANSIFEX_TOKEN=')); H={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
verified=0; blocked=[]
for row in rows:
 if row['write_status']!='pending-write': continue
 url='https://rest.api.transifex.com/resource_translations/'+row['id']; payload=json.dumps({'data':{'id':row['id'],'type':'resource_translations','attributes':{'strings':row['target_after']}}}).encode(); req=urllib.request.Request(url,data=payload,headers=H,method='PATCH')
 try:
  with urllib.request.urlopen(req) as res: response=json.load(res)
  live=response['data']['attributes']['strings']; row['live_target_after']=live
  if live==row['target_after']: row['write_status']='readback-verified'; verified+=1
  else: row['write_status']='readback-mismatch'
 except urllib.error.HTTPError as e:
  body=e.read().decode(errors='replace'); row['write_status']='blocked-reviewed-lock' if e.code==403 and 'reviewed' in body.lower() else f'http-{e.code}'; row['error']=body; blocked.append(row['resource_string_id']);
  # Refetch to record authoritative live value
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers=H)) as res: row['live_target_after']=json.load(res)['data']['attributes']['strings']
  except Exception as x: row['readback_error']=str(x)
D.joinpath('reviewed-2026-12-13.json').write_text(json.dumps({'project':'Nextcloud','resource':'o:nextcloud:p:nextcloud:r:core','language':'sv','date':'2026-12-13','batch':'core-0002','row_count':len(rows),'changed':len(changes),'readback_verified':verified,'blocked_corrections':len(blocked),'reviewer_flag':'unchanged','rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n"\n"')+'"'
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Daniel Nylander\\n"','"Language-Team: Swedish\\n"','"Language: sv\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for r in rows:
 for f,s in r['source'].items(): po += [f'#: {r["resource_string_id"]}','msgctxt '+q(r['resource_string_id']+'|'+f),'msgid '+q(s),'msgstr '+q(r['target_after'][f]),'']
(D/'nextcloud-core-batch-002.sv.po').write_text('\n'.join(po))
(D/'targets.txt').write_text('\n'.join(v for r in rows for v in r['target_after'].values())+'\n')
root=ET.Element('tmx',version='1.4'); ET.SubElement(root,'header',{'creationtool':'l10n-review','creationtoolversion':'1.0','segtype':'sentence','adminlang':'en','srclang':'en','datatype':'PlainText'}); body=ET.SubElement(root,'body')
for r in rows:
 for f,s in r['source'].items():
  tu=ET.SubElement(body,'tu',tuid=r['id']+':'+f); ET.SubElement(tu,'prop',type='x-project').text='Nextcloud'; ET.SubElement(tu,'prop',type='x-resource').text='core'; ET.SubElement(tu,'prop',type='x-review-date').text='2026-12-13'; ET.SubElement(tu,'prop',type='x-reviewed').text='true'; ET.SubElement(tu,'prop',type='x-write-status').text=r['write_status']
  for l,v in [('en',s),('sv',r['target_after'][f])]: ET.SubElement(ET.SubElement(tu,'tuv',{'xml:lang':l}),'seg').text=v
ET.indent(root,space='  '); ET.ElementTree(root).write(D/'sv-transifex-nextcloud-core-batch-002-20261213.tmx',encoding='UTF-8',xml_declaration=True)
(D/'README.md').write_text(f'# Nextcloud Core — batch 2\n\nGranskade {len(rows)} rader utan tidigare per-rad bevis. Föreslagna språkändringar: {len(changes)}; API readback-verifierade: {verified}; låsta: {len(blocked)}. Reviewer-status lämnades orörd. Beslut med käll-ID, occurrences och motivering finns i JSON.\n')
print('reviewed',len(rows),'writes_verified',verified,'blocked',len(blocked))
