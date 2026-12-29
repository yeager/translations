import json,xml.etree.ElementTree as ET,re
from pathlib import Path
b=Path('weblate-sv-batch-20261228');out=b/'yumaplayer-language-476';out.mkdir(exist_ok=True)
rows=[json.loads(l) for l in (b/'aligned-candidates-468/yumaplayer--yumaplayer.jsonl').open()]
tree=ET.parse(b/'yumaplayer-sv-454.xml');root=tree.getroot()
fix={
282:'Inget strömmat innehåll tillgängligt',
580:'Virtualiserare',
598:'Andel lyckade',
617:'Läs in låttexter i kön i förväg',
618:'Antal låtar vars texter läses in i förväg',
987:'Värdar kan bestämma om gäster får lägga till låtar och styra uppspelningen samt kräva godkännande för att gå med.',
1051:'Synkronisera gillade låtar med ditt Spotify-bibliotek. Synkronisering med YouTube Music styrs separat.',
1119:'Visa ljudformat och samplingsfrekvens ovanför tidsreglaget',
1281:'Försök igen med saknade spår',
1318:'Animerad gradientbakgrund med mjuka rörelser',
1502:'Story',
1510:'Ta med omslagsbilden i den exporterade bildens övre del.',
1535:'Ogilla alla',
1876:'Respecter',
1923:'A/B-förbikoppling',
1924:'Förbikopplad',
1995:'Rumsreflexioner',
2143:'Bitperfekt genomkoppling',
2147:'Android kör DAC:en med varje låts egen samplingsfrekvens. Effekterna fortsätter fungera.',
2157:'Bitperfekt uppspelning väntar tills dessa funktioner har stängts av',
2185:'Genomkoppling',
2193:'Låten startade innan genomkoppling aktiverades och hade redan reducerats till 16 bitar. Nästa går direkt till DAC:en',
2200:'Genomkoppling fungerar bara när inget ändrar ljudet. Följande funktioner är aktiva just nu:',
2214:'Behåll albumens sömlösa övergångar',
}
changes=[]
for i,new in fix.items():
 r=rows[i];old=r['candidate'];matches=[e for e in root if e.get('name')==r['context'] and e.text==old]
 assert len(matches)==1,(i,r['context'],len(matches))
 matches[0].text=new
 changes.append({'key':r['context'],'source':r['source'][0],'before':old,'after':new})
 r['candidate']=new
tree.write(out/'yumaplayer-sv.xml',encoding='utf-8',xml_declaration=True)
(out/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2))
(out/'aligned.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
ET.parse(out/'yumaplayer-sv.xml')
print(len(rows),len(changes))
