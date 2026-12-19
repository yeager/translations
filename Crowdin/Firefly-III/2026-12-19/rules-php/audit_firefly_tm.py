import json,pathlib,xml.etree.ElementTree as ET,re
D=pathlib.Path(__file__).parent
sources=json.loads((D/'rules-php-source-catalog.json').read_text())
source_map={s['text']:s['id'] for s in sources}
base=pathlib.Path('work-gnome-20261202/swedish-tm-main')
exact=[]; scanned=[]
for f in sorted(base.glob('*.tmx')):
 try:root=ET.parse(f).getroot()
 except Exception as e:scanned.append({'file':f.name,'parseError':str(e)});continue
 n=0
 for tu in root.findall('.//tu'):
  vals=[]
  for tuv in tu.findall('tuv'):
   lang=tuv.attrib.get('{http://www.w3.org/XML/1998/namespace}lang','').lower()
   seg=tuv.find('seg');text=''.join(seg.itertext()) if seg is not None else ''
   vals.append((lang,text))
  en=next((v for l,v in vals if l.startswith('en')),None);sv=next((v for l,v in vals if l.startswith('sv')),None)
  if en in source_map and sv:
   exact.append({'tmx':f.name,'stringId':source_map[en],'source':en,'candidate':sv});n+=1
 scanned.append({'file':f.name,'exactMatches':n})
# Same-project previous Crowdin records are corroborating context, not auto-accepted TM.
prev=pathlib.Path('translations-backup/Crowdin/20261216/data/143875');refs=[]
for f in sorted(prev.glob('*-source.json')):
 tfile=prev/(f.name.replace('-source.json','')+'-translations.json')
 if not tfile.exists():continue
 ss=json.loads(f.read_text());tt={str(x['stringId']):x['text'] for x in json.loads(tfile.read_text())}
 for x in ss:
  if str(x['id']) not in tt:continue
  en=x['text'];sv=tt[str(x['id'])]
  if en.strip().lower() in {'tag','tags','source account','destination account','asset account','piggy bank','opposing account','transaction is reconciled','is reconciled','remove split','this field is disabled. you can only change the source account from the first split,  and it will be applied to all splits.'}:
   refs.append({'source':en,'translation':sv,'fileId':x.get('fileId'),'stringId':x['id'],'context':x.get('context')})
out={'checkedTMX':[x['file'] for x in scanned if 'parseError' not in x],'tmxFileCount':sum('parseError' not in x for x in scanned),'exactMatches':exact,'sameProjectReferences':refs,'autoAccepted':False,'decisions':{'tag':'Use etikett, supported by same-project Tag→Etikett and Tags→Etiketter references; retained the program variable :tag.','split':'Use deltransaktion for split parts, supported by same-project UI phrase containing första deltransaktionen.','assetAccount':'Use tillgångskonto, supported by same-project UI references.','reconciled':'Use avstämd, supported by same-project transaction references.','opposingAccount':'Use motsatt konto as the project has the exact term Opposing account→Motsatt konto; the key no_valid_opposing makes this context relevant.'}}
(D/'rules-php-tm-audit.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'tmxFiles':out['tmxFileCount'],'exactMatches':len(exact),'sameProjectReferences':len(refs),'references':refs[:20]},ensure_ascii=False))
