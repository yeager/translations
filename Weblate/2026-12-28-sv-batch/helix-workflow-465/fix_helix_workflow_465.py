import json,yaml,re,collections,pathlib,shutil,polib
P=pathlib.Path
a=json.loads(P('helix-terms-464.json').read_text())
texts=[
'Flytta kanal','Kräver paketet {} för att byta spole','Inget filament i IFS-kanal {1}',
'Inga spolar matchar din sökning','OpenAMS hanterar länken för den här spolen','Placera spolarna',
'Mätningen misslyckades','Mäter Z...','Mäter punkt {} av {}','Mätningen stoppades vid {}',
'Mäter... ({} punkter)',
'Ta bort PEI-skivan från byggplattan och börja sedan igen. Mätning genom skivan ger felaktiga resultat.',
'Återupptagning kräver omstart','Återupptagningen avbröts','Återupptagningen misslyckades',
'Förberedelsen för återupptagning misslyckades','Sök efter spolar...','Spolar',
'Spolar som används på den här skrivaren','Spolarna är borttagna',
'Spolar på byggplattan. Starta torkningen eller bekräfta att inga placerades där.',
'Spolarna borttagna','Starta mätningen',
'Kontrollerar fortfarande skrivarens kanaluppgifter. Försök igen om en stund.',
'Stopp mellan kanalen och hubben','Tryck på Återuppta för att försöka ladda igen från {}.',
'Byggplattan stängs av. Spolarna sitter kvar låsta på byggplattan tills du bekräftar att de har tagits bort.',
'Kanalinställningarna ändrades inte.',
'Utskriften flyttades till {} men återupptogs inte. Kontrollera {} och tryck sedan på Återuppta.',
'Skrivaren registrerar kanal {} i skrivhuvudet, inte den här',
'Stäng av förbikopplingsläget för att ladda från en kanal',
'Mata ur','Utmatningen misslyckades','Mata ur vid slutet','Mata ur innan du läser etiketten',
'Utmatningen är klar. Dra filamentet ur {}.','Utmatningen misslyckades',
'Makrot för utmatning är inte konfigurerat','Mata ur och läs sedan etiketten igen.',
'Matar ur...','Använd Mata ur före Mata ut','Byter inte spole när filamentet tar slut',
'Läser fortfarande skrivarens kanaluppgifter','Ingen kanal innehåller filament',
'Kanalen nådde inte skrivhuvudet','Mata ur kanal {} med dess egna spetsvärden',
'Spolar med samma bokstav tar över efter varandra när filamentet tar slut.',
'Välj kanalen här','Spolar: %zu','Spolar: %zu/%zu',
'Moonraker är anslutet till Spoolman, som håller reda på dina spolar och hur mycket filament som finns kvar. Visa dem på skärmen för filamenthantering.',
'Mina spolar','Ingen kanal att spara till','Tryckkompensation per kanal',
'Utskriftsfilens värde gäller för hela utskriften.\nDärefter gäller kanalens, Spoolmans, materialets och sist skrivarens konfiguration.\n”Manuellt”: ändrat här eller på en annan skärm.',
'För in nytt filament i {} och tryck sedan på Återuppta.',
'{0} har slut på filament. För in nytt filament i {1} och tryck sedan på Ladda och återuppta.',
'{} har filament igen. Tryck på Ladda och återuppta för att ladda det och fortsätta utskriften.',
'Återuppta på den avsvalnade byggplattan',
]
assert len(texts)==len(a),(len(texts),len(a))
rx=re.compile(r'\{[^{}]*\}|%(?:\([^)]+\))?(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.\d+)?(?:hh|ll|[hljztL])?[diuoxXfFeEgGaAcspn%]')
root=P('aligned-candidates-465')
if root.exists():shutil.rmtree(root)
shutil.copytree('aligned-candidates-462',root)
f=root/'helixscreen--helixscreen.jsonl';rows=[json.loads(l) for l in f.read_text().splitlines()]
h=yaml.safe_load(P('helixscreen-sv-context-462.yml').read_text())
d=polib.POFile();d.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
log=[]
for x,new in zip(a,texts):
 s=x['source'][0]
 assert collections.Counter(rx.findall(s))==collections.Counter(rx.findall(new)),(s,new)
 m=[r for r in rows if r['context']==x['context'] and r['source']==x['source']]
 assert len(m)==1 and m[0]['candidate']==x['candidate'],s
 m[0]['candidate']=new;m[0]['status']='locally_reviewed';h['translations'][s]=new
 d.append(polib.POEntry(msgid=s,msgstr=new));log.append({'source':s,'before':x['candidate'],'after':new})
f.write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
yaml.safe_dump(h,open('helixscreen-sv-context-465.yml','w'),allow_unicode=True,sort_keys=False,width=100000)
d.save('helixscreen-delta-465.po')
P('helixscreen-review-465.json').write_text(json.dumps(log,ensure_ascii=False,indent=2))
P('helixscreen-465-text.txt').write_text('\n'.join(x['after'] for x in log)+'\n')
print('rättade',len(log))
