import json,re,urllib.request
from pathlib import Path
b=Path(__file__).parent;live=json.loads((b/'geoblocker-live.json').read_text())['rows'];old_path=b/'geoblocker-reviewed.json';old_rows={r['source_id']:r for r in json.loads(old_path.read_text())['rows']} if old_path.exists() else {}
fix={
1:'Uppdateringen kan inte genomföras. ',
2:'Uppdateringen kan genomföras. ',
3:'Uppdatering pågår. ',
4:'Uppdateringsstatusen är okänd. ',
60:'Status för den valda tjänsten: ',
61:'Databasens datum: ',
62:'Konfiguration av den valda tjänsten: ',
9:'Ditt inloggningsförsök från landet ”%s” blockeras av Nextcloud-appen GeoBlocker. Kontakta administratören om detta orsakar problem.',
10:'OK. Den här tjänsten returnerar alltid ”%s” för ”Landet kunde inte hittas”.',
18:'FEL: Databasen är ogiltig, har fel åtkomsträttigheter eller ligger inte på %s.',
20:'FEL: ”geoip2.phar” verkar inte ligga på rätt plats eller ha rätt åtkomsträttigheter.',
24:'IPv6 fungerar bara på system med 64 bitar eller mer. Kom ihåg att uppdatera databasen igen när systemet uppgraderas till 64 bitar.',
43:'Uppdateringen har ett odefinierat tillstånd. Kontakta utvecklaren.',
45:'Blockerar användare utifrån vilket land deras IP-adress uppskattas höra till.',
46:'Det här är ett gränssnitt till tjänster för geografisk lokalisering som gör det möjligt att blockera (beta), fördröja (beta) och logga inloggningsförsök från angivna länder.\nInloggningsförsök från IP-adresser i det lokala nätverket blockeras, fördröjs eller loggas aldrig.\nI den nuvarande versionen visas inloggningssidan normalt för alla, oavsett land. Inloggningsförsök med ett användarnamn som inte finns misslyckas också som vanligt, oavsett land.\nEn felaktig Nextcloud-konfiguration, särskilt i en container, kan göra att all åtkomst verkar komma från en IP-adress i det lokala nätverket.\nHur korrekt ett land kan fastställas utifrån en IP-adress beror helt på vilken tjänst som används.\n\nLänder kan anges med en tillåtelselista eller en blocklista.\n\nTillgängliga tjänster för geografisk lokalisering:\n- Geoiplookup (lokalt program på värden)\n- MaxMind GeoLite2 (lokal databas som nås via PHP-API)\n- Data från regionala internetregister (en Nextcloud-SQL-databas som byggs upp med data som laddas ned från RIR-servrarnas FTP-servrar)\n\nI README-filen i kodförrådet på GitHub (hemsida till höger) finns hjälp med att konfigurera tjänsterna för geografisk lokalisering.',
48:'Det här är ett gränssnitt till tjänster för geografisk lokalisering som gör det möjligt att blockera (beta), fördröja (beta) och logga inloggningsförsök från angivna länder. ',
55:'Hur korrekt ett land kan fastställas utifrån en IP-adress beror helt på vilken tjänst som används.',
67:'Endast de valda länderna blockeras (blocklista)',
56:'Hjälp med att konfigurera tjänsterna för geografisk lokalisering finns i README-filen i',
85:'LANDET KUNDE INTE HITTAS',
83:'Alternativ för att testa om GeoBlocker fungerar som förväntat:',
84:'Nästa inloggningsförsök för användaren ”%s” simuleras som om det kom från följande IP-adress:',
111:'Saint Barthélemy',
125:'Demokratiska republiken Kongo',
127:'Republiken Kongo',
139:'Julön',
162:'Storbritannien och Nordirland',
180:'Hongkong',
205:'Saint Kitts och Nevis',
213:'Saint Lucia',
226:'Saint Martin (Frankrike)',
231:'Myanmar',
233:'Macao',
265:'Saint Pierre och Miquelon',
268:'Palestina',
284:'Saint Helena',
296:'Sint Maarten (Nederländerna)',
299:'Turks och Caicosöarna',
305:'Tokelau',
317:'Små avlägset belägna öar (USA)',
328:'Wallis och Futunaöarna',
}
def ph(s):return sorted(re.findall(r'\{[^{}]+\}|%(?:\d+\$)?[sdif]|%n',s))
rows=[]
for i,r in enumerate(live,1):
 src=r['source'];before=r['target'];after=dict(before)
 if i in fix:
  assert set(src)==set(before)=={'other'},(i,set(src),set(before))
  after['other']=fix[i]
 for form,s in src.items():assert ph(s)==ph(after.get(form,'')),(i,ph(s),ph(after.get(form,'')))
 rows.append({**r,'position':i,'target_before':before,'target_after':after,'decision':'change' if before!=after else 'keep','reason':'Radgranskad mot geoblockeringskontext, svenska skrivregler och vedertagna svenska landsnamn; platshållare och sammanfogade fragment kontrollerade.'})
(b/'geoblocker-reviewed.json').write_text(json.dumps({'project':'Nextcloud','resource':'geoblocker','date':'2026-12-13','row_count':len(rows),'rows':rows},ensure_ascii=False,indent=2)+'\n')
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
lines=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud GeoBlocker\\n"','"Language: sv\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','"PO-Revision-Date: 2026-12-13 00:00+0000\\n"','"Last-Translator: Swedish review\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','']
for r in rows:
 for form,s in r['source'].items():lines += [f"#: {r['source_id']}",f"msgctxt {q(form)}",f"msgid {q(s)}",f"msgstr {q(r['target_after'][form])}",'']
(b/'nextcloud-geoblocker-reviewed.sv.po').write_text('\n'.join(lines))
env={}
for line in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines():
 if '=' in line and not line.startswith('#'):
  k,v=line.split('=',1);env[k]=v.strip().strip('"').strip("'")
t=env['TRANSIFEX_TOKEN'];base='https://rest.api.transifex.com/resource_translations/';headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json','Content-Type':'application/vnd.api+json'};verified=[]
for r in rows:
 if r['decision']!='change':continue
 url=base+r['translation_id']
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:current=json.load(z)['data']['attributes'].get('strings')or{}
 allowed=[r['target_before'],r['target_after']];previous=old_rows.get(r['source_id'])
 if previous:allowed.append(previous.get('target_after',{}))
 if current not in allowed:raise RuntimeError(('concurrent edit',r['position']))
 if current!=r['target_after']:
  body=json.dumps({'data':{'type':'resource_translations','id':r['translation_id'],'attributes':{'strings':r['target_after']}}},ensure_ascii=False).encode()
  with urllib.request.urlopen(urllib.request.Request(url,data=body,headers=headers,method='PATCH'),timeout=120) as z:z.read()
 with urllib.request.urlopen(urllib.request.Request(url,headers={'Authorization':'Bearer '+t,'Accept':'application/vnd.api+json'}),timeout=120) as z:item=json.load(z)['data']
 if item['attributes'].get('strings')!=r['target_after']:raise RuntimeError(('readback mismatch',r['position']))
 verified.append(r['position'])
print(json.dumps({'rows':len(rows),'corrections_proposed':sum(r['decision']=='change' for r in rows),'sent_and_readback_verified':verified},ensure_ascii=False))
