import json,re,time,urllib.request,urllib.error
from pathlib import Path
b=Path(__file__).parent
new={26:'Okänt fel vid transkribering av ljud',98:'Det går inte att generera bilder större än %1$dx%2$d',137:'Lösenordsbekräftelsen avbröts. Inget ändrades',147:'Anslut så många OpenAI-kompatibla tjänster du behöver. Välj vilka modeller du vill göra tillgängliga för varje innehållstyp: varje vald modell blir en leverantör som kan väljas i AI-inställningarna för administratörer.',214:'Storleken har ännu inte formatet {format} och sparas därför inte',302:'Skriv transkriptionen som du vill att assistenten ska läsa upp'}
def getrow(batch,pos):
 p=b/f'integration_openai-batch-{batch:04d}-reviewed.json';d=json.loads(p.read_text());r=next(x for x in d['rows'] if x['position']==pos);return p,d,r
updates=[]
for pos,val in new.items():
 batch=1 if pos<=110 else 2 if pos<=220 else 3
 p,d,r=getrow(batch,pos);r['target_after']['other']=val;r['decision']='change';r['reason']='Justerade skiljetecken och formulering efter slutlig QA.';p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');updates.append(r)
# Restore source Markdown linebreaks in the long app description and keep every link.
p,d,r=getrow(2,134);t=r['target_after']['other']
assert '<br>' in t
t=t.replace('<br>','\n')
repls=[
('appen eftersom de nu ingår i','appen\ne eftersom de nu ingår i'),
('ska vara tillgängliga. Varje vald modell','ska vara tillgängliga.\nVarje vald modell'),
('med modellens namn. Du kan därför','med modellens namn.\nDu kan därför'),
('omformulering, förbättring, emoji','omformulering,\n  förbättring, emoji'),
('och översättning (samt OCR, bildanalys och ljudchatt','och översättning (samt OCR, bildanalys och\n  ljudchatt'),
('med OpenAI. De kan fungera','med OpenAI.\nDe kan fungera'),
('instans, eller till en annan tjänst','instans\neller till en annan tjänst'),
('till exempel [IONOS AI Model Hub]','till exempel:\n[IONOS AI Model Hub]'),
('med OpenAI. Vi kan inte garantera','med OpenAI.\nVi kan inte garantera')]
for old,repl in repls:
 if old not in t:raise AssertionError(('not found',old))
 t=t.replace(old,repl,1)
needle='* Träningsdata är inte fritt tillgängliga. Det begränsar'
if t.count(needle)<3:raise AssertionError(('training bullet count',t.count(needle)))
t=t.replace(needle,'* Träningsdata är inte fritt tillgängliga.\n  Det begränsar',3)
source=r['source']['other'];assert t.count('\n')==source.count('\n'),(t.count('\n'),source.count('\n'))
urls=lambda x:sorted(re.findall(r'https?://[^\s)]+',x))
assert urls(source)==urls(t),(urls(source),urls(t))
r['target_after']['other']=t;r['decision']='change';r['reason']='Återställde Markdown-radbrytningar för att matcha källans dokumentstruktur; samtliga länkar är bevarade.';p.write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n');updates.append(r)
# regenerate PO files for batches 1-3 from reviewed decisions
for batch in (1,2,3):
 d=json.loads((b/f'integration_openai-batch-{batch:04d}-reviewed.json').read_text());lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud OpenAI Integration\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
 def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
 for x in d['rows']:
  for f,s in x['source'].items():lines += [f"#: {x['source_id']}",f"msgctxt {q(x['source_id']+':'+f)}",f"msgid {q(s)}",f"msgstr {q(x['target_after'][f])}",'']
 (b/f'integration_openai-batch-{batch:04d}.sv.po').write_text('\n'.join(lines))
# Send/readback all seven changed rows; fresh target must match recorded before or after.
e={}
for z in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in z and not z.startswith('#'):k,v=z.split('=',1);e[k]=v.strip().strip('"').strip("'")
token=e['TRANSIFEX_TOKEN'];H={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
def op(req):
 for n in range(5):
  try:return urllib.request.urlopen(req,timeout=120)
  except urllib.error.HTTPError as ex:
   if ex.code not in (429,500,502,503,504) or n==4:raise
   time.sleep(min(2**n,8))
for r in updates:
 u='https://rest.api.transifex.com/resource_translations/'+r['translation_id']
 with op(urllib.request.Request(u,headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'})) as z:current=json.load(z)['data']['attributes'].get('strings')or{}
 if current not in (r['target_before'],r['target_after']):raise RuntimeError(('concurrent edit',r['position']))
 if current!=r['target_after']:
  body=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  with op(urllib.request.Request(u,data=body,headers=H,method='PATCH')) as z:z.read()
 with op(urllib.request.Request(u,headers={'Authorization':'Bearer '+token,'Accept':'application/vnd.api+json'})) as z:readback=json.load(z)['data']['attributes'].get('strings')or{}
 if readback!=r['target_after']:raise RuntimeError(('readback mismatch',r['position']))
print(json.dumps({'updated_positions':[r['position'] for r in updates],'row134_newlines':t.count('\n'),'source_newlines':source.count('\n'),'row134_urls':urls(t)},ensure_ascii=False))
