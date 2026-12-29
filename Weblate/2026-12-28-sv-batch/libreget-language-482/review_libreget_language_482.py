import json,re,collections
from pathlib import Path
b=Path(__file__).parent;o=b/'libreget-language-482';o.mkdir(exist_ok=True)
rows=[json.loads(l) for l in (b/'aligned-candidates-468/libreget--frontend.jsonl').open()]
fix={
27:'Kassera',49:'Visa insticksmoduler',50:'Dölj insticksmoduler',
62:'Klistra in en länk och hämta filen.',
69:'Den första hämtningen tar ungefär en minut. För privat innehåll behövs bara webbläsarens cookies.',
143:'Följare, konton som slutat följa och hämtning av inlägg.',
201:'Välj en video på disken och klipp ut ett avsnitt. Resultatet hamnar i hämtningskön.',
321:'Alla pins på en anslagstavla eller i ett avsnitt, med original, videor, CSV/JSON och stegvis synkronisering.',
345:'Engagemang, bästa tid att publicera, populäraste inlägg och hashtaggar för valfritt konto.',
355:'Öppna dataarkivet offline och se statistik, populäraste inlägg, gilla-markeringar och listor över följda konton.',
387:'Engagemangsgrad, publiceringstakt, bästa dagar och timmar, hashtaggar och populäraste inlägg för valfri offentlig profil.',
2000:'Populäraste album',2968:'Ta bort ursprunglig författare',
3742:'Visar förlopp, beräknad återstående tid och hastighet i realtid samt ger möjlighet att avbryta',
4617:'Visa sidopanelen'
}
pat=re.compile(r'{{\s*[^{}]+?\s*}}|\$\{[^}]+\}|%\([^)]+\)[a-z]|%[sd]')
changes=[]
for i,new in sorted(fix.items()):
 r=rows[i];old=r['candidate']
 assert collections.Counter(pat.findall(old))==collections.Counter(pat.findall(new)),i
 if old!=new:
  r['candidate']=new;changes.append(dict(context=r['context'],source=r['source'][0],before=old,after=new))
for r in rows:assert collections.Counter(pat.findall(r['source'][0]))==collections.Counter(pat.findall(r['candidate'])),r['context']
native={r['context']:r['candidate'] for r in rows};assert len(native)==len(rows)
(o/'libreget-sv.json').write_text(json.dumps(native,ensure_ascii=False,indent=2)+'\n')
(o/'source.json').write_text(json.dumps({r['context']:r['source'][0] for r in rows},ensure_ascii=False,indent=2)+'\n')
(o/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
print(len(rows),len(changes))
