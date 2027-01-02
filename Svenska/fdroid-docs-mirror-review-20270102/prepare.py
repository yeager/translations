from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
1601:[('inklusive XML och namn på underkataloger i _res/_','bland annat i XML och i namnen på underkatalogerna i _res/_')],
1632:[('Kravet på diskutrymme','Behovet av diskutrymme')],
1642:[('kan du se förloppet','kan du se hur arbetet fortskrider')],
1655:[('uppdatera indexet genom att dra nedåt och bläddra bland och installera några appar','dra nedåt för att uppdatera indexet och bläddra sedan bland apparna för att installera några av dem')],
1664:[('pålitlig och tillförlitlig','tillförlitlig')],
1666:[('e-post om misslyckade cron-jobb','felmeddelanden från cron-jobb')],
1668:[('genom att söka efter ett nyckelord i','genom att kontrollera att ett visst nyckelord finns i')],
1696:[('av att det har en unik signeringsnyckel','av sin unika signeringsnyckel')],
1713:[('genomföra::','genomföra:')],
1722:[('all appsignering','all signering av appar')],
1742:[('Dessa data levereras till slut','Dessa uppgifter skickas i slutändan')],
1767:[('Det skapar de ”skelettfiler” för metadata som saknas.','Det skapar enkla mallar för de metadatafiler som saknas.')],
}
changes=[]
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,rs in replacements.items():
 e=po[i]; before=e.msgstr
 for a,b in rs:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,after=e.msgstr))
 f.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
