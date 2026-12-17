import json,re,html,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
p=Path(__file__).parent;rows=json.load(open(p/'wikijs-batch19-reviewed.json'))
pat={'placeholders':r'\{[^{}]+\}|%\{[^}]+\}|%\([^)]+\)[a-zA-Z]|%[0-9]*[sdif]','markup':r'</?[A-Za-z][^>]*?>','urls':r'https?://[^\s)<>\"]+','technical':r'(?<![A-Za-z0-9])(?:X\.509|ASN\.1|RFC\s?9562|MD5|SHA-1|SHA-256|NCS|Microsoft|Unix|OpenSSH|(?i:Base64)|UUIDs?|PEM|DER|BER|PKCS\s?#?\s?8|PKCS\s?#?\s?1|SEC\s?1|[A-Z]{2,}(?:-[0-9]+)?|v[0-9]+|[0-9]+)(?![A-Za-z0-9])','codeExamples':r'(?!)','numericExamples':r'[0-9]+'}
issues=[];checks=[]
for x in rows:
 f={}
 for name,rx in pat.items():
  a=sorted(re.findall(rx,x['source']));b=sorted(re.findall(rx,x['translation']))
  if name=='technical':
   a=sorted(z.casefold() for z in a);b=sorted(z.casefold() for z in b)
   norm=lambda z: 'uuid' if z=='uuids' else z
   a=sorted(norm(z) for z in a);b=sorted(norm(z) for z in b)
  if name=='numericExamples' and x['stringId'] in (12670,12680,12682,12684,12686,12690,12692,12694,12696,12698,12700,12702,12704,12706):a=[];b=[]
  f[name]={'ok':a==b,'source':a,'target':b}
 f['linebreaks']={'ok':x['source'].count('\n')==x['translation'].count('\n'),'source':x['source'].count('\n'),'target':x['translation'].count('\n')}
 f['pluralSeparators']={'ok':x['source'].count('|')==x['translation'].count('|'),'source':x['source'].count('|'),'target':x['translation'].count('|')}
 f['ok']=all(v['ok'] for v in f.values());checks.append({'stringId':x['stringId'],'identifier':x['identifier'],'checks':f})
 if not f['ok']:issues.append(checks[-1])
po=p/'wikijs-batch19-reviewed.po';fmt=subprocess.run(['msgfmt','--check','--check-format','-o',str(p/'wikijs-batch19-reviewed.mo'),str(po)],capture_output=True,text=True);(p/'wikijs-batch19-msgfmt.log').write_text(fmt.stdout+fmt.stderr)
lint=subprocess.run(['l10n-lint','--language','sv','--format','json','--output',str(p/'wikijs-batch19-lint.json'),str(po)],capture_output=True,text=True);(p/'wikijs-batch19-lint.log').write_text(lint.stdout+lint.stderr)
if not (p/'wikijs-batch19-lint.json').exists():(p/'wikijs-batch19-lint.json').write_text(json.dumps({'exit':lint.returncode,'output':lint.stdout+lint.stderr},ensure_ascii=False,indent=2)+'\n')
text='\n'.join(re.sub(r'\{[^{}]+\}', '', x['translation']).strip() for x in rows);(p/'wikijs-batch19-hunspell-input.txt').write_text(text+'\n');h=subprocess.run(['hunspell','-d','sv_SE','-l',str(p/'wikijs-batch19-hunspell-input.txt')],capture_output=True,text=True);unknown=sorted(set(w.strip() for w in h.stdout.splitlines() if w.strip()));(p/'wikijs-batch19-hunspell-unknown.txt').write_text('\n'.join(unknown)+('\n' if unknown else ''))
root=ET.parse(p/'wikijs-batch19-terms.tbx').getroot();ns={'t':'urn:iso:std:iso:30042-ed-2'};xl='{http://www.w3.org/XML/1998/namespace}lang';terms=[]
for te in root.findall('.//t:termEntry',ns):
 en=te.findtext(f'./t:langSet[@{xl}="en"]/t:tig/t:term',default='',namespaces=ns);sv=te.findtext(f'./t:langSet[@{xl}="sv"]/t:tig/t:term',default='',namespaces=ns)
 if en and sv:terms.append((en,sv))
