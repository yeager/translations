import json,re,html,csv,subprocess,xml.etree.ElementTree as ET
from pathlib import Path
p=Path(__file__).parent
new=json.loads((p/'batch-32209-reviewed.json').read_text());source=json.loads((p/'source-strings-32209-20261217.json').read_text())['strings'];target=json.loads((p/'translations-32209-sv-SE-20261217.json').read_text())['translations']
# Most recent Swedish proposal per source string, then overlay the reviewed new entries.
by={}
for t in target:
 old=by.get(t['stringId'])
 if old is None or t.get('createdAt','')>old.get('createdAt',''):by[t['stringId']]=t
for x in new:by[x['stringId']]={'stringId':x['stringId'],'text':x['translation'],'createdAt':'2026-12-17','source':'reviewed-delta'}
entries=[{'id':s['id'],'identifier':s['identifier'],'source':s['text'],'translation':by[s['id']]['text']} for s in source if s['id'] in by]
def q(s):return json.dumps(s,ensure_ascii=False)
po='msgid ""\nmsgstr ""\n"Project-Id-Version: Crowdin Auth scopes 2026-12-17\\n"\n"Language: sv_SE\\n"\n"PO-Revision-Date: 2026-12-17 14:30+0100\\n"\n"Last-Translator: Swedish localization contributors\\n"\n"Language-Team: Swedish\\n"\n"MIME-Version: 1.0\\n"\n"Content-Type: text/plain; charset=UTF-8\\n"\n"Content-Transfer-Encoding: 8bit\\n"\n"Plural-Forms: nplurals=2; plural=(n != 1);\\n"\n\n'
for x in entries:po+=f'msgctxt {q(x["identifier"]+" ["+str(x["id"])+"]")}\nmsgid {q(x["source"])}\nmsgstr {q(x["translation"])}\n\n'
full=p/'full-reviewed-32209.po';full.write_text(po.rstrip()+'\n')
checks=[];issues=[]
for x in entries:
 a,b=x['source'],x['translation'];item={'id':x['id']}
 for k,rx in {'placeholders':r'\{[^{}]+\}|%\{[^}]+\}|%\([^)]+\)[a-zA-Z]|%[0-9]*[sdif]','markup':r'</?[A-Za-z][^>]*?>','urls':r'https?://[^\s)<>\"]+'}.items():item[k]=sorted(re.findall(rx,a))==sorted(re.findall(rx,b))
 item['newlines']=a.count('\n')==b.count('\n');item['accelerators']=a.count('&')==b.count('&');item['colonSpace']=not any(c==':' and i+1<len(b) and not b[i+1].isspace() and not re.search(r'(?:API):(?:t|et|er|n|en|s)$', b[max(0,i-5):i+3], re.I) for i,c in enumerate(b));item['ok']=all(item.values()) if False else all(v for k,v in item.items() if k!='id');checks.append(item)
 if not item['ok']:issues.append(item)
fmt=subprocess.run(['msgfmt','--check','--check-format','-o',str(p/'full-reviewed-32209.mo'),str(full)],capture_output=True,text=True);(p/'full-msgfmt-32209.log').write_text(fmt.stdout+fmt.stderr)
lint=subprocess.run(['l10n-lint','--language','sv','--format','json','--output',str(p/'full-lint-32209.json'),str(full)],capture_output=True,text=True);(p/'full-lint-32209.log').write_text(lint.stdout+lint.stderr)
if not (p/'full-lint-32209.json').exists():(p/'full-lint-32209.json').write_text(json.dumps({'exit':lint.returncode,'output':lint.stdout+lint.stderr},ensure_ascii=False,indent=2)+'\n')
texts='\n'.join(re.sub(r'\{[^{}]+\}','',x['translation']) for x in entries);(p/'full-hunspell-input-32209.txt').write_text(texts+'\n');h=subprocess.run(['hunspell','-d','sv_SE','-l',str(p/'full-hunspell-input-32209.txt')],capture_output=True,text=True);unknown=sorted(set(w for w in h.stdout.splitlines() if w));(p/'full-hunspell-unknown-32209.txt').write_text('\n'.join(unknown)+('\n' if unknown else ''))
ns={'t':'urn:iso:std:iso:30042:ed-2'};root=ET.parse(p/'batch-32209-terms.tbx').getroot();xl='{http://www.w3.org/XML/1998/namespace}lang';terms=[]
for te in root.findall('.//t:termEntry',ns):
 en=te.findtext(f'./t:langSet[@{xl}="en"]/t:tig/t:term',default='',namespaces=ns);sv=te.findtext(f'./t:langSet[@{xl}="sv"]/t:tig/t:term',default='',namespaces=ns)
 if en and sv:terms.append((en,sv))
miss=[];app=[]
for en,sv in terms:
 for x in entries:
  if re.search(r'(?<!\w)'+re.escape(en)+r'(?:s)?(?!\w)',x['source'],re.I):
   app.append({'en':en,'sv':sv,'id':x['id']})
   if not re.search(re.escape(sv.rstrip('e'))+r'\w*',x['translation'],re.I):miss.append({'en':en,'sv':sv,'id':x['id'],'translation':x['translation']})
# svlang check on all strings
svlang=[]
for x in entries:
 r=subprocess.run(['svlang','natural','--text',x['translation']],capture_output=True,text=True);m=re.search(r'Naturlighetspoäng: ([0-9.]+)/10',r.stdout);svlang.append({'id':x['id'],'score':float(m.group(1)) if m else None,'output':r.stdout.strip()})
# TM exact scan across current Swedish TM.
tmp=Path('/home/yeager/Dokument/ChatGPT/l10n/granskning-1216/kvalitet');lookup={re.sub(r'\s+',' ',html.unescape(x['source'] or '')).strip().casefold():x for x in entries};hits=[];tf=tu=0
for fp in tmp.glob('swedish-tm*.tmx.jsonl'):
 tf+=1
 with fp.open(encoding='utf-8') as f:
  for line in f:
   try:z=json.loads(line)
   except:continue
   if len(z)>2:
    tu+=1;k=re.sub(r'\s+',' ',html.unescape(z[1] or '')).strip().casefold()
    if k in lookup:hits.append({'id':lookup[k]['id'],'source':z[1],'target':z[2],'file':fp.name})
report={'translatedRowsReviewed':len(entries),'sourceRows':len(source),'remainingUntranslated':len(source)-len(entries),'msgfmtExit':fmt.returncode,'l10nLintExit':lint.returncode,'l10nLint':json.loads((p/'full-lint-32209.json').read_text()),'customStructurePassing':len(checks)-len(issues),'customStructureTotal':len(checks),'customStructureIssues':issues,'hunspellUnknown':unknown,'tbx':{'terms':len(terms),'applicable':app,'misses':miss},'svlang':{'count':len(svlang),'minimum':min((x['score'] for x in svlang if x['score'] is not None),default=None),'scores':svlang},'tm':{'files':tf,'units':tu,'exactMatches':hits,'accepted':0}}
(p/'full-validation-32209.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n');print(json.dumps({k:v for k,v in report.items() if k not in ('l10nLint','svlang')},ensure_ascii=False,indent=2));assert fmt.returncode==0 and lint.returncode==0 and report['l10nLint'].get('errors',0)==0 and not issues and not miss
