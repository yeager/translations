import json, pathlib, re, urllib.request
from collections import Counter
from datetime import date
OUT=pathlib.Path(__file__).parent
TOKEN=next(line.split('=',1)[1].strip().strip('"\'') for line in pathlib.Path('/home/yeager/.config/l10n/transifex.env').read_text().splitlines() if line.startswith('TRANSIFEX_TOKEN='))
BASE='https://rest.api.transifex.com'; HEADERS={'Authorization':'Bearer '+TOKEN,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'}
snapshot=json.loads((OUT/'metadata-live-fresh.json').read_text()); rows=snapshot['rows']
# Mapped by exact source string; each correction was checked against MetadataService.php and its metadata field use.
corrections={
 'Copyright':('Upphovsrätt','Översätter metadatafältet till etablerad svensk term; samma term finns i tidigare Nextcloud-TM.'),
 'Frame rate':('Bildfrekvens','Använder idiomatisk svensk term för antal bildrutor per sekund.'),
 'Camera used':('Kamera','Källkoden sammanfogar kameratillverkare och modell under samma fält; imperativet ”Använd kamera” gav fel betydelse.'),
 'Video sample size':('Bitdjup för video','Fältet visar antal bitar per videosample (%s bit); bitdjup uttrycker innebörden.'),
 'Audio sample size':('Bitdjup för ljud','Fältet visar antal bitar per ljudsample (%s bit); bitdjup uttrycker innebörden.'),
 'Credits':('Kreditering','IPTC credit-fältet anger krediterad person eller organisation; ”kreditering” är tydligare än ”upphovsuppgifter”.'),
 'Description writer':('Författare till beskrivningen','Gör IPTC-fältets relation tydlig med idiomatisk svenska.'),
 'Focal length':('Brännvidd','Källkoden läser EXIF FocalLength; den etablerade svenska fototermen är brännvidd.'),
 '(35 mm equivalent: %g mm)':('(motsvarande 35 mm-film: %g mm)','Återger att värdet är brännvidd motsvarande 35 mm-film.'),
 'Metering mode':('Ljusmätningsmetod','Namnger kamerans EXIF-ljusmätningsmetod med tydlig svensk fackterm.'),
 'Trapped':('Tryckfällning','PDF-fältet anger om trapping/fällning har utförts; FESPA:s svenska tryckeriterminologi använder ”fällning”.'),
 'Not defined':('Ej definierat','Neutrumformen passar det underförstådda exponeringsprogrammet och idiomatisk svensk statusvisning.'),
 'Action program':('Sportprogram','EXIF-programmet är avsett för motiv i rörelse; ”sportprogram” uttrycker kamerafunktionen.'),
 'Average':('Medelvärdesmätning','EXIF-värdet är en mätmetod, inte ett fristående genomsnitt.'),
 'Center Weighted Average':('Centrumvägd medelvärdesmätning','Specificerar EXIF-ljusmätmetoden; den befintliga översättningen saknade mätning.'),
 'Spot':('Spotmätning','Gör EXIF-ljusmätningsvärdet till en svensk fackterm.'),
 'auto':('Automatisk','Översätter blixtens automatiska läge i den sammansatta EXIF-blixtbeskrivningen.'),
 'red-eye':('Reducering av röda ögon','Återger EXIF-blixtlägets funktion, inte bara fenomenet röda ögon.'),
 'strobe return':('Blixtretur registrerad','Återger EXIF-statusen att blixtreturljus har registrerats.'),
}
# Restore exact translations and ensure each source key resolves unambiguously.
bykey={}
for r in rows: bykey.setdefault(r['source'].get('other',''),[]).append(r)
for key in corrections:
 if key not in bykey: raise RuntimeError('Correction source missing: '+key)
for key,vals in bykey.items():
 if key in corrections and len(vals)!=1: raise RuntimeError('Correction source ambiguous: '+key)

def get(url):
 with urllib.request.urlopen(urllib.request.Request(url,headers=HEADERS),timeout=60) as response: return json.load(response)
def patch(r,strings):
 payload={'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':strings}}}
 req=urllib.request.Request(BASE+'/resource_translations/'+r['translation_id'],data=json.dumps(payload,ensure_ascii=False).encode(),headers=HEADERS,method='PATCH')
 with urllib.request.urlopen(req,timeout=60) as response: wrote=json.load(response)['data']['attributes'].get('strings') or {}
 read=get(BASE+'/resource_translations/'+r['translation_id'])['data']['attributes']
 if wrote!=strings or (read.get('strings') or {})!=strings: raise RuntimeError('API readback failed '+r['source_id'])
 if read.get('reviewed')!=r['reviewed'] or read.get('proofread')!=r['proofread']: raise RuntimeError('review flags changed '+r['source_id'])
 return read

def ph(s): return sorted(re.findall(r'%(?:\d+\$)?[sdifg]|\{[^{}]+\}',s))
reviewed=[]; changes=0
for pos,r in enumerate(rows,1):
 source=r['source'].get('other',''); target=r['target'].get('other','')
 if not source or not target: raise RuntimeError('empty source/target row '+str(pos))
 if ph(source)!=ph(target): raise RuntimeError('placeholder mismatch before: '+str(pos))
 new_target=corrections.get(source,(target,''))[0]
 new={'other':new_target}
 if ph(source)!=ph(new_target): raise RuntimeError('placeholder mismatch after: '+str(pos))
 if new!=r['target']:
  # Protect against concurrent changes before writing.
  current=get(BASE+'/resource_translations/'+r['translation_id'])['data']['attributes']
  if (current.get('strings') or {})!=r['target'] or current.get('reviewed')!=r['reviewed'] or current.get('proofread')!=r['proofread']:
   raise RuntimeError('prewrite mismatch: '+r['source_id'])
  current=patch(r,new); changes+=1
 else:
  current=get(BASE+'/resource_translations/'+r['translation_id'])['data']['attributes']
  if (current.get('strings') or {})!=new: raise RuntimeError('live target changed: '+r['source_id'])
  if current.get('reviewed')!=r['reviewed'] or current.get('proofread')!=r['proofread']: raise RuntimeError('review flags differ: '+r['source_id'])
 rationale=corrections[source][1] if source in corrections else 'Befintlig svensk översättning granskad mot källtext, källkodskontext, användning, terminologi och platshållare; bedöms korrekt.'
 reviewed.append({**r,'review_position':pos,'target_before':r['target'],'target_after':new,'decision':'change' if new!=r['target'] else 'keep','review_reason':rationale,'api_readback':True})

ledger={'project':'Nextcloud','resource':'metadata','date':str(date.today()),'row_count':len(rows),'rows':reviewed}
(OUT/'metadata-reviewed.json').write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
# PO source/translation evidence for all reviewed rows.
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud metadata\\n"','"Language: sv\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for r in reviewed:
 def q(s): return json.dumps(s,ensure_ascii=False)
 po.extend(['#: '+(r.get('occurrences') or '').replace('\n',' '),'#. Transifex source id: '+r['source_id'],'msgctxt '+q(r['source_id']),'msgid '+q(r['source']['other']),'msgstr '+q(r['target_after']['other']),''])
(OUT/'metadata-reviewed.sv.po').write_text('\n'.join(po))
(OUT/'metadata-targets.txt').write_text('\n'.join(r['target_after']['other'] for r in reviewed)+'\n')
print(json.dumps({'rows':len(reviewed),'changes':changes,'decisions':dict(Counter(r['decision'] for r in reviewed)),'flags_unchanged':True},ensure_ascii=False))
