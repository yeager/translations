from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
countries={
'Albania':'Albanien','Argentina':'Argentina','Austria':'Österrike','Belgium':'Belgien',
'Bulgaria':'Bulgarien','Croatia':'Kroatien','Cyprus':'Cypern','Czechia':'Tjeckien',
'Denmark':'Danmark','Finland':'Finland','France':'Frankrike','Hungary':'Ungern',
'Iceland':'Island','Ireland':'Irland','Latvia':'Lettland','Liechtenstein':'Liechtenstein',
'Lithuania':'Litauen','Luxembourg':'Luxemburg','Malta':'Malta','Montenegro':'Montenegro',
'Nepal':'Nepal','Netherlands':'Nederländerna','North Macedonia':'Nordmakedonien',
'Norway':'Norge','Poland':'Polen','Portugal':'Portugal','Romania':'Rumänien',
'Serbia':'Serbien','Slovakia':'Slovakien','Slovenia':'Slovenien','Sweden':'Sverige',
'Türkiye':'Turkiet','Ukraine':'Ukraina',
}
other={
216:'1',
361:'Återges för icke-kommersiell användning inom NeoIPC Surveillance, med källangivelse.',
362:'Virusklassificeringen i ontologin följer de nedan angivna Master Species List och Virus Metadata Resource. Namn och rangbeteckningar omfattas inte av upphovsrätt.',
363:'LPSN innehåller listan. På sidan för ett namn anges om det är namnet som ska användas för dess taxon eller en synonym till det namnet.',
364:'Används med godkännande av MycoBanks förvaltare, på villkor att källan anges.',
365:'Upphovsrätt och ansvarsfriskrivning för ATC/DDD-indexet',
366:'LPSN:s upphovsrätt och användningsvillkor',
764:'Endast den engelska utgåvan är auktoritativ. Vid skillnader gäller den engelska utgåvan.',
765:'Rättelser och förslag kan lämnas på {url}.',
766:'Den här utgåvan har översatts från det engelska originalet av mänskliga översättare. En expert har granskat hela texten.',
767:'Den här utgåvan har översatts från det engelska originalet av mänskliga översättare och har ännu inte granskats av någon expert.',
768:'Den här utgåvan har översatts från det engelska originalet med artificiell intelligens (maskinöversättning). En expert har granskat hela texten.',
769:'Den här utgåvan har översatts från det engelska originalet med artificiell intelligens (maskinöversättning) och har ännu inte granskats av någon expert.',
770:'Den här utgåvan har översatts från det engelska originalet delvis av mänskliga översättare och delvis med artificiell intelligens (maskinöversättning). En expert har granskat hela texten.',
771:'Den här utgåvan har översatts från det engelska originalet delvis av mänskliga översättare och delvis med artificiell intelligens (maskinöversättning). Ingen expert har ännu granskat den.',
772:'Inofficiell översättning. Den engelska utgåvan är auktoritativ. Rättelser: {url}',
773:'Inofficiell översättning med artificiell intelligens. Den engelska utgåvan är auktoritativ. Rättelser: {url}',
774:'Inofficiell översättning, delvis utförd med artificiell intelligens. Den engelska utgåvan är auktoritativ. Rättelser: {url}',
775:'Inofficiell översättning.',
776:'Den här översättningen har inte gjorts av Världshälsoorganisationen (WHO). WHO ansvarar inte för översättningens innehåll eller riktighet. Den engelska originalutgåvan ska vara den bindande och autentiska utgåvan.',
}
f=polib.POFile();f.metadata=dict(p.metadata)
f.metadata.update({'PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review'})
changes=[]
for i,e in enumerate(p):
 if e.translated() and not e.fuzzy:continue
 v=other.get(i,countries.get(e.msgid))
 assert v is not None,(i,e.msgid)
 changes.append(dict(source=e.msgid,before=e.msgstr,after=v))
 e.msgstr=v;e.flags=[x for x in e.flags if x!='fuzzy'];f.append(e)
assert len(changes)==53,len(changes)
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
