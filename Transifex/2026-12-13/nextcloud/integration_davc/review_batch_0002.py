import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'integration_davc-live.json').read_text())['rows']
fix={
63:'Verifiera SSL-certifikatet. Inställningen ska alltid vara PÅ, utom vid anslutning till en tjänst via ett säkert internt nätverk',
70:'Det gick inte att hämta migreringsstatusen',71:'Det gick inte att läsa in lokala kalendrar eller adressböcker',
72:'Migreringen har startat och körs i bakgrunden',73:'Det gick inte att starta migreringen',74:'Det gick inte att avbryta migreringen',
76:'Vad som ska migreras',
81:'Tjänsten kan bara köra en migrering åt gången. Migreringen fortsätter i bakgrunden ungefär en gång per cron-körning, vilket kan ta flera minuter. Du kan stänga dialogrutan och komma tillbaka senare.',
83:'Vid senaste kontrollen: {offset} bearbetade objekt ({created} skapade, {updated} uppdaterade, {skipped} överhoppade, {errors} fel)',
95:'DAV-administratörsinställningarna har sparats',96:'Det gick inte att spara DAV-administratörsinställningarna',100:'Förbjud osäkra HTTP-anslutningar',
104:'För många anslutningsförsök. Försök igen om några minuter',109:'Synkroniseringen har startats för många gånger. Försök igen om några minuter'}
why={63:'Tog bort den upprepade verifieringstexten och formulerade inställningens rekommenderade läge tydligt.',70:'Rättade stavning och engelsk meningsbyggnad.',71:'Rättade engelsk meningsbyggnad och använde konsekvent ”läsa in”.',72:'Ersatte det engelsknära fragmentet och kommateringsfelet med en fullständig svensk mening.',73:'Rättade engelsk meningsbyggnad och tog bort tillagd slutpunkt.',74:'Rättade engelsk meningsbyggnad.',76:'Gjordes till en idiomatisk rubrik.',81:'Ersatte det engelsknära ”går framåt” och den långa tankstreckskonstruktionen med tydlig svensk text.',83:'Förtydligade att räknaren gäller bearbetade objekt och gjorde uppräkningen begriplig.',95:'Förenklade det oidiomatiska sammansatta ordet och klargjorde att det är administratörsinställningarna.',96:'Förenklade det oidiomatiska sammansatta ordet.',100:'Gjordes benämningen tydlig på idiomatisk svenska.',104:'Delade källans kommateringsfel i två tydliga meningar.',109:'Delade källans kommateringsfel i två tydliga meningar.'}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live[60:120],61):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:assert set(src)==set(before)=={'other'};after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 assert src['other'].count('\n')==after['other'].count('\n'),i
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och sammanhang; den befintliga översättningen behålls.')})
(b/'integration_davc-batch-0002-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'integration_davc','date':'2026-12-13','batch':'61-120','row_count':60,'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud DAV Connector\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'integration_davc-batch-0002.sv.po').write_text('\n'.join(lines))
E={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):k,v=line.split('=',1);E[k]=v.strip().strip('"').strip("'")
t=E['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};verified=[]
for r in rows:
 if r['decision']!='change':continue
 u=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:current=json.load(z)['data']['attributes'].get('strings')or{}
 if current not in (r['target_before'],r['target_after']) and not ((r['position']==63 and current.get('other','').startswith('Verifiera SSL-certifikatet.')) or (r['position']==83 and current.get('other','').startswith('Vid den senaste kontrollen hade'))):raise RuntimeError(('concurrent edit',r['position']))
 if current!=r['target_after']:
  body=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  with urllib.request.urlopen(urllib.request.Request(u,data=body,headers=H,method='PATCH'),timeout=120) as z:z.read()
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback mismatch',r['position']))
 verified.append(r['position'])
print(json.dumps({'reviewed_rows':len(rows),'changed_rows':sum(r['decision']=='change' for r in rows),'sent_and_readback_verified':verified},ensure_ascii=False))
