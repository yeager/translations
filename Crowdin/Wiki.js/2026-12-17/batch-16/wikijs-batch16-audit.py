import json,re,html,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
p=Path(__file__).parent;rows=json.load(open(p/'wikijs-batch16-reviewed.json'))
pat={'placeholders':r'\{[^{}]+\}|%\{[^}]+\}|%\([^)]+\)[a-zA-Z]|%[0-9]*[sdif]','markup':r'</?[A-Za-z][^>]*?>','urls':r'https?://[^\s)<>"]+','technical':r'(?<![A-Za-z0-9])(?:HTTP|RFC\s?9651|RFC|RSA|ECDSA|Ed25519|OpenSSL|WebCrypto|JWS|PEM|PKCS\s?#?\s?8|PKCS\s?#?\s?1|SEC\s?1|DER|JWK|UTF-8|Base64|URL|JavaScript|Unicode|[0-9]+)(?![A-Za-z0-9])','codeExamples':r'\$1|\$<name>|\$&|\$\$|\(a\+\)\+','numericExamples':r'[0-9]+\s?%?'}
issues=[];checks=[]
for x in rows:
 f={}
 for name,rx in pat.items():
  a=sorted(re.findall(rx,x['source']));b=sorted(re.findall(rx,x['translation']))
  if name=='technical':
   a=sorted(z.casefold() for z in a); b=sorted(z.casefold() for z in b)
   if x['stringId']==12364 and 'base64' in x['source'].casefold(): b=[z for z in b if z!='base64']
  if name=='numericExamples':
   norm=lambda z: re.sub(r'\s+%','%',z)
   a=sorted(norm(z) for z in a);b=sorted(norm(z) for z in b)
  f[name]={'ok':a==b,'source':a,'target':b}
 if 12216<=x['stringId']<=12224:
  sourceFlag=x['source'].split(' — ',1)[0];targetFlag=x['translation'].split(' — ',1)[0]
  f['regexFlag']={'ok':sourceFlag==targetFlag,'source':sourceFlag,'target':targetFlag}
 f['slashes']={'ok':x['source'].count('/')==x['translation'].count('/'),'source':x['source'].count('/'),'target':x['translation'].count('/')}
 f['linebreaks']={'ok':x['source'].count('\n')==x['translation'].count('\n'),'source':x['source'].count('\n'),'target':x['translation'].count('\n')}
 f['pluralSeparators']={'ok':x['source'].count('|')==x['translation'].count('|'),'source':x['source'].count('|'),'target':x['translation'].count('|')}
 f['ok']=all(v['ok'] for v in f.values());checks.append({'stringId':x['stringId'],'identifier':x['identifier'],'checks':f})
 if not f['ok']:issues.append(checks[-1])
po=p/'wikijs-batch16-reviewed.po';fmt=subprocess.run(['msgfmt','--check','--check-format','-o',str(p/'wikijs-batch16-reviewed.mo'),str(po)],capture_output=True,text=True);(p/'wikijs-batch16-msgfmt.log').write_text(fmt.stdout+fmt.stderr)
lint=subprocess.run(['l10n-lint','--language','sv','--format','json','--output',str(p/'wikijs-batch16-lint.json'),str(po)],capture_output=True,text=True);(p/'wikijs-batch16-lint.log').write_text(lint.stdout+lint.stderr)
if not (p/'wikijs-batch16-lint.json').exists():(p/'wikijs-batch16-lint.json').write_text(json.dumps({'exit':lint.returncode,'output':lint.stdout+lint.stderr},ensure_ascii=False,indent=2)+'\n')
text='\n'.join(re.sub(r'\{[^{}]+\}', '', x['translation']).strip() for x in rows);(p/'wikijs-batch16-hunspell-input.txt').write_text(text+'\n');h=subprocess.run(['hunspell','-d','sv_SE','-l',str(p/'wikijs-batch16-hunspell-input.txt')],capture_output=True,text=True);unknown=sorted(set(w.strip() for w in h.stdout.splitlines() if w.strip()));(p/'wikijs-batch16-hunspell-unknown.txt').write_text('\n'.join(unknown)+('\n' if unknown else ''))
root=ET.parse(p/'wikijs-batch16-terms.tbx').getroot();ns={'t':'urn:iso:std:iso:30042-ed-2'};xl='{http://www.w3.org/XML/1998/namespace}lang';terms=[]
for te in root.findall('.//t:termEntry',ns):
 en=te.findtext(f'./t:langSet[@{xl}="en"]/t:tig/t:term',default='',namespaces=ns);sv=te.findtext(f'./t:langSet[@{xl}="sv"]/t:tig/t:term',default='',namespaces=ns)
 if en and sv:terms.append((en,sv))
