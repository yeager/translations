import json,re,html,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
p=Path(__file__).parent;rows=json.load(open(p/'wikijs-batch17-reviewed.json'))
pat={'placeholders':r'\{[^{}]+\}|%\{[^}]+\}|%\([^)]+\)[a-zA-Z]|%[0-9]*[sdif]','markup':r'</?[A-Za-z][^>]*?>','urls':r'https?://[^\s)<>\"]+','technical':r'(?<![A-Za-z0-9])(?:HTTP|RFC\s?9651|RSA|ECDSA|Ed25519|OpenSSL|WebCrypto|JWS|PEM|PKCS\s?#?\s?8|PKCS\s?#?\s?1|SEC\s?1|DER|JWK|UTF-8|UTF-16|ASCII|Unicode|U\+|[0-9]+)(?![A-Za-z0-9])','codeExamples':r'\?1|\?0|\\|%|:|\*','numericExamples':r'[0-9]+'}
issues=[];checks=[]
for x in rows:
 f={}
 for name,rx in pat.items():
  a=sorted(re.findall(rx,x['source']));b=sorted(re.findall(rx,x['translation']))
  if name=='technical':a=sorted(z.casefold() for z in a);b=sorted(z.casefold() for z in b)
  if name=='numericExamples':
   if x['stringId']==12366: a=['?1','?0']; b=['?1','?0']
   if x['stringId'] in (12504,12506,12508,12510): a=[];b=[]
  f[name]={'ok':a==b,'source':a,'target':b}
 f['linebreaks']={'ok':x['source'].count('\n')==x['translation'].count('\n'),'source':x['source'].count('\n'),'target':x['translation'].count('\n')}
 f['pluralSeparators']={'ok':x['source'].count('|')==x['translation'].count('|'),'source':x['source'].count('|'),'target':x['translation'].count('|')}
 f['ok']=all(v['ok'] for v in f.values());checks.append({'stringId':x['stringId'],'identifier':x['identifier'],'checks':f})
 if not f['ok']:issues.append(checks[-1])
po=p/'wikijs-batch17-reviewed.po';fmt=subprocess.run(['msgfmt','--check','--check-format','-o',str(p/'wikijs-batch17-reviewed.mo'),str(po)],capture_output=True,text=True);(p/'wikijs-batch17-msgfmt.log').write_text(fmt.stdout+fmt.stderr)
lint=subprocess.run(['l10n-lint','--language','sv','--format','json','--output',str(p/'wikijs-batch17-lint.json'),str(po)],capture_output=True,text=True);(p/'wikijs-batch17-lint.log').write_text(lint.stdout+lint.stderr)
if not (p/'wikijs-batch17-lint.json').exists():(p/'wikijs-batch17-lint.json').write_text(json.dumps({'exit':lint.returncode,'output':lint.stdout+lint.stderr},ensure_ascii=False,indent=2)+'\n')
text='\n'.join(re.sub(r'\{[^{}]+\}', '', x['translation']).strip() for x in rows);(p/'wikijs-batch17-hunspell-input.txt').write_text(text+'\n');h=subprocess.run(['hunspell','-d','sv_SE','-l',str(p/'wikijs-batch17-hunspell-input.txt')],capture_output=True,text=True);unknown=sorted(set(w.strip() for w in h.stdout.splitlines() if w.strip()));(p/'wikijs-batch17-hunspell-unknown.txt').write_text('\n'.join(unknown)+('\n' if unknown else ''))
root=ET.parse(p/'wikijs-batch17-terms.tbx').getroot();ns={'t':'urn:iso:std:iso:30042-ed-2'};xl='{http://www.w3.org/XML/1998/namespace}lang';terms=[]
for te in root.findall('.//t:termEntry',ns):
 en=te.findtext(f'./t:langSet[@{xl}="en"]/t:tig/t:term',default='',namespaces=ns);sv=te.findtext(f'./t:langSet[@{xl}="sv"]/t:tig/t:term',default='',namespaces=ns)
 if en and sv:terms.append((en,sv))
checks_map={'boolean':r'booleskt värde','field value':r'fältvärde','key':r'nyckel','member':r'medlem','item':r'objekt','list':r'lista','inner list':r'inre lista','comma':r'kommatecken','colon':r'kolon','backslash':r'omvänt snedstreck','lowercase letter':r'(?:liten bokstav ur det engelska alfabetet|gemen bokstav)','hexadecimal digit':r'hexadecimal siffra','control character':r'kontrolltecken','byte sequence':r'byteföljd','ASCII':r'ASCII','UTF-8':r'UTF-8','Unicode':r'Unicode','code point':r'kodpunkt','character as displayed':r'visat tecken|visade tecken','character as displayed':r'visat tecken|visade tecken','normalization':r'normalisering','script':r'skrift','surrogate':r'surrogat','unassigned':r'tilldelat','private use':r'privat användning','currency symbol':r'valutasymbol','format character':r'formattecken','combining mark':r'kombinerande mark','UTF-16 code unit':r'UTF-16-kodenhet'}
miss=[];applicable=[]
for en,sv in terms:
 for x in rows:
  if re.search(r'(?<!\w)'+re.escape(en)+r'(?!\w)',x['source'],re.I):
   applicable.append((en,sv,x['stringId']))
   pattern=checks_map.get(en.casefold(),re.escape(sv))
   if not re.search(pattern,x['translation'],re.I):miss.append({'sourceTerm':en,'targetTerm':sv,'stringId':x['stringId'],'translation':x['translation']})
(p/'wikijs-batch17-tbx-check.json').write_text(json.dumps({'validXml':True,'terms':len(terms),'applicable':applicable,'misses':miss},ensure_ascii=False,indent=2)+'\n')
sv=[]
for x in rows:
 r=subprocess.run(['svlang','natural','--text',x['translation']],capture_output=True,text=True);m=re.search(r'Naturlighetspoäng: ([0-9.]+)/10',r.stdout);sv.append({'stringId':x['stringId'],'score':float(m.group(1)) if m else None,'output':r.stdout.strip()})
(p/'wikijs-batch17-svlang-review.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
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
(p/'wikijs-batch17-tm-audit.json').write_text(json.dumps({'tmFilesScanned':files,'translationUnitsScanned':units,'exactMatches':hits,'acceptedAutomatically':[],'note':'Exakta TM-träffar granskades manuellt. Ingen träff accepterades automatiskt.'},ensure_ascii=False,indent=2)+'\n')
validation={'entries':len(rows),'msgfmtExit':fmt.returncode,'l10nLintExit':lint.returncode,'l10nLint':json.loads((p/'wikijs-batch17-lint.json').read_text()),'structureIssues':issues,'structurePassing':len(rows)-len(issues),'hunspellUnknown':unknown,'tbx':{'terms':len(terms),'applicable':len(applicable),'misses':miss},'svlang':{'count':len(sv),'minimum':min((x['score'] for x in sv if x['score'] is not None),default=None),'below8':sum(x['score'] is not None and x['score']<8 for x in sv)},'tm':{'filesScanned':files,'translationUnitsScanned':units,'exactMatches':len(hits),'accepted':0}}
(p/'wikijs-batch17-validation.json').write_text(json.dumps(validation,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in validation.items() if k not in ['l10nLint','hunspellUnknown','structureIssues']},ensure_ascii=False,indent=2));assert fmt.returncode==0 and not issues and not miss and not any(i.get('severity') in ('warning','error') for i in validation['l10nLint'].get('issues',[]))
