from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
rules={
'Now is the time to convert': [('är det enkelt','är det enkelt:')],
'The `.txt.` and `.json` formats': [(' `.txt.`',' `.txt`')],
'We have just completed the integration of the preferred donation': [
 ('för att stödja de ursprungliga användarnamnen','för att stödja användarnamnen i tjänsten'),
 ('håller på att gå bort från','håller på att gå över från')],
'There is also a flurry of activity': [
 ('Det har sammanfattats väl i GitHub Sponsors','Det beskrivs väl i GitHub Sponsors'),
 ('När F-Droid har fastställt källkodsarkivets webbadress som den auktoritativa källan är den redan betrodd. Den ger då','När F-Droid har fastställt vilken webbadress som är källkodsarkivets auktoritativa adress kan den betraktas som betrodd. Adressen ger då')],
'One goal of F-Droid is to drive donations': [
 ('Alla kommer fortfarande att visas.','Alla befintliga donationsalternativ kommer fortfarande att visas.'),
 ('Vi välkomnar bidrag för att implementera visning av alla tillgängliga donationsalternativ.','Vi välkomnar bidrag som gör det möjligt att visa alla tillgängliga donationsalternativ.')]
}
changes=[]
for prefix,subs in rules.items():
 matches=[e for e in po if e.msgid.startswith(prefix)]
 assert len(matches)==1
 e=matches[0];s=e.msgstr
 for a,b in subs:
  assert a in s,a
  s=s.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=s));e.msgstr=s
po.save(str(p/'candidate.po'))
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for c in changes:f.append(polib.POEntry(msgid=c['source'],msgstr=c['after']))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
