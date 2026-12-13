import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'integration_giphy-live.json').read_text())['rows']
fix={
1:'GIF-väljare från Giphy',
3:'GIF-filer från Giphy',
7:'Giphy-integrering',
8:'Integrering med Giphy',
9:'Giphy-integreringen tillhandahåller en samlad söktjänst för GIF-filer.\n\nDen tillhandahåller även en länkförhandsvisning som visar GIF-filer och gör det möjligt att söka efter GIF-filer i Talk, Text och eventuellt på andra ställen i Nextcloud.\n\nBörja skriva `/giphy` för att använda SmartPicker.',
14:'Giphys administrationsinställningar har sparats',
15:'Det gick inte att spara Giphys administrationsinställningar',
17:'Du kan skapa en Giphy API-nyckel i Giphys utvecklarinställningar.',
19:'Innehållsklassificering',
20:'Aktivera sökning efter GIF-filer',
24:'Sökning efter GIF-filer har inaktiverats av administratören',
25:'Förhandsvisningar av GIF-länkar har inaktiverats av administratören',
26:'Läser in GIF-filer',
27:'Sök efter GIF-filer',
29:'För många begäranden till Giphy. Kontakta administratören.',
31:'GIF-väljare från Giphy',
35:'Fäll ihop alla GIF-filer från Giphy',
36:'Expandera alla GIF-filer från Giphy'
}
why={1:'Förenklade prepositionen och använde Giphy som avsändare.',3:'Använde konsekvent benämningen GIF-filer.',7:'Använde etablerad svensk term för integration.',8:'Gjorde frasen naturlig och konsekvent med resursnamnet.',9:'Rättade provider-jargong, förbättrade flytet och bevarade funktion och kommandot `/giphy`.',14:'Ersatte det oidiomatiska administratörsinställningar med administrationsinställningar.',15:'Samma term som i meddelandet om lyckad sparning.',17:'Gjorde relationen mellan nyckeln och Giphys utvecklarinställningar tydlig.',19:'Klargjorde att klassificeringen gäller GIF-innehåll.',20:'Gjorde åtgärdstexten direkt och naturlig.',24:'Konkretiserade vad sökningen gäller.',25:'Använde samma GIF-terminologi som i övriga rader.',26:'Gjorde laddningsstatusen idiomatisk och fullständig.',27:'Klargjorde att sökningen gäller GIF-filer.',29:'Använde etablerad svensk API-term.',31:'Gjorde benämningen naturlig och konsekvent med rad 1.',35:'Klargjorde vad som fälls ihop.',36:'Använde korrekt motsatsverb till fäll ihop.'}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:assert set(src)==set(before)=={'other'};after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 assert all(src[f].count('\n')==after[f].count('\n') for f in src),i
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'integration_giphy-batch-0001-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'integration_giphy','date':'2026-12-13','batch':'1-37','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Giphy Integration\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'integration_giphy-batch-0001.sv.po').write_text('\n'.join(lines))
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
t=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};verified=[]
for r in rows:
 if r['decision']!='change':continue
 u=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:current=json.load(z)['data']['attributes'].get('strings')or{}
 if current not in (r['target_before'],r['target_after']):raise RuntimeError(('concurrent edit',r['position']))
 if current!=r['target_after']:
  body=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  with urllib.request.urlopen(urllib.request.Request(u,data=body,headers=H,method='PATCH'),timeout=120) as z:z.read()
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback mismatch',r['position']))
 verified.append(r['position'])
print(json.dumps({'reviewed_rows':len(rows),'changed_rows':sum(r['decision']=='change' for r in rows),'sent_and_readback_verified':verified},ensure_ascii=False))
