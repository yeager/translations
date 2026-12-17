import json,re,html,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
p=Path(__file__).parent;rows=json.load(open(p/'wikijs-batch12-reviewed.json'))
pat={'placeholders':r'\{[^{}]+\}|%\{[^}]+\}|%\([^)]+\)[a-zA-Z]|%[0-9]*[sdif]','markup':r'</?[A-Za-z][^>]*?>','urls':r'https?://[^\s)<>\"]+','commands':r'(?:openssl pkcs8 -topk8 -v2 aes-256-cbc|openssl pkcs8 -topk8 -in key\.pem -out key-pkcs8\.pem|ssh-keygen -p -m PKCS8 -f keyfile)','technical':r'(?<![A-Za-z0-9])(?:OpenSSL|OpenSSH|SSH2|SSH|WebCrypto|Web Crypto|SPKI|PKCS\s?#?\s?8|PKCS\s?#?\s?1|SEC\s+1|CSR|DER|Base64|JWK|PEM|RFC\s?\d+|RSA|ECDSA|Ed25519|X25519|PBKDF2|HMAC|SHA-256|AES-256-CBC|Argon2(?:id|i|d)?|scrypt|PHC|EC|kty|1\s?GiB|KiB|MiB|GiB|[0-9]+)(?![A-Za-z0-9])'}
issues=[];checks=[]
for x in rows:
 f={}
 for name,rx in pat.items():
  a=sorted(re.findall(rx,x['source']));b=sorted(re.findall(rx,x['translation']))
  f[name]={'ok':a==b,'source':a,'target':b}
 f['linebreaks']={'ok':x['source'].count('\n')==x['translation'].count('\n'),'source':x['source'].count('\n'),'target':x['translation'].count('\n')}
 f['pipePluralForms']={'ok':x['source'].count('|')==x['translation'].count('|'),'source':x['source'].count('|'),'target':x['translation'].count('|')}
 if 'alg is none' in x['source']:f['codeNone']={'ok':bool(re.search(r'alg.{0,30}none',x['translation'],re.I))}
 if 'b64 is false' in x['source']:f['codeB64False']={'ok':bool(re.search(r'b64.{0,20}false',x['translation'],re.I))}
 f['ok']=all(v['ok'] for v in f.values());checks.append({'stringId':x['stringId'],'identifier':x['identifier'],'checks':f})
 if not f['ok']:issues.append(checks[-1])
po=p/'wikijs-batch12-reviewed.po';fmt=subprocess.run(['msgfmt','--check','--check-format','-o',str(p/'wikijs-batch12-reviewed.mo'),str(po)],capture_output=True,text=True);(p/'wikijs-batch12-msgfmt.log').write_text(fmt.stdout+fmt.stderr)
lint=subprocess.run(['l10n-lint','--language','sv','--format','json','--output',str(p/'wikijs-batch12-lint.json'),str(po)],capture_output=True,text=True);(p/'wikijs-batch12-lint.log').write_text(lint.stdout+lint.stderr)
if not (p/'wikijs-batch12-lint.json').exists():(p/'wikijs-batch12-lint.json').write_text(json.dumps({'exit':lint.returncode,'output':lint.stdout+lint.stderr},ensure_ascii=False,indent=2)+'\n')
text='\n'.join(x['translation'] for x in rows);(p/'wikijs-batch12-hunspell-input.txt').write_text(text+'\n');h=subprocess.run(['hunspell','-d','sv_SE','-l',str(p/'wikijs-batch12-hunspell-input.txt')],capture_output=True,text=True);unknown=sorted(set(w.strip() for w in h.stdout.splitlines() if w.strip()));(p/'wikijs-batch12-hunspell-unknown.txt').write_text('\n'.join(unknown)+('\n' if unknown else ''))
# Read the batch-specific TBX and check whether each applicable concept is represented in the Swedish.
root=ET.parse(p/'wikijs-batch12-terms.tbx').getroot();ns={'t':'urn:iso:std:iso:30042-ed-2'};xl='{http://www.w3.org/XML/1998/namespace}lang';terms=[]
for te in root.findall('.//t:termEntry',ns):
 en=te.findtext(f'./t:langSet[@{xl}="en"]/t:tig/t:term',default='',namespaces=ns);sv=te.findtext(f'./t:langSet[@{xl}="sv"]/t:tig/t:term',default='',namespaces=ns)
 if en and sv:terms.append((en,sv))