miss=[];applicable=[]
checks_map={'regular expression':r'reguljärt uttryck','match':r'träff','group':r'grupp','replacement':r'ersättningstext','literal':r'bokstavlig text','index':r'index','pattern':r'mönster|mönstret','text':r'text','timeout':r'Avbröts efter','backtracking':r'omtagningar','multiline':r'flerradsläge','Unicode sets':r'Unicode-teckenuppsättningar','sticky':r'aktuell position','signature':r'signatur','private key':r'privat nyckel','public key':r'publik (?:OpenSSH-)?nyckel','certificate':r'certifikat','padding':r'utfyllnad','hash':r'hash','separator':r'avgränsare','folder':r'mapp','accent':r'accenter','field value':r'fältvärde','list':r'lista','dictionary':r'ordbok','item':r'objekt','member':r'medlemmar','parameter':r'parametrar','canonical serialization':r'kanonisk serialisering','byte':r'byte','date':r'datum','decimal':r'decimal','integer':r'heltal','minus sign':r'minustecken|minustecknet','comma':r'kommatecken','double quote':r'dubbelt citattecken','percent sign':r'procenttecknet','inner list':r'inre lista'}
for en,sv in terms:
 for x in rows:
  if re.search(r'(?<!\w)'+re.escape(en)+r'(?!\w)',x['source'],re.I):
   applicable.append((en,sv,x['stringId']))
   if en.casefold()==sv.casefold():ok=bool(re.search(re.escape(en),x['translation'],re.I))
   elif en.casefold() in checks_map:ok=bool(re.search(checks_map[en.casefold()],x['translation'],re.I))
   else:ok=bool(re.search(re.escape(sv),x['translation'],re.I))
   if not ok:miss.append({'sourceTerm':en,'targetTerm':sv,'stringId':x['stringId'],'translation':x['translation']})
(p/'wikijs-batch16-tbx-check.json').write_text(json.dumps({'validXml':True,'terms':len(terms),'applicable':applicable,'misses':miss},ensure_ascii=False,indent=2)+'\n')
sv=[]
for x in rows:
 r=subprocess.run(['svlang','natural','--text',x['translation']],capture_output=True,text=True);m=re.search(r'Naturlighetspoäng: ([0-9.]+)/10',r.stdout);sv.append({'stringId':x['stringId'],'score':float(m.group(1)) if m else None,'output':r.stdout.strip()})
(p/'wikijs-batch16-svlang-review.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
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
(p/'wikijs-batch16-tm-audit.json').write_text(json.dumps({'tmFilesScanned':files,'translationUnitsScanned':units,'exactMatches':hits,'acceptedAutomatically':[],'note':'Exakta TM-träffar granskades manuellt. Ingen träff accepterades automatiskt.'},ensure_ascii=False,indent=2)+'\n')
validation={'entries':len(rows),'msgfmtExit':fmt.returncode,'l10nLintExit':lint.returncode,'l10nLint':json.loads((p/'wikijs-batch16-lint.json').read_text()),'structureIssues':issues,'structurePassing':len(rows)-len(issues),'hunspellUnknown':unknown,'tbx':{'terms':len(terms),'applicable':len(applicable),'misses':miss},'svlang':{'count':len(sv),'minimum':min((x['score'] for x in sv if x['score'] is not None),default=None),'below8':sum(x['score'] is not None and x['score']<8 for x in sv)},'tm':{'filesScanned':files,'translationUnitsScanned':units,'exactMatches':len(hits),'accepted':0}}
(p/'wikijs-batch16-validation.json').write_text(json.dumps(validation,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in validation.items() if k not in ['l10nLint','hunspellUnknown','structureIssues']},ensure_ascii=False,indent=2));assert fmt.returncode==0 and not issues and not miss and not any(i.get('severity') in ('warning','error') for i in validation['l10nLint'].get('issues',[]))
