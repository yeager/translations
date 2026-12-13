import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'gestion-live.json').read_text())['rows'];old_path=b/'gestion-batch-0001-reviewed.json';old_rows={r['source_id']:r for r in json.loads(old_path.read_text())['rows']} if old_path.exists() else {}
fix={
25:'Logotyp i sidhuvudet',
46:'# Driv ditt företag med Gestion\nDen här Nextcloud-appen gör faktureringen enkel, säker och effektiv för frilansare, mikroföretagare och småföretag.\n\n## Viktiga funktioner:\n* Lägg till och hantera kundprofiler\n* Skapa och anpassa produktposter\n* Skapa professionella offerter och fakturor i PDF-format\n* Välj en avsändarprofil med egna kontaktuppgifter och logotyp inom samma juridiska person\n* Skapa elektroniska fakturor i Factur-X-format\n* Skicka PDF-filer direkt via e-post från appen\n* Lagra skapade dokument säkert i din Nextcloud-instans\n* Följ upp företagets verksamhet mer effektivt\n\n✨ Elektronisk fakturering stöds i Frankrike. Gestion kan skapa Factur-X-fakturor som kombinerar en läsbar PDF med strukturerade elektroniska fakturauppgifter.\n\nFactur-X-filer kan alltid skapas och hämtas utan extern plattform. Företag som använder Frankrikeprofilen kan koppla Gestion till Qonto för elektronisk fakturering och, om de vill, visa månadens banktransaktioner.\n\nSystemet för att skapa PDF-filer har också gjorts om för att förbättra dokumentens layout, utseende och kompatibilitet.\n\nGestion passar väl in i Nextcloud-ekosystemet och låter dig behålla kontrollen över företagets data.\n\nOm du behöver anpassningar för att följa reglerna i ditt land kan du skapa ett ärende i GitHub-kodförrådet.\n\n[![Donera](https://img.shields.io/badge/Donate-Buy%20me%20a%20coffee-yellow.svg)](https://www.buymeacoffee.com/benjaminaimard)',
48:'Återställningen misslyckades. Kontrollera arkivet, instansen och serverns gräns för storleken på uppladdade filer.',
58:'Importerar…',
59:'Det gick inte att importera den här kontakten.',
}
why={25:'Rättade felaktigt bindestreck och använde samma mönster som ”Logotyp i sidfoten”.',46:'Radgranskad mot fullständig produktbeskrivning; rättade idiomatik, juridisk terminologi, Frankrikeprofil/Qonto-relation och GitHub-kodförråd. Tog bort onödig upprepning av appnamnet. Markdown, länkar och kodformatering bevarade.',48:'Förtydligade att serverbegränsningen gäller filernas uppladdningsstorlek.',58:'Tog bort det felaktiga mellanrummet före ellipsen.',59:'Bytte stel pronomenform mot idiomatisk svensk formulering.'}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live[:60],1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:
  assert set(src)==set(before)=={'other'};after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':why.get(i,'Radgranskad mot källtext och Gestion-kontext; befintlig översättning behålls.')})
out={'project':'Nextcloud','resource':'gestion','date':'2026-12-13','batch':'1-60','row_count':60,'rows':rows};(b/'gestion-batch-0001-reviewed.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Gestion\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'gestion-batch-0001.sv.po').write_text('\n'.join(lines))
e={}
for l in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in l and not l.startswith('#'):k,v=l.split('=',1);e[k]=v.strip().strip('"').strip("'")
t=e['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';H={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};verified=[]
for r in rows:
 if r['decision']!='change':continue
 u=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:current=json.load(z)['data']['attributes'].get('strings')or{}
 allowed=[r['target_before'],r['target_after']];previous=old_rows.get(r['source_id'])
 if previous:allowed.append(previous.get('target_after',{}))
 if current not in allowed:raise RuntimeError(('concurrent edit',r['position']))
 if current!=r['target_after']:
  body=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  with urllib.request.urlopen(urllib.request.Request(u,data=body,headers=H,method='PATCH'),timeout=120) as z:z.read()
 with urllib.request.urlopen(urllib.request.Request(u,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback mismatch',r['position']))
 verified.append(r['position'])
print(json.dumps({'reviewed_rows':len(rows),'changed_rows':len(fix),'sent_and_readback_verified':verified},ensure_ascii=False))