miss=[];applicable=[]
for en,sv in terms:
 for x in rows:
  if re.search(r'(?<!\w)'+re.escape(en)+r'(?!\w)',x['source'],re.I):
   applicable.append((en,sv,x['stringId']))
   pats={'registered claim':r'registrerat(?:e)? anspråk(?:et|en)?','compact serialization':r'kompakt serialisering','signature':r'signatur(?:en|er|erna)?','password hash':r'lösenordshash(?:ar|en|ar)?','password hashing':r'lösenordshashning','key material':r'nyckelmaterial','pseudorandom key':r'pseudoslumpmässig nyckel','parallelism':r'parallellism','lane':r'bana(?:n|or|orna)?','memory':r'minne(?:t)?','output length':r'utdatalängd(?:en)?','iteration':r'iteration(?:er|erna)?','encrypted token':r'krypterad token','algorithm':r'algoritm(?:en|er|erna)?','claim':r'anspråk(?:et|en)?','payload':r'innehåll(?:et)?','certificate':r'certifikat(?:et|en)?','salt':r'salt(?:et)?','thumbprint':r'fingeravtryck(?:et)?','byte':r'byte','hash':r'hash(?:en|ar|arna)?'}.get(en,re.escape(sv))
   if (en in {'memory','parallelism'} and '{'+en+'}' in x['source']) or (en=='curve' and '{curve}' in x['source']):continue
   if en in {'public key','private key'}:term_ok=bool(re.search(r'publik',x['translation'],re.I) if en=='public key' else re.search(r'privat',x['translation'],re.I)) and bool(re.search(r'nyckel',x['translation'],re.I))
   elif en=='key type':term_ok=bool(re.search(r'nyckeltyp|typ av nyckel',x['translation'],re.I))
   else:term_ok=bool(re.search(pats,x['translation'],re.I))
   if not term_ok:miss.append({'sourceTerm':en,'targetTerm':sv,'stringId':x['stringId'],'translation':x['translation']})
(p/'wikijs-batch12-tbx-check.json').write_text(json.dumps({'validXml':True,'terms':len(terms),'applicable':applicable,'misses':miss},ensure_ascii=False,indent=2)+'\n')
sv=[]
for x in rows:
 r=subprocess.run(['svlang','natural','--text',x['translation']],capture_output=True,text=True);m=re.search(r'Naturlighetspoäng: ([0-9.]+)/10',r.stdout);sv.append({'stringId':x['stringId'],'score':float(m.group(1)) if m else None,'output':r.stdout.strip()})
(p/'wikijs-batch12-svlang-review.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
# Exact TM lookup only produces review candidates; nothing is accepted automatically.
root=Path('/home/yeager/Dokument/ChatGPT/l10n/granskning-1216/kvalitet');queries={re.sub(r'\s+',' ',html.unescape(x['source'] or '')).strip().casefold():x for x in rows};hits=[];files=0;units=0
for fp in root.glob('swedish-tm*.tmx.jsonl'):
 files+=1
 with fp.open(encoding='utf-8') as fh:
  for line in fh:
   try:r=json.loads(line)
   except:continue
   if len(r)>2:
    units+=1;k=re.sub(r'\s+',' ',html.unescape(r[1] or '')).strip().casefold()
    if k in queries:hits.append({'file':fp.name,'stringId':queries[k]['stringId'],'source':r[1],'target':r[2]})
(p/'wikijs-batch12-tm-audit.json').write_text(json.dumps({'tmFilesScanned':files,'translationUnitsScanned':units,'exactMatches':hits,'acceptedAutomatically':[],'note':'Exakta TM-träffar är endast kandidater och godtas aldrig automatiskt.'},ensure_ascii=False,indent=2)+'\n')
validation={'entries':len(rows),'msgfmtExit':fmt.returncode,'l10nLintExit':lint.returncode,'l10nLint':json.loads((p/'wikijs-batch12-lint.json').read_text()),'structureIssues':issues,'structurePassing':len(rows)-len(issues),'hunspellUnknown':unknown,'tbx':{'terms':len(terms),'applicable':len(applicable),'misses':miss},'svlang':{'count':len(sv),'minimum':min((x['score'] for x in sv if x['score'] is not None),default=None),'below8':sum(x['score'] is not None and x['score']<8 for x in sv)},'tm':{'filesScanned':files,'translationUnitsScanned':units,'exactMatches':len(hits),'accepted':0}}
(p/'wikijs-batch12-validation.json').write_text(json.dumps(validation,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in validation.items() if k not in ['l10nLint','hunspellUnknown','structureIssues']},ensure_ascii=False,indent=2));assert fmt.returncode==0 and not issues and not miss