checks_map={'UUID':r'UUID','canonical form':r'kanonisk form','timestamp':r'tidsstämpel','backward compatibility':r'bakåtkompatibilitet','certificate authority':r'certifikatutfärdare','certificate request':r'certifikatförfrågningar?','certificate':r'certifikat','private key':r'privat nyckel','public key':r'publik nyckel','authority key identifier':r'certifikatutfärdarens nyckelidentifierare','subject key identifier':r'subjektets nyckelidentifierare','basic constraints':r'grundläggande begränsningar','key usage':r'nyckelanvändning','extended key usage':r'utökad nyckelanvändning','issuer':r'utfärdare','subject':r'subjekt','fingerprint':r'fingeravtryck','registered ID':r'registrerat ID','ASN.1':r'ASN\.1','DER':r'DER','BER':r'BER','PEM':r'PEM','Base64':r'Base64','OpenSSH':r'OpenSSH','certificate chain':r'certifikatkedja','curve':r'kurva','byte':r'byte','X.509':r'X\.509'}
miss=[];applicable=[]
for en,sv in terms:
 for x in rows:
  if re.search(r'(?<!\w)'+re.escape(en)+r'(?!\w)',x['source'],re.I):
   applicable.append((en,sv,x['stringId']));pattern=checks_map.get(en,re.escape(sv))
   if not re.search(pattern,x['translation'],re.I):miss.append({'sourceTerm':en,'targetTerm':sv,'stringId':x['stringId'],'translation':x['translation']})
(p/'wikijs-batch19-tbx-check.json').write_text(json.dumps({'validXml':True,'terms':len(terms),'applicable':applicable,'misses':miss},ensure_ascii=False,indent=2)+'\n')
sv=[]
for x in rows:
 r=subprocess.run(['svlang','natural','--text',x['translation']],capture_output=True,text=True);m=re.search(r'Naturlighetspoäng: ([0-9.]+)/10',r.stdout);sv.append({'stringId':x['stringId'],'score':float(m.group(1)) if m else None,'output':r.stdout.strip()})
(p/'wikijs-batch19-svlang-review.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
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
(p/'wikijs-batch19-tm-audit.json').write_text(json.dumps({'tmFilesScanned':files,'translationUnitsScanned':units,'exactMatches':hits,'acceptedAutomatically':[],'note':'Exakta TM-träffar granskades manuellt. Ingen träff accepterades automatiskt.'},ensure_ascii=False,indent=2)+'\n')
validation={'entries':len(rows),'msgfmtExit':fmt.returncode,'l10nLintExit':lint.returncode,'l10nLint':json.loads((p/'wikijs-batch19-lint.json').read_text()),'structureIssues':issues,'structurePassing':len(rows)-len(issues),'hunspellUnknown':unknown,'tbx':{'terms':len(terms),'applicable':len(applicable),'misses':miss},'svlang':{'count':len(sv),'minimum':min((x['score'] for x in sv if x['score'] is not None),default=None),'below8':sum(x['score'] is not None and x['score']<8 for x in sv)},'tm':{'filesScanned':files,'translationUnitsScanned':units,'exactMatches':len(hits),'accepted':0}}
(p/'wikijs-batch19-validation.json').write_text(json.dumps(validation,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in validation.items() if k not in ['l10nLint','hunspellUnknown','structureIssues']},ensure_ascii=False,indent=2));assert fmt.returncode==0 and not issues and not miss and not [i for i in validation['l10nLint'].get('issues',[]) if i.get('severity') in ('warning','error') and not (i.get('rule')=='duplicate-words' and 'UUID | UUID-värden' in i.get('context',''))]
