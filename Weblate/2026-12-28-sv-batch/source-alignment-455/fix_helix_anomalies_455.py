import json,yaml,re,collections,polib
a=json.load(open('helix-anomalies-455.json'))
t={
0:'Material',1:'Mäter vibrationer... {}%',2:'Namn',3:'Inga matchande utskrifter',4:'Effekt',
5:'Utskrifter',6:'Skrivs ut separat på ungefär {}',7:'Spagettibildning upptäckt (%d%%)',8:'System',9:'Test',
10:'Sidorna ska mötas på samma höjd. Om de skiljer sig åt är {} något felinställt.',
11:'Den här filen skriver ut {0} och {1} genom ett munstycke. {0} kan brännas och täppa till munstycket vid temperaturerna som {1} kräver.',
12:'Den här filen skriver ut {0} och {1} tillsammans. Värmen från kammaren och byggplattan som {1} kräver kan mjuka upp {0} och täppa till dess munstycke.',
13:'Snedhetskompensationen har sparats. Utskrifter använder den.',
14:'Volym',15:'Volym {}%',16:'Z-intervall',
17:'Z-förskjutning sparad ({:+.3f} mm). Klipper startar om...',
18:'Klart vid {} · {}%',19:'utskrifter',20:'referens',21:'mål {}%',22:'mål {}°',
23:'{0} är öppna. {1} skrivs ut bäst i ett varmt, stängt hölje. En öppen dörr kyler kammaren och kan orsaka skevhet eller lagersprickor. Stäng dem eller starta ändå.',
24:'{0} är öppen. {1} skrivs ut bäst i ett varmt, stängt hölje. En öppen dörr kyler kammaren och kan orsaka skevhet eller lagersprickor. Stäng den eller starta ändå.',
25:'{0} motor, kompensation på: {1:.0f} mm/s ({2} av {3})',
26:'{0} motor: {1:.0f} mm/s ({2} av {3})',
27:'{:.0f} g av {} · {}%',28:'{:.1f} Hz isär',29:'{:.2f} mm intervall',
30:'{} band med {} mellanrum. Skriver ut en kvadrat på {:.0f} mm, {:.0f} mm hög.',
31:'{} utskrifter',32:'{} remsor med {} mm mellanrum',
}
y=yaml.safe_load(open('helixscreen-sv-context-440.yml'))
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
log=[]
rx=re.compile(r'\{[^{}]*\}|%(?:\([^)]+\))?(?:\d+\$)?[-+#0]*(?:\d+|\*)?(?:\.\d+)?[diuoxXfFeEgGaAcspn%]')
for i,new in t.items():
 src,old=a[i];assert y['translations'][src]==old
 assert collections.Counter(rx.findall(src))==collections.Counter(rx.findall(new)),(i,src,new)
 y['translations'][src]=new
 p.append(polib.POEntry(msgid=src,msgstr=new))
 log.append({'source':src,'before':old,'after':new})
yaml.safe_dump(y,open('helixscreen-sv-context-455.yml','w'),allow_unicode=True,sort_keys=False,width=100000)
p.save('helixscreen-delta-455.po')
json.dump(log,open('helixscreen-review-455.json','w'),ensure_ascii=False,indent=2)
open('helixscreen-455-text.txt','w').write('\n'.join(x['after'] for x in log)+'\n')
print('rättade',len(log))
