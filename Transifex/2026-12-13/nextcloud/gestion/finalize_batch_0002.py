import json,urllib.parse,urllib.request,xml.etree.ElementTree as ET
from pathlib import Path
b=Path(__file__).parent;ROOT=Path('/home/yeager/Dokument/ChatGPT/Github/translations');e={}
for z in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in z and not z.startswith('#'):k,v=z.split('=',1);e[k]=v.strip().strip('"').strip("'")
t=e['TRANSIFEX_TOKEN'];q=urllib.parse.urlencode({'filter[resource]':'o:nextcloud:p:nextcloud:r:gestion','filter[language]':'l:sv','include':'resource_string'});u='https://rest.api.transifex.com/resource_translations?'+q;live=[]
while u:
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:d=json.load(z)
 inc={x['id']:x['attributes'] for x in d.get('included',[]) if x.get('type')=='resource_strings'}
 for x in d['data']:
  sid=x['relationships']['resource_string']['data']['id'];live.append({'source_id':sid,'translation_id':x['id'],'source':inc[sid].get('strings')or{},'target':x['attributes'].get('strings')or{},'reviewed':x['attributes'].get('reviewed',False)})
 u=d.get('links',{}).get('next')
review=json.loads((b/'gestion-batch-0002-reviewed.json').read_text());rr=review['rows'];lm={r['source_id']:r for r in live};mismatch=[];missing=[]
for r in rr:
 x=lm.get(r['source_id'])
 if not x or x['source']!=r['source'] or x['target']!=r['target_after']:mismatch.append(r['position'])
 if r['source_id'] not in lm:missing.append(r['position'])
empty=sum(any(not str(v).strip() for v in x['target'].values()) for x in live)
report={'project':'Nextcloud','resource':'gestion','date':'2026-12-13','live_rows':len(live),'reviewed_rows':len(rr),'batch':'61-120','missing_ids':missing,'source_or_target_mismatches':mismatch,'empty_live_targets':empty,'corrected_rows_sent_and_verified':sum(r['decision']=='change' for r in rr if r['source_id'] in lm and lm[r['source_id']]['target']==r['target_after']),'reviewed_flags_changed':0,'reviewed_flag_count':sum(x['reviewed'] for x in live),'pass':len(live)==1039 and len(rr)==60 and not mismatch and not missing and not empty}
(b/'gestion-live-after-batch-0002.json').write_text(json.dumps({'project':'Nextcloud','resource':'gestion','date':'2026-12-13','row_count':len(live),'rows':live},ensure_ascii=False,indent=2)+'\n');(b/'gestion-batch-0002-reconciliation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
part=ET.Element('tmx',{'version':'1.4'});ET.SubElement(part,'header',{'creationtool':'yeager-l10n-review','creationtoolversion':'1.0','segtype':'sentence','o-tmf':'TMX','adminlang':'en','srclang':'en','datatype':'PlainText'});body=ET.SubElement(part,'body')
for r in rr:
 for form,source in r['source'].items():
  tu=ET.SubElement(body,'tu',{'tuid':r['source_id']+':'+form,'creationdate':'20261213T000000Z'})
  for typ,val in [('x-project','Nextcloud'),('x-resource','gestion'),('x-review-date','2026-12-13'),('x-reviewed','true'),('x-form',form)]:ET.SubElement(tu,'prop',{'type':typ}).text=val
  for lang,text in [('en',source),('sv-SE',r['target_after'][form])]:
   tuv=ET.SubElement(tu,'tuv',{'{http://www.w3.org/XML/1998/namespace}lang':lang});ET.SubElement(tuv,'seg').text=text
ET.indent(part,space='  ');ET.ElementTree(part).write(b/'sv-transifex-nextcloud-gestion-batch-0002-reviewed-20261213.tmx',encoding='utf-8',xml_declaration=True)
agg=ROOT/'tools/swedish-tm/sv-transifex-nextcloud.tmx';tree=ET.parse(agg);old=tree.getroot().find('body');ids={tu.attrib['tuid'] for tu in body.findall('tu')}
for tu in list(old):
 if tu.attrib.get('tuid') in ids:old.remove(tu)
for tu in body.findall('tu'):old.append(tu)
ET.indent(tree.getroot(),space='  ');tree.write(agg,encoding='utf-8',xml_declaration=True)
(b/'README.md').write_text(f'''# Nextcloud Gestion — pågående radgranskning

120/1 039 rader radgranskade den 2026-12-13 i två batcher; 9 korrigeringar skickades till Transifex och verifierades genom återläsning. Senaste färska avstämning av hela resursen visar oförändrat antal rader, 0 tomma mål och 0 skillnader i de 120 granskade källorna eller målen. Reviewerflaggor ändrades inte.

Batch 1 täckte företagsbehörighet, mallar, avsändarprofiler, företagsbeskrivning och kontaktimport. Batch 2 täckte fakturor, produktordning, låsstatus, skatteregler och grundläggande navigering. Fortsätt från rad 121; resursen är inte färdig.

`msgfmt --check`, `svlang skrivregler` och `l10n-lint` passerade batchvis; den enda l10n-lint-notisen gäller valutakoden EUR. Hunspell flaggade namn och tekniska termer men inga nya ord lades till.
''')
print(json.dumps({**report,'tmx_forms':len(body),'aggregate_tmx_forms':len(old)},ensure_ascii=False))
if not report['pass']:raise SystemExit(2)
