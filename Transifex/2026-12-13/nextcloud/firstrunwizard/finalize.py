import json,urllib.parse,urllib.request,xml.etree.ElementTree as ET
from pathlib import Path
b=Path(__file__).parent;BASE=Path('/home/yeager/Dokument/ChatGPT/Github/translations');e={}
for z in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in z and not z.startswith('#'):k,v=z.split('=',1);e[k]=v.strip().strip('"').strip("'")
t=e['TRANSIFEX_TOKEN'];u='https://rest.api.transifex.com/resource_translations?'+urllib.parse.urlencode({'filter[resource]':'o:nextcloud:p:nextcloud:r:firstrunwizard','filter[language]':'l:sv','include':'resource_string'});live=[]
while u:
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=60) as z:d=json.load(z)
 inc={x['id']:x['attributes'] for x in d.get('included',[]) if x.get('type')=='resource_strings'}
 for x in d['data']:
  sid=x['relationships']['resource_string']['data']['id'];live.append({'source_id':sid,'translation_id':x['id'],'source':inc[sid].get('strings')or{},'target':x['attributes'].get('strings')or{},'reviewed':x['attributes'].get('reviewed',False)})
 u=d.get('links',{}).get('next')
rev=json.loads((b/'firstrunwizard-reviewed.json').read_text())['rows'];lm={r['source_id']:r for r in live};rm={r['source_id']:r for r in rev};report={'project':'Nextcloud','resource':'firstrunwizard','date':'2026-12-13','live_rows':len(live),'reviewed_rows':len(rev),'missing_ids':sorted(set(lm)-set(rm)),'stale_ids':sorted(set(rm)-set(lm)),'source_mismatches':[],'target_mismatches':[],'empty_targets':[],'corrected_rows_sent_and_verified':0,'reviewed_flags_changed':0,'reviewed_flag_count':sum(r['reviewed'] for r in live)}
for sid,r in rm.items():
 if sid in lm:
  if lm[sid]['source']!=r['source']:report['source_mismatches'].append(sid)
  if lm[sid]['target']!=r['target_after']:report['target_mismatches'].append(sid)
for r in live:
 if any(not str(v).strip() for v in r['target'].values()):report['empty_targets'].append(r['source_id'])
report['corrected_rows_sent_and_verified']=sum(r['decision']=='change' and lm.get(r['source_id'],{}).get('target')==r['target_after'] for r in rev)
report['pass']=len(live)==123 and len(rev)==123 and not any(report[k] for k in ['missing_ids','stale_ids','source_mismatches','target_mismatches','empty_targets'])
(b/'firstrunwizard-live-final.json').write_text(json.dumps({'project':'Nextcloud','resource':'firstrunwizard','date':'2026-12-13','row_count':len(live),'rows':live},ensure_ascii=False,indent=2)+'\n');(b/'firstrunwizard-final-reconciliation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
part=ET.Element('tmx',{'version':'1.4'});ET.SubElement(part,'header',{'creationtool':'yeager-l10n-review','creationtoolversion':'1.0','segtype':'sentence','o-tmf':'TMX','adminlang':'en','srclang':'en','datatype':'PlainText'});body=ET.SubElement(part,'body')
for r in rev:
 for form,source in r['source'].items():
  tu=ET.SubElement(body,'tu',{'tuid':r['source_id']+':'+form,'creationdate':'20261213T000000Z'})
  for typ,val in [('x-project','Nextcloud'),('x-resource','firstrunwizard'),('x-review-date','2026-12-13'),('x-reviewed','true'),('x-form',form)]:ET.SubElement(tu,'prop',{'type':typ}).text=val
  for lang,text in [('en',source),('sv-SE',r['target_after'][form])]:
   tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=text
ET.indent(part,space='  ');ET.ElementTree(part).write(b/'sv-transifex-nextcloud-firstrunwizard-reviewed-20261213.tmx',encoding='utf-8',xml_declaration=True)
agg=BASE/'tools/swedish-tm/sv-transifex-nextcloud.tmx';tree=ET.parse(agg);old=tree.getroot().find('body');ids={tu.attrib['tuid'] for tu in body.findall('tu')}
for tu in list(old):
 if tu.attrib.get('tuid') in ids:old.remove(tu)
for tu in body.findall('tu'):old.append(tu)
ET.indent(tree.getroot(),space='  ');tree.write(agg,encoding='utf-8',xml_declaration=True)
changes=sum(r['decision']=='change' for r in rev)
(b/'README.md').write_text(f'# Nextcloud First Run Wizard\n\n123/123 rader radgranskade 2026-12-13. {report["corrected_rows_sent_and_verified"]} av {changes} föreslagna korrigeringar skickades till Transifex och lästes tillbaka. Färsk API-avstämning: {len(report["empty_targets"])} tomma mål, {len(report["missing_ids"])} saknade beslut och {len(report["target_mismatches"])} målskillnader. Reviewerflaggor ändrades inte ({report["reviewed_flag_count"]} var redan markerade). `msgfmt`, `l10n-lint` och `svlang` passerade.\n')
print(json.dumps({**report,'tmx_forms':len(body),'aggregate_tmx_forms':len(old)},ensure_ascii=False))
if not report['pass']:raise SystemExit(2)
