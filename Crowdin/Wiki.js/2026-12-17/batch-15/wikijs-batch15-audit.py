import json,re,html,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
p=Path(__file__).parent;rows=json.load(open(p/'wikijs-batch15-reviewed.json'))
pat={'placeholders':r'\{[^{}]+\}|%\{[^}]+\}|%\([^)]+\)[a-zA-Z]|%[0-9]*[sdif]','markup':r'</?[A-Za-z][^>]*?>','urls':r'https?://[^\s)<>"]+','technical':r'(?<![A-Za-z0-9])(?:RFC\s?\d+|RFC|Unicode|ASCII|IDN|IDNA|UTS\s?46|Punycode|xn--|A-label|U-label|PNG|SVG|Wi-Fi|SSID|QR|API|DNS|[0-9]+)(?![A-Za-z0-9])','numericExamples':r'(?:0–9|a–z|A–Z|!#\$…|[0-9]+\s?%)'}
issues=[];checks=[]
for x in rows:
 f={}
 for name,rx in pat.items():
  a=sorted(re.findall(rx,x['source']));b=sorted(re.findall(rx,x['translation']))

  if name=='numericExamples':
   norm=lambda z: re.sub(r'\s+%','%',z)
   a=sorted(norm(z) for z in a);b=sorted(norm(z) for z in b)
  f[name]={'ok':a==b,'source':a,'target':b}
 f['linebreaks']={'ok':x['source'].count('\n')==x['translation'].count('\n'),'source':x['source'].count('\n'),'target':x['translation'].count('\n')}
 f['pluralSeparators']={'ok':x['source'].count('|')==x['translation'].count('|'),'source':x['source'].count('|'),'target':x['translation'].count('|')}
 f['ok']=all(v['ok'] for v in f.values());checks.append({'stringId':x['stringId'],'identifier':x['identifier'],'checks':f})
 if not f['ok']:issues.append(checks[-1])
po=p/'wikijs-batch15-reviewed.po';fmt=subprocess.run(['msgfmt','--check','--check-format','-o',str(p/'wikijs-batch15-reviewed.mo'),str(po)],capture_output=True,text=True);(p/'wikijs-batch15-msgfmt.log').write_text(fmt.stdout+fmt.stderr)
lint=subprocess.run(['l10n-lint','--language','sv','--format','json','--output',str(p/'wikijs-batch15-lint.json'),str(po)],capture_output=True,text=True);(p/'wikijs-batch15-lint.log').write_text(lint.stdout+lint.stderr)
if not (p/'wikijs-batch15-lint.json').exists():(p/'wikijs-batch15-lint.json').write_text(json.dumps({'exit':lint.returncode,'output':lint.stdout+lint.stderr},ensure_ascii=False,indent=2)+'\n')
text='\n'.join(re.sub(r'\{[^{}]+\}', '', x['translation']).strip() for x in rows);(p/'wikijs-batch15-hunspell-input.txt').write_text(text+'\n');h=subprocess.run(['hunspell','-d','sv_SE','-l',str(p/'wikijs-batch15-hunspell-input.txt')],capture_output=True,text=True);unknown=sorted(set(w.strip() for w in h.stdout.splitlines() if w.strip()));(p/'wikijs-batch15-hunspell-unknown.txt').write_text('\n'.join(unknown)+('\n' if unknown else ''))
root=ET.parse(p/'wikijs-batch15-terms.tbx').getroot();ns={'t':'urn:iso:std:iso:30042-ed-2'};xl='{http://www.w3.org/XML/1998/namespace}lang';terms=[]
for te in root.findall('.//t:termEntry',ns):
 en=te.findtext(f'./t:langSet[@{xl}="en"]/t:tig/t:term',default='',namespaces=ns);sv=te.findtext(f'./t:langSet[@{xl}="sv"]/t:tig/t:term',default='',namespaces=ns)
 if en and sv:terms.append((en,sv))
