from pathlib import Path
import polib,json
r=Path(__file__).parent
base=r.parent/'fdroid-website-readiness-20261231'
fix={
'Our impact is measured not just in apps published, but in the freedom, trust, and digital rights we’ve helped protect.':'Vårt genomslag mäts inte bara i antalet publicerade appar utan också i den frihet, det förtroende och de digitala rättigheter vi har bidragit till att skydda.',
'The F-Droid project was founded in 2010 by Ciaran Gultnieks, and is brought to you by at least the following people:':'F-Droid-projektet grundades 2010 av Ciaran Gultnieks. Bakom projektet står åtminstone följande personer:',
'Through complete isolation, the repercussions are at least limited to the application in question. Not only is the build environment fresh for each build, and thrown away afterwards, but it is also totally isolated from the signing environment.':'Med fullständig isolering begränsas följderna åtminstone till den berörda appen. Byggmiljön skapas på nytt för varje bygge och kastas bort efteråt. Den är dessutom helt isolerad från signeringsmiljön.',
'This applies to messages for help or F-Droid-related support, too; not only is a public support request much more likely to result in an answer to your question, it also makes sure that any inadvertent mistakes made by people answering your question will be more easily detected and corrected.':'Det gäller också när du ber om hjälp eller support för F-Droid. En offentlig supportförfrågan har mycket större chans att ge svar på din fråga. Då blir det också lättare att upptäcka och rätta oavsiktliga misstag i svaren.',
'A faster server does not just make our lives easier. It helps developers get timely builds. It reduces maintenance risk. It strengthens the health of the entire repository.':'En snabbare server gör mer än att förenkla vårt arbete. Den hjälper utvecklarna att få sina byggen i tid, minskar riskerna med underhållet och stärker hela arkivets tillförlitlighet.',
'The idea is not to move everyone to an open solution, but to give the freedom to. Supporting these alternatives also reduces risks of power abuse from Google. If you develop an application, ask yourself how fast could you recover from being banned by Google?':'Tanken är att ge alla friheten att välja en öppen lösning, även om alla inte behöver byta till en sådan. Stöd för dessa alternativ minskar också risken för maktmissbruk från Google. Om du utvecklar en app, fundera på hur snabbt du skulle kunna återhämta dig om Google stängde av dig.',
'And while it is an interesting question, It is not the right question. At least not at first.':'Det är en intressant fråga, men till en början är det fel fråga att ställa.',
}
seen=set();rows=[]
for f in sorted(base.glob('website-*.sv.po')):
 p=polib.pofile(str(f))
 for e in p:
  if e.msgid in fix:
   assert not e.fuzzy and e.msgstr!=fix[e.msgid]
   rows.append({'file':f.name,'source':e.msgid,'before':e.msgstr,'after':fix[e.msgid]})
   seen.add(e.msgid);e.msgstr=fix[e.msgid]
 p.save(str(r/f.name))
assert seen==set(fix),(len(seen),len(fix))
(r/'changes.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(x['after'] for x in rows)+'\n')
print(len(rows))
