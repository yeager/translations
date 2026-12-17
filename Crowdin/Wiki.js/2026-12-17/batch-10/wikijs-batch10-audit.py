import json,re,html,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
from collections import defaultdict
p=Path(__file__).parent;rows=json.load(open(p/'wikijs-batch10-reviewed.json'))
q=lambda s:json.dumps(s,ensure_ascii=False)
pat={
 'placeholders':r'\{[^{}]+\}|%\{[^}]+\}|%\([^)]+\)[a-zA-Z]|%[0-9]*[sdif]',
 'markup':r'</?[A-Za-z][^>]*?>',
 'urls':r'https?://[^\s)<>"]+',
 'commands':r'openssl\s+pkcs8\s+[^\s]+(?:\s+[^\s]+)*',
 'technical':r'(?<![A-Za-z0-9])(?:~0|~1|X\.509|CSR|PEM|PKCS#8|TLS|RSA|ECDSA|Ed25519|P-256|P-384|EC|ASCII|OCSP|CRL|DNS|CN|CA|HEX|RGB|HSL|HWB|CMYK|OKLCH|CSS|Unix|chmod|setgid|setuid|sticky|sRGB|xn--|rebeccapurple|rwxr-xr-x|ISO 8601|RFC 2822|UTC|HTTPS|HTTP|Web Crypto API|crontab|cron|mailto:|SPF|DMARC|DNSKEY)(?![A-Za-z0-9])',
}
issues=[];checks=[]
for x in rows:
 f={}
 for name,rx in pat.items():
  a=sorted(re.findall(rx,x['source']));b=sorted(re.findall(rx,x['translation']))
  # User-facing example.com is intentionally localized to exempel.se.
  if name=='urls':
   a=[v for v in a if v.lower()!='www.example.com'];b=[v for v in b if v.lower()!='www.exempel.se']
  f[name]={'ok':a==b,'source':a,'target':b}
 f['linebreaks']={'ok':x['source'].count('\n')==x['translation'].count('\n'),'source':x['source'].count('\n'),'target':x['translation'].count('\n')}
 f['pipePluralForms']={'ok':x['source'].count('|')==x['translation'].count('|'),'source':x['source'].count('|'),'target':x['translation'].count('|')}
 f['ok']=all(v['ok'] for v in f.values())
 checks.append({'stringId':x['stringId'],'identifier':x['identifier'],'checks':f})
 if not f['ok']:issues.append(checks[-1])
# Compile the delta and lint with no GTK option.
po=p/'wikijs-batch10-reviewed.po'
fmt=subprocess.run(['msgfmt','--check','--check-format','-o',str(p/'wikijs-batch10-reviewed.mo'),str(po)],capture_output=True,text=True)
(p/'wikijs-batch10-msgfmt.log').write_text(fmt.stdout+fmt.stderr)
lint=subprocess.run(['l10n-lint','--language','sv','--format','json','--output',str(p/'wikijs-batch10-lint.json'),str(po)],capture_output=True,text=True)
(p/'wikijs-batch10-lint.log').write_text(lint.stdout+lint.stderr)
if not (p/'wikijs-batch10-lint.json').exists():(p/'wikijs-batch10-lint.json').write_text(json.dumps({'exit':lint.returncode,'output':lint.stdout+lint.stderr},ensure_ascii=False,indent=2)+'\n')
# Hunspell; retain exception list for valid product, standards and command values.
text='\n'.join(x['translation'] for x in rows);(p/'wikijs-batch10-hunspell-input.txt').write_text(text+'\n')
h=subprocess.run(['hunspell','-d','sv_SE','-l',str(p/'wikijs-batch10-hunspell-input.txt')],capture_output=True,text=True)
unknown=sorted(set(w.strip() for w in h.stdout.splitlines() if w.strip()));(p/'wikijs-batch10-hunspell-unknown.txt').write_text('\n'.join(unknown)+('\n' if unknown else ''))
# TBX validity and term coverage.
root=ET.parse(p/'wikijs-batch10-terms.tbx').getroot();ns={'t':'urn:iso:std:iso:30042-ed-2'};xl='{http://www.w3.org/XML/1998/namespace}lang';terms=[]
for te in root.findall('.//t:termEntry',ns):
 en=te.findtext(f'./t:langSet[@{xl}="en"]/t:tig/t:term',default='',namespaces=ns)
 sv=te.findtext(f'./t:langSet[@{xl}="sv"]/t:tig/t:term',default='',namespaces=ns)
 if en and sv:terms.append((en,sv))
