import pathlib,json,polib,re,collections
b=pathlib.Path(__file__).parent
out=b/'helixscreen-terms-495';out.mkdir(exist_ok=True)
p=polib.pofile(str(b/'repaired-qa-helixscreen.po'))
old=json.loads((b/'helixscreen-local-merged-500.json').read_text());new=old.copy()
sources={e.msgctxt:e.msgid for e in p}
manual={
'13':'Förbered modellen för utskrift själv',
'3153':'Vänstersidan och framsidan i sidoljus: kontrollera var de sammanfaller. Om höjderna är lika används den höjden, annars skrivs detta pass ut igen.',
'2830':'Förberedd för ett munstycke på {:g} mm, men skrivaren har {:g} mm.',
'5307':'Visa färger från utskriftsförhandsvisningen',
'5366':'Färger i utskriftsförhandsvisningen',
'5367':'Förberedd för en annan konfiguration',
'5376':'Skivningsprogram',
'6327':'Denna .3mf-fil innehåller ingen förberedd byggplatta att skriva ut.',
'7625':'{} fick slut på {}. Välj ett laddat verktygshuvud för att slutföra utskriften. Det behåller temperaturerna som angavs när utskriftsfilen förbereddes för det ursprungliga filamentet.',
'7722':'Enligt utskriftsfilen är bädden {0}.',
'7723':'Enligt utskriftsfilen är bädden {0} för första lagret, sedan {1}.',
'2511':'Ge ett material som skivningsprogrammet skickar ett eget förskjutningsvärde',
'3316':'Sänk temperaturen i skivningsprogrammets filamentprofil eller höj max_temp endast om hotend-enheten är dimensionerad för det.',
'4127':'Varvtal för detaljkylningsfläkt, hotendfläkt och extrafläkt',
'4837':'Starta om, sätt tillbaka verktygshuvudet och kontrollera att hotend-enheten är helt inskjuten.',
'6029':'Det högsta flödet som denna hotend klarar, oavsett material',
'6701':'Stäng av båganpassning i skivningsprogrammet och skapa om utskriftsfilen.',
'7011':'När ett skivningsprogram laddar upp och startar en fil som går utanför skrivarens rörelse- eller temperaturgränser, använder ett verktyg som saknas eller har förberetts för en annan munstycksstorlek, behåll filen men starta den inte.',
'2762':'Hotend','2763':'Hotendfläkt','2764':'Hotendvärmare','2590':'Värm upp hotend-enheten.',
'3712':'Ingen hotend',
}
for e in p:
 k=e.msgctxt;s=e.msgid;t=old.get(k,'')
 if re.search(r'toolhead',s,re.I):
  t=re.sub('skrivhuvud',lambda m:'Verktygshuvud' if m.group()[0].isupper() else 'verktygshuvud',t,flags=re.I)
 if re.search(r'\bhotend\b',s,re.I):
  for a,z in [('värmeblockets','hotend-enhetens'),('värmeblocket','hotend-enheten'),('värmeblocken','hotend-enheterna'),('värmeblock','hotend-enhet'),('Värmeblock','Hotend-enhet'),('värmeblocks-','hotend-')]:
   t=t.replace(a,z)
 if re.search(r'\bslicer\b',s,re.I):
  for a,z in [('skivarens','skivningsprogrammets'),('skivaren','skivningsprogrammet'),('skivare','skivningsprogram')]:
   t=t.replace(a,z)
 if re.search(r'\b(slice|sliced|slicing|re-slice)\b',s,re.I):
  for a,z in [('Skiva om filen','Skapa om utskriftsfilen'),('Skiva om med','Förbered utskriftsfilen på nytt med'),('Skiva om äldre filer','Förbered äldre utskriftsfiler på nytt'),('Skiva filen igen','Skapa om utskriftsfilen'),('skiva sedan filen igen','skapa sedan om utskriftsfilen'),('Skiva filen i millimeter','Förbered utskriftsfilen i millimeter'),('Skivad för','Förberedd för'),('skivades för','förbereddes för'),('har skivats för','har förberetts för'),('som skivats för','som förberetts för')]:
   t=t.replace(a,z)
 t=manual.get(k,t)
 new[k]=t
changes=[];po=polib.POFile();po.metadata={'Project-Id-Version':'HelixScreen','Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
pat=re.compile(r'\{[^{}]*\}|%(?:\.\d+)?(?:zu|lu|[a-zA-Z])')
for e in p:
 k=e.msgctxt;t=new[k]
 if t!=old.get(k):
  assert collections.Counter(pat.findall(e.msgid))==collections.Counter(pat.findall(t)),(k,e.msgid,t)
  changes.append({'id':k,'source':e.msgid,'before':old.get(k),'after':t})
  po.append(polib.POEntry(msgctxt=k,msgid=e.msgid,msgstr=t,flags=['fuzzy']))
po.save(str(out/'changes.po'))
(out/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2))
(out/'helixscreen-sv-draft.json').write_text(json.dumps(new,ensure_ascii=False,indent=2))
(out/'text.txt').write_text('\n'.join(x['after'] for x in changes))
print(len(new),'catalog entries;',len(changes),'changed')