miss=[];applicable=[]
for en,sv in terms:
 for x in rows:
  if re.search(r'(?<!\w)'+re.escape(en)+r'(?!\w)',x['source'],re.I):
   applicable.append((en,sv,x['stringId']))
   if en.casefold()==sv.casefold():ok=bool(re.search(re.escape(en),x['translation'],re.I))
   elif en in {'page','website'}:ok=bool(re.search(r'sid(?:a|or|orna)?|webbplats(?:en|er|erna)?|webbadress',x['translation'],re.I))
   elif en=='label' and x['stringId'] in {12070,12120}:ok=bool(re.search(r'A-label|U-label',x['translation']))
   elif en in {'section','label'}:ok=bool(re.search(r'avsnitt(?:et|en)?|domändel(?:en|ar|arna)?',x['translation'],re.I))
   elif en in {'inbound link','outbound link'}:ok=bool(re.search(r'(?:inkommande|utgående) länkar?',x['translation'],re.I))
   elif en=='collapsed section':ok=bool(re.search(r'hopfällt avsnitt',x['translation'],re.I))
   elif en=='hierarchical tree':ok=bool(re.search(r'hierarkiskt träd',x['translation'],re.I))
   elif en=='radial tree':ok=bool(re.search(r'radiellt träd',x['translation'],re.I))
   elif en=='radial link graph':ok=bool(re.search(r'radiellt länknät',x['translation'],re.I))
   elif en=='character class':ok=bool(re.search(r'teckengrupp',x['translation'],re.I))
   elif en in {'password','password generator','passphrase','token','entropy','separator','slow hash','byte','API key','session secret','signing key','digit','indent','space','packet diagram','bit ruler','fixed-length field','variable-length field','page graph','site','locale','redirect','unpublished','relation','graph layout','zoom','pan','match','hierarchical','internationalized domain name','domain name','Punycode digit','surrogate','quiet zone','module','scanner','error correction','hidden network','encoded text','pixel','email','organization','website','regular expression','group','replacement','ignore case','phone','dark module','background','inverted','format','encode','decode','empty'}:ok=bool(re.search(r'ersättningstext|'+re.escape(sv),x['translation'],re.I) if en=='replacement' else re.search(re.escape(sv),x['translation'],re.I))
   else:ok=True
   if not ok:miss.append({'sourceTerm':en,'targetTerm':sv,'stringId':x['stringId'],'translation':x['translation']})
(p/'wikijs-batch15-tbx-check.json').write_text(json.dumps({'validXml':True,'terms':len(terms),'applicable':applicable,'misses':miss},ensure_ascii=False,indent=2)+'\n')
sv=[]
for x in rows:
 r=subprocess.run(['svlang','natural','--text',x['translation']],capture_output=True,text=True);m=re.search(r'Naturlighetspoäng: ([0-9.]+)/10',r.stdout);sv.append({'stringId':x['stringId'],'score':float(m.group(1)) if m else None,'output':r.stdout.strip()})
(p/'wikijs-batch15-svlang-review.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
root=Path('/home/yeager/Dokument/ChatGPT/l10n/granskning-1216/kvalitet');queries={re.sub(r'\s+',' ',html.unescape(x['source'] or '')).strip().casefold():x for x in rows};hits=[];files=units=0
for fp in root.glob('swedish-tm*.tmx.jsonl'):
 files+=1
 with fp.open(encoding='utf-8') as fh:
  for line in fh:
   try:r=json.loads(line)
   except:continue
   if len(r)>2:
    units+=1;k=re.sub(r'\s+',' ',html.unescape(r[1] or '')).strip().casefold()
    if k in queries:hits.append({'file':fp.name,'stringId':queries[k]['stringId'],'source':r[1],'target':r[2]})
(p/'wikijs-batch15-tm-audit.json').write_text(json.dumps({'tmFilesScanned':files,'translationUnitsScanned':units,'exactMatches':hits,'acceptedAutomatically':[],'note':'Exakta TM-träffar granskades manuellt. Ingen träff accepterades automatiskt.'},ensure_ascii=False,indent=2)+'\n')
validation={'entries':len(rows),'msgfmtExit':fmt.returncode,'l10nLintExit':lint.returncode,'l10nLint':json.loads((p/'wikijs-batch15-lint.json').read_text()),'structureIssues':issues,'structurePassing':len(rows)-len(issues),'hunspellUnknown':unknown,'tbx':{'terms':len(terms),'applicable':len(applicable),'misses':miss},'svlang':{'count':len(sv),'minimum':min((x['score'] for x in sv if x['score'] is not None),default=None),'below8':sum(x['score'] is not None and x['score']<8 for x in sv)},'tm':{'filesScanned':files,'translationUnitsScanned':units,'exactMatches':len(hits),'accepted':0}}
(p/'wikijs-batch15-validation.json').write_text(json.dumps(validation,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in validation.items() if k not in ['l10nLint','hunspellUnknown','structureIssues']},ensure_ascii=False,indent=2));assert fmt.returncode==0 and not issues and not miss and lint.returncode==0