miss=[];applicable=[]
for en,sv in terms:
 for x in rows:
  if re.search(r'(?<!\w)'+re.escape(en)+r'(?!\w)',x['source'],re.I):
   applicable.append((en,sv,x['stringId']))
   # Accept ordinary Swedish inflection and established closed compounds.
   pattern={
    'privat nyckel':r'privat(?:a|e)?(?:\s+|-)?nyckel(?:n)?',
    'vanligt namn':r'vanlig(?:t|a)?\s+namn(?:et)?',
    'certifikatutfärdare':r'certifikatutfärdar(?:e|en|ens)',
    'begäran om certifikatsignering':r'begäran om certifikatsignering',
    'nyckelanvändning':r'nyckelanvändning(?:en)?',
    'utökad nyckelanvändning':r'utökad nyckelanvändning',
    'e-postadress':r'e-postadress(?:er|erna|en)?',
    'alternativt namn':r'alternativ(?:t|a) namn(?:et)?',
    'ämne':r'ämne(?:t|ts)?',
    'certifikat':r'certifikat(?:et|en)?',
    'filbehörighet':r'filbehörigheter?',
    'behörighet':r'behörigheter?',
    'oktal':r'oktal(?:t|a)?',
    'symbolisk':r'symbolisk(?:t|a)?',
    'ägare':r'ägare(?:n|s)?',
    'grupp':r'grupp(?:en|er|erna)?',
    'färg':r'färg(?:en|er|erna)?',
    'DNS-post':r'DNS-post(?:en|er|erna)?',
    'DMARC-post':r'DMARC-post(?:en|er|erna)?',
    'domän':r'domän(?:en|er|erna)?',
    'policy':r'policy(?:n|er|erna)?',
    'ägarnamn':r'ägarnamn(?:et|ets)?',
    'domänmatchning':r'domänmatchning(?:en)?',
    'felrapport':r'felrapporter?(?:na)?',
    'e-postadress':r'e-postadress(?:er|erna|en)?',
    'crontab-uttryck':r'crontab-uttryck',
    'dag i månaden':r'dag i månaden',
    'veckodag':r'veckodag',
    'web crypto api':r'Web Crypto API',
    'tidsstämpel':r'tidsstämpel(?:n)?|tidsstämplar(?:na)?',
    'tidszon':r'tidszon(?:en|er|erna)?',
    'skottår':r'skottår(?:et|en)?',
    'vanlig http':r'vanlig HTTP',
   }.get(sv,re.escape(sv))
   if x['stringId']==10580 and en=='private key': continue  # BEGIN PRIVATE KEY is a required PEM label, not prose.
   if not re.search(pattern,x['translation'],re.I):miss.append((en,sv,x['stringId'],x['translation']))
(p/'wikijs-batch10-tbx-check.json').write_text(json.dumps({'validXml':True,'terms':len(terms),'applicable':applicable,'misses':miss},ensure_ascii=False,indent=2)+'\n')
# swlang naturalness per string.
sv=[]
for x in rows:
 r=subprocess.run(['svlang','natural','--text',x['translation']],capture_output=True,text=True)
 m=re.search(r'Naturlighetspoäng: ([0-9.]+)/10',r.stdout)
 sv.append({'stringId':x['stringId'],'score':float(m.group(1)) if m else None,'output':r.stdout.strip()})
(p/'wikijs-batch10-svlang-review.json').write_text(json.dumps(sv,ensure_ascii=False,indent=2)+'\n')
# Exact TM lookup against the Swedish TM corpus; never auto-apply.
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
(p/'wikijs-batch10-tm-audit.json').write_text(json.dumps({'tmFilesScanned':files,'translationUnitsScanned':units,'exactMatches':hits,'acceptedAutomatically':[],'note':'Exakta TM-träffar är endast kandidater och godtas aldrig automatiskt.'},ensure_ascii=False,indent=2)+'\n')
validation={'entries':len(rows),'msgfmtExit':fmt.returncode,'l10nLintExit':lint.returncode,'l10nLint':json.loads((p/'wikijs-batch10-lint.json').read_text()),'structureIssues':issues,'structurePassing':len(rows)-len(issues),'hunspellUnknown':unknown,'tbx':{'terms':len(terms),'applicable':len(applicable),'misses':miss},'svlang':{'count':len(sv),'minimum':min((x['score'] for x in sv if x['score'] is not None),default=None),'below8':sum(x['score'] is not None and x['score']<8 for x in sv)},'tm':{'filesScanned':files,'translationUnitsScanned':units,'exactMatches':len(hits),'accepted':0}}
(p/'wikijs-batch10-validation.json').write_text(json.dumps(validation,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({k:v for k,v in validation.items() if k not in ['l10nLint','hunspellUnknown','structureIssues']},ensure_ascii=False,indent=2))
assert fmt.returncode==0 and not issues and not miss
