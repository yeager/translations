from pathlib import Path
import json,re
p=Path(__file__).parent
rows=json.loads((p/'inputs/delta.json').read_text())
texts={
'dev.harvest_agency_rosters.description':"""Fyll i byråmedlemskap från byråernas personallistor på minnano-av. Frågan är vilka som tillhör en byrå, utöver vilken byrå varje person tillhör.

Alla 200 medlemskap i databasen kommer från raden 「所属事務所」 på skådespelarnas profilsidor. En person i taget har kontrollerats.
Den metoden når bara personer som redan har kontrollerats. Som standard använder `harvest_performer_links.py`
`--min-assets 3`. Därför har bara 200 av 559 personer kontrollerats, och resten saknar fortfarande medlemskap.
Byråsidans lista ”Performers” behöver besvara den omvända frågan. Nu visar den bara de personer som kontrollerats,
så att det kan se ut som om byrån har tre personer.

Listsidan besvarar den omvända frågan. `actress_list.php?production=<id>` visar 30 personer per sida,
och dess JSON-LD innehåller byråns totala antal personer (マインズ hade 249 vid mätningen 2026-09-05).
Att hämta en byrå i taget kräver omkring hundra gånger färre anrop än att fråga om varje person.

**Id:t kan bara hämtas via en person.** Webbplatsen saknar ett byråindex. Id:t finns bara i internlänken i fältet
「所属事務所」 på en profilsida. Sök därför först efter kända medlemmar, öppna en profilsida, läs id:t och kontrollera att
namnet i fältet verkligen är den aktuella byråns. Om en koppling görs enbart utifrån numret syns ett misstag inte i
granskningsfilen. Om uppgiften inte kan bekräftas registreras den som 「未取得」 (inte hämtad). Inga gissningar görs.
Det hämtade id:t skrivs till `entity_external_ref` så att nästa körning slipper fråga igen.

**Namnen i listan måste matchas mot databasen.** Det officiella namnet i databasen är skrivet på förenklad kinesiska
(`凉森玲梦`), medan den japanska stavningen finns i `entity_alias` (`涼森れむ`). Matcha därför även mot alias.
Namn utan träff registreras som 「不在库」 (saknas i biblioteket). Det är personer som byrån har men vi saknar,
vilket inte är ett fel. En stavning som matchar två personer registreras som 「重名」 (dubbelt namn) och lämnas för
manuell bedömning.

**Personer som redan har ett medlemskap lämnas orörda.** Primärnyckeln i `entity_membership` ligger på medlemssidan,
så varje person har bara ett aktuellt medlemskap. Om listan anger byrå A och databasen byrå B kan personen ha bytt
byrå eller hämtningen ha blivit fel. Båda fallen kräver mänsklig granskning. De registreras som 「另有归属」 (annat
medlemskap), och `--apply` ändrar dem inte.

Som standard görs en provkörning som bara skapar granskningsfilen i CSV-format. `--apply` kräver också `--backup`,
eftersom det då görs en faktisk skrivning till databasen.
""",
'dev.dedupe_entity_links.description':"""Slå ihop länkar för samma entitet som pekar på samma mål.

Begränsningen `UNIQUE(entity_id,url)` i `entity_link` jämför bara de bokstavliga strängarna. Samma mål kan
skrivas på flera sätt.

    http://kawakami-yuu.livedoor.biz      http://kawakami-yuu.livedoor.biz/
    https://x.com/yu_kinao               https://x.com/yu_kinao/status/1221041995415580672
    …/talent/%e6%b6%bc%e6%a3%ae…/        …/talent/%E6%B6%BC%E6%A3%AE…/

Det första paret skiljer sig genom ett snedstreck, det andra är en kontoprofil och ett av dess inlägg, och det tredje
skiljer sig bara genom stora och små bokstäver i procentkodningen. På profilsidan visas varje par som två likadana
ikoner bredvid varandra som leder till samma person. Hämtarna kör fortfarande, så rensningen måste kunna återanvändas.

Det finns två kriterier eftersom ”samma mål” betyder olika saker för sociala medier och andra webbplatser.
  * Sociala medier jämförs per konto. Plattform och användarnamn anger identiteten. Det som följer i sökvägen
    (inlägg, foto, mediesidor) tillhör fortfarande samma persons konto.
  * Allt annat jämförs efter värd och sökväg, utan avslutande snedstreck. Frågesträngar och fragment räknas
    fortfarande med. Ett ändrat värde på `?id=3` betyder vanligtvis en annan sida.

Sökvägar avkodas till byte före jämförelsen. `%E6` och `%e6` är samma byte, och sökvägarna på japanska
profilsidor består helt av kodad kana, med olika regler för stora och små bokstäver. Avkodningen görs till
byte i stället för text eftersom sökvägarna inte säkert är UTF-8.

I varje grupp behålls länken med kortast adress. Den leder till kontoprofilen eller webbplatsens rot och är därför
mest användbar att öppna.

Som standard görs en provkörning. `--apply` kräver också `--backup` eftersom det då görs en faktisk skrivning
till databasen.
"""
}
def wrap(s,n):
 words=s.split(); assert len(words)>=n
 out=[]
 for i in range(n-1):
  size=(len(words)+n-i-1)//(n-i);out.append(' '.join(words[:size]));words=words[size:]
 return '\n'.join(out+[' '.join(words)])
def reflow(en,sv):
 a=en.rstrip('\n').split('\n\n');b=sv.rstrip('\n').split('\n\n');assert len(a)==len(b),(len(a),len(b))
 out=[]
 for x,y in zip(a,b):
  if x.startswith('    '):out.append(x)
  elif '\n  * ' in x:
   head,*bullets=re.split(r'\n  \* ',x); sh,*sb=re.split(r'\n  \* ',y)
   assert len(bullets)==len(sb)
   out.append(wrap(sh,len(head.splitlines()))+''.join('\n  * '+wrap(t,len(o.splitlines())).replace('\n','\n    ') for o,t in zip(bullets,sb)))
  else:out.append(wrap(y,len(x.splitlines())))
 return '\n\n'.join(out)+'\n'
changes=[]
for r in rows:
 key=r['component']+'.'+r['key']
 if key in texts:
  after=reflow(r['source_english'],texts[key])
  changes.append(dict(component=r['component'],key=r['key'],source=r['source_english'],before=r['after'],after=after))
  r['after']=after
assert len(changes)==len(texts)
(p/'inputs/delta.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
